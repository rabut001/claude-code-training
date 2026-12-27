"""tools/author_carry.py（部分更新で、旧版の問題を新しい試験へ写す）と、写した計画の確認のテスト。

    python3 -m unittest discover -s tests
"""
import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import author_carry  # noqa: E402
import author_review as ar  # noqa: E402
import check_ccar_f as cc  # noqa: E402
from author_fixture import CONF, EXAM, EXAM_FILE, IDS, TARGETS, Repo, dump, load, translate  # noqa: E402

NEW = "zz-new-2701"
NEW_IDS = [i.replace("zznew-", "zznew2701-") for i in IDS]
KEEP, FIX, DROP, KEEP2 = IDS  # 4問目はドロップダウン
V2_KEYS = ("keep", "withhold", "question")


class Carry(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)
        self.root = self.repo.root
        # 旧版：前の形（plan_format 1）の計画と、合格の判定
        self.repo.edit(self.root / f"docs/{EXAM}/exam.json", plan_format=1)
        verdicts = {"_comment": "x"}
        for iid in IDS:
            p = {k: v for k, v in load(self.repo.plan(iid)).items() if k not in V2_KEYS}
            p["avoid"] = [f"Keep apart from {IDS[1]}."]
            dump(self.repo.plan(iid), p)
            q = translate(load(self.repo.question(iid)), "checked")
            dump(self.repo.question(iid), q)
            verdicts[iid] = {"verdict": "pass", "round": 3, "sha256": cc.review_sha256(q), "batch": "b01"}
        verdicts[KEEP]["user"] = "ok"
        dump(self.root / f"docs/{EXAM}/review/verdicts.json", verdicts)
        # 新しい試験
        dump(self.root / f"docs/{NEW}/exam.json", {**CONF, "exam": NEW, "questions_ref": f"app/{NEW}-batches"})
        dump(self.root / f"docs/{NEW}/plan/targets.json", TARGETS)
        dump(self.root / f"data/exams/{NEW}.json", {**EXAM_FILE, "id": NEW, "id_prefix": "zznew2701"})
        (self.root / f"docs/{NEW}/sources.md").write_text((self.root / f"docs/{EXAM}/sources.md").read_text(encoding="utf-8"), encoding="utf-8")
        self.triage((FIX, "直す"), (DROP, "外す"))

    def triage(self, *rows, old=EXAM):
        text = f"# 仕分け\n\n- 旧版：`{old}`\n\n| 語 | 見つかったもの |\n|---|---|\n| `--max-turns` | `ts/3.6.md` |\n\n"
        text += "| 旧版の問題ID | 扱い | 範囲 |\n|---|---|---|\n" + "".join(f"| `{i}` | {w} | 計画から |\n" for i, w in rows)
        (self.root / f"docs/{NEW}/triage.md").write_text(text, encoding="utf-8")

    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            author_carry.main([NEW, *argv], root=self.root)
        return out.getvalue()

    def assertStops(self, fragment, *argv):
        before = self.tree()
        with self.assertRaises(SystemExit) as cm:
            self.run_main(*argv)
        self.assertIn(fragment, str(cm.exception))
        self.assertEqual(self.tree(), before)

    def tree(self):
        return {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def path(self, kind, iid):
        return self.root / (f"docs/{NEW}/plan/d1/{iid}.json" if kind == "plan" else f"data/questions/{NEW}/d1/{iid}.json")

    @property
    def verdicts(self):
        return load(self.root / f"docs/{NEW}/review/verdicts.json")

    def check(self, **kw):
        return cc.run(self.root, self.root / "data/questions", None, exam=NEW, **kw)

    def test_keeps_the_rest_and_never_touches_the_old_exam(self):
        before = self.tree()
        self.run_main()
        after = self.tree()
        self.assertEqual({k: after[k] for k in before}, before)
        self.assertEqual(sorted(p.stem for p in (self.root / f"data/questions/{NEW}").glob("*/*.json")), [NEW_IDS[0], NEW_IDS[3]])
        q, old = load(self.path("question", NEW_IDS[0])), load(self.repo.question(KEEP))
        self.assertEqual(q, {**old, "id": NEW_IDS[0], "exam": NEW})  # 和訳と、その状態も同じ
        p = load(self.path("plan", NEW_IDS[0]))
        self.assertEqual((p["id"], p["carried_from"]), (NEW_IDS[0], KEEP))
        self.assertEqual(p["avoid"], [f"Keep apart from {NEW_IDS[1]}."])  # ほかの問題を指す ID も変わる
        self.assertEqual(self.verdicts[NEW_IDS[0]], {"verdict": "pass", "round": 1, "sha256": cc.review_sha256(q), "batch": "carried", "user": "ok"})
        self.assertNotIn("user", self.verdicts[NEW_IDS[3]])
        self.assertEqual(self.verdicts[NEW_IDS[2]], {"verdict": "drop", "round": 1, "batch": "carried"})

    def test_carried_plans_pass_the_check_in_the_old_form(self):
        self.run_main()
        r, text = self.check(with_status=True)
        self.assertEqual(r.errors, [])
        self.assertIn("再レビュー：なし", text)
        p = load(self.path("plan", NEW_IDS[0]))
        dump(self.path("plan", NEW_IDS[0]), {k: v for k, v in p.items() if k != "carried_from"})
        self.assertTrue(any("keep がありません" in e for e in self.check()[0].errors))  # 印がなければ、今の形が要る

    def test_reference_urls_become_readable_pages(self):
        ledger = self.root / f"docs/{NEW}/sources.md"
        ledger.write_text(ledger.read_text(encoding="utf-8") + "| S02 | Page | https://example.com/page.md | x |\n", encoding="utf-8")
        refs = [{"title": "Page", "url": "https://example.com/page.md"}]
        self.repo.edit(self.repo.plan(KEEP), references=refs)
        self.repo.edit(self.repo.question(KEEP), references=refs)
        verdicts = self.root / f"docs/{EXAM}/review/verdicts.json"
        v = load(verdicts)
        v[KEEP]["sha256"] = cc.review_sha256(load(self.repo.question(KEEP)))
        dump(verdicts, v)
        self.run_main()
        for kind in ("plan", "question"):
            self.assertEqual(load(self.path(kind, NEW_IDS[0]))["references"], [{"title": "Page", "url": "https://example.com/page"}])
        r, text = self.check(with_status=True)
        self.assertEqual(r.errors, [])
        self.assertIn("再レビュー：なし", text)  # 判定の sha256 は、直したあとの問題で計算してある

    def test_carried_from_is_unknown_to_old_exams(self):
        self.repo.edit(self.repo.plan(KEEP), carried_from="x")
        r, _ = cc.run(self.root, self.root / "data/questions", None, exam=EXAM)
        self.assertTrue(any("知らない項目 carried_from" in e for e in r.errors))

    def test_carried_questions_do_not_wait_for_the_realism_check(self):
        self.run_main()
        dump(self.root / f"docs/{NEW}/review/realism.json", {"_comment": "x"})
        self.assertIn("現場の確認：なし", self.check(with_status=True)[1])

    def test_fix_is_copied_as_untranslated_and_to_be_fixed(self):
        self.run_main()
        for text in ("1.1-002", FIX, NEW_IDS[1]):  # どの書き方でも同じ問題。2回目からは変わらない
            self.run_main("--fix", text)
        self.assertEqual(load(self.path("question", NEW_IDS[1]))["ja"], {"status": "todo"})
        self.assertEqual((self.verdicts[NEW_IDS[1]]["verdict"], self.verdicts[NEW_IDS[1]]["batch"]), ("fix", "carried"))
        self.assertIn("Claude 直し：1問（1.1-002）", self.check(with_status=True)[1])
        self.assertStops("直す」になっていない", "--fix", "1.1-001")

    def test_rerun_changes_nothing(self):
        self.run_main()
        self.run_main("--fix", "1.1-002")
        self.repo.edit(self.path("question", NEW_IDS[0]), tags=["edited"])
        before = self.tree()
        self.assertIn("もうあるので変えていない問題：2問", self.run_main())
        self.assertEqual(self.tree(), before)

    def test_plan_sheets_need_the_new_form(self):
        self.run_main()
        self.run_main("--fix", "1.1-002")
        with self.assertRaises(SystemExit) as cm:
            ar.make_plan_sheets(self.root, ar.exam_v2(self.root, NEW), "1.1", 1, [NEW_IDS[1]])
        self.assertIn("旧版の形のままの計画です", str(cm.exception))

    def test_unusable_questions_and_triage(self):
        q = load(self.repo.question(KEEP))
        dump(self.repo.question(KEEP), {**q, "tags": ["changed after the review"]})
        self.assertStops("合格のあとで変わった")
        dump(self.repo.question(KEEP), {**q, "doc_gaps": ["G-1.1-a"]})
        v = load(self.root / f"docs/{EXAM}/review/verdicts.json")
        v[KEEP]["sha256"] = cc.review_sha256(load(self.repo.question(KEEP)))
        dump(self.root / f"docs/{EXAM}/review/verdicts.json", v)
        self.assertStops("doc_gaps")
        for rows, message in (([(FIX, "残す")], "扱いは"), ([(FIX, "直す"), (FIX, "外す")], "2回あります"),
                              ([("zznew-og-1.1-099", "外す")], "旧版にない問題"), ([(NEW_IDS[0], "直す")], "問題ID ではありません")):
            self.triage(*rows)
            self.assertStops(message)
        self.triage(old="<旧版の試験ID>")
        self.assertStops("旧版：")

    def test_axes_must_match(self):
        self.repo.edit(self.root / f"docs/{NEW}/exam.json", axes=["setting"])
        self.assertStops("axes")


if __name__ == "__main__":
    unittest.main()
