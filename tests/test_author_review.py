"""tools/author_review.py（用紙、返事、判定）と、plan_format 2 の試験の確認・進み具合のテスト。

    python3 -m unittest discover -s tests
"""
import contextlib
import io
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import author_review as ar  # noqa: E402
import check_ccar_f as cc  # noqa: E402
from author_fixture import EXAM, IDS, WORDS, Repo, dump, load, translate  # noqa: E402

OK = {"ok": True, "note": ""}
BAD = {"ok": False, "note": "bad"}


class Base(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)
        self.root = self.repo.root
        self.ex = ar.exam_v2(self.root, EXAM)

    def check(self, **kw):
        return cc.run(self.root, self.root / "data/questions", None, exam=EXAM, **kw)

    def assertStops(self, fragment, fn, *args, **kw):
        with self.assertRaises(SystemExit) as cm:
            fn(*args, **kw)
        self.assertIn(fragment, str(cm.exception))

    def sheets(self, ids=IDS, rnd=1):
        return ar.make_sheets(self.root, self.ex, "pilot", rnd, list(ids))


class Sheets(Base):
    def test_same_numbers_and_letters_on_every_sheet(self):
        out = self.sheets()
        key = load(out / "key.json")
        self.assertEqual(sorted(k["id"] for k in key.values()), IDS)
        text = {n: (out / n).read_text(encoding="utf-8") for n in ("sheet.md", "options-only.md", "realism/design.md", "realism/realism.md")}
        for label, k in key.items():
            q = load(self.repo.question(k["id"]))
            words = {o["id"]: o["text"] for o in q["en"]["options"]}
            for name, t in text.items():
                block = t.split(f"### {label}\n")[1].split("\n### ")[0]
                for mark, oid in (k.get("letters") or k["rows"]).items():
                    self.assertIn(f"{mark}. {words[oid]}", block, name)
                self.assertEqual(q["en"]["question"] in block, name != "options-only.md")
                self.assertEqual("intended" in block, name.startswith("realism/"))
        self.assertIn("# Design review", text["realism/design.md"])
        self.assertIn("# Realism review", text["realism/realism.md"])
        self.assertIn("`principle`", text["options-only.md"])
        for t in text.values():
            self.assertNotIn("-og-", t)
            self.assertNotIn("---8<---", t)

    def test_does_not_overwrite(self):
        self.sheets()
        self.assertStops("もう用紙があります", self.sheets)
        self.sheets(rnd=2)

    def test_error_in_question_stops(self):
        q = load(self.repo.question(IDS[0]))
        q["answer"] = ["z"]
        dump(self.repo.question(IDS[0]), q)
        self.assertStops("正解 z が選択肢にありません", self.sheets)
        ar.make_sheets(self.root, self.ex, "b01", 1, [IDS[1]])  # ほかの問題は作れる

    def test_plan_format_1_is_refused(self):
        self.assertStops("plan_format が 1", ar.exam_v2, ar.ROOT, "ccar-f")

    def test_short_ids(self):
        self.assertEqual(ar.full_ids(self.ex, "1.1-001, zznew-og-1.1-002"), IDS[:2])
        self.assertStops("形が違います", ar.full_ids, self.ex, "1.1")

    def test_answer_examples_do_not_name_a_letter(self):
        """返事の形の例に B と書くと、答えの当てになる。"""
        out = ar.make_sheets(self.root, self.ex, "b01", 1, IDS)
        for name in ("sheet.md", "options-only.md"):
            self.assertNotIn('["B"]', (out / name).read_text(encoding="utf-8"))
        for f in ("review/plan-check.md", "briefs/plan-check.md"):
            self.assertNotIn('"pick": "B"', (ar.ROOT / "docs/authoring/templates" / f).read_text(encoding="utf-8"))

    def test_plan_sheets(self):
        out = ar.make_plan_sheets(self.root, self.ex, "1.1", 1, IDS)
        key = load(ar.plan_key_path(out))
        self.assertEqual(sorted(p.name for p in out.iterdir()), ["1-options.md", "2-story.md", "3-avoid.md"])  # 鍵は外
        one, two, three = ((out / n).read_text(encoding="utf-8") for n in ("1-options.md", "2-story.md", "3-avoid.md"))
        self.assertNotIn("intended", one)
        self.assertNotIn("runs a", one)
        for label, k in key.items():
            n = IDS.index(k["id"])
            for t in (one, two):
                self.assertIn(WORDS[n], t.split(f"### {label}\n")[1].split("\n### ")[0])
            block = two.split(f"### {label}\n")[1].split("\n### ")[0]
            if n == 3:
                self.assertEqual(block.count("— intended: Yes"), 2)
            else:
                self.assertIn(f"{k['answer'][0]}. Correct {WORDS[n]} step (intended answer)", block)
        self.assertEqual(three.count("Wrong option"), 12)

    def test_plan_sheets_ignore_the_old_question(self):
        """筋を替える直しでは、計画だけを先に直して確認役に通す（review.md の「6」）。英文との違いでは止めない。"""
        self.repo.edit(self.repo.plan(IDS[0]), difficulty=3)
        self.assertStops("difficulty が計画", self.sheets)
        ar.make_plan_sheets(self.root, self.ex, "1.1", 1, IDS)
        self.repo.edit(self.repo.plan(IDS[0]), keep=[])
        self.assertStops("keep は1つ以上", ar.make_plan_sheets, self.root, self.ex, "1.1", 2, IDS)

    def test_plan_sheets_show_the_quoted_text(self):
        self.repo.edit(self.repo.plan(IDS[0]), show=['{"error": "busy"}'])
        out = ar.make_plan_sheets(self.root, self.ex, "1.1", 1, IDS)
        self.assertIn('{"error": "busy"}', (out / "2-story.md").read_text(encoding="utf-8"))
        self.assertNotIn("busy", (out / "1-options.md").read_text(encoding="utf-8"))

    def test_error_in_note_stops(self):
        self.repo.add_gap(IDS[0])
        self.repo.edit(self.repo.gap, basis=["S09"])
        self.assertStops("S09", self.sheets)
        ar.make_sheets(self.root, self.ex, "b01", 1, [IDS[1]])  # 「注意」に関わらない問題は作れる


class Replies(Base):
    def reply(self, key):
        """役ごとの、全問に指摘のない返事。"""
        def each(fn):
            return {label: fn(k) for label, k in key.items()}
        return {
            "sheet.md": each(lambda k: {"choice": k["answer"], "confidence": 4, "reasons": {"A": "r"}, "also_defensible": []}),
            "options-only.md": each(lambda k: {"choice": k["answer"], "confidence": 2, "why": "principle", "reason": "r"}),
            "realism/design.md": each(lambda k: {c: OK for c in ar.DESIGN}),
            "realism/realism.md": each(lambda k: {c: OK for c in ar.REALISM})}

    def setUp(self):
        super().setUp()
        self.out = self.sheets()
        self.key = load(self.out / "key.json")
        self.replies = self.reply(self.key)

    def save_all(self):
        for name, r in self.replies.items():
            ar.save(self.out / name, "Here it is:\n```json\n" + json.dumps(r) + "\n```\n", transcript=False)

    def test_clean_round(self):
        self.save_all()
        text = ar.show(self.root, self.ex, "pilot", 1)
        self.assertIn("選択肢だけで当たった数：4／4（principle 4、shape 0、guess 0）", text)
        self.assertIn(f"| {IDS[0]} |  | 1 | ○（4） | 当（principle） | OK | OK | — |  |", text)
        self.assertIn("まだ返事がない役：突き合わせ", text)
        self.assertNotIn("## ", text)

    def test_only_flagged_questions_have_details(self):
        a, b, c, d = self.key
        letters = self.key[a].get("letters") or self.key[a]["rows"]
        self.replies["sheet.md"][a]["also_defensible"] = [list(letters)[1]]
        self.replies["options-only.md"][b]["why"] = "shape"
        self.replies["realism/realism.md"][c]["wording"] = {"ok": True, "note": "which clerk?"}
        self.replies["realism/design.md"][d]["numbers"] = BAD
        self.save_all()
        dump(self.out / "crosscheck-answers.json", {
            k["id"]: {"plan": [], "gaps": [], "sources": [{"claim": "x", "why_checked": "correct", "result": "not_found" if label == a else "supported"}]}
            for label, k in self.key.items()})
        text = ar.show(self.root, self.ex, "pilot", 1)
        for label, want in ((a, "ほかに守れる答え"), (a, "not_found"), (b, "当たり（shape）"), (c, "注意 wording：which clerk?"), (d, "× numbers：bad")):
            self.assertIn(want, text.split(f"## {self.key[label]['id']}")[1].split("\n## ")[0])

    def test_realism_is_recorded_once_and_confirmed_by_second_run(self):
        label = next(iter(self.key))
        iid = self.key[label]["id"]
        self.replies["realism/realism.md"][label]["better_fix"] = BAD
        self.save_all()
        for _ in range(2):
            ar.show(self.root, self.ex, "pilot", 1)
        rec = load(self.root / f"docs/{EXAM}/review/realism.json")[iid]
        self.assertEqual((rec["runs"], rec["confirmed"], rec["triage"]), (1, ["better_fix"], "pending"))
        out = ar.make_again(self.root, self.ex, "pilot", 1, [iid])
        self.assertEqual(list(load(out / "key.json")), ["Q1"])
        ar.save(out / "realism.md", json.dumps({"Q1": {c: BAD if c == "better_fix" else OK for c in ar.REALISM}}), transcript=False)
        self.assertIn("2回とも better_fix", ar.show(self.root, self.ex, "pilot", 1))
        rec = load(self.root / f"docs/{EXAM}/review/realism.json")[iid]
        self.assertEqual((rec["runs"], rec["confirmed"]), (2, ["better_fix"]))

    def test_missing_answer_is_not_saved(self):
        del self.replies["sheet.md"]["Q2"]
        self.assertStops("返事のない問題があります（Q2）", ar.save, self.out / "sheet.md", json.dumps(self.replies["sheet.md"]), transcript=False)
        self.assertFalse((self.out / "sheet-answers.json").exists())
        self.assertStops("JSON がありません", ar.save, self.out / "sheet.md", "Sorry.", transcript=False)

    def test_missing_ok_is_not_silently_passed(self):
        self.replies["realism/design.md"]["Q1"]["numbers"] = "fine"
        _, problems = ar.save(self.out / "realism/design.md", json.dumps(self.replies["realism/design.md"]), transcript=False)
        self.assertEqual(problems, ["Q1: numbers に ok（true か false）がありません"])
        self.assertIn("返事の形が違います", ar.show(self.root, self.ex, "pilot", 1))

    def test_save_from_subagent_transcript(self):
        final = json.dumps(self.replies["realism/realism.md"])
        lines = [{"type": "user", "message": {"content": "### Q1 {\"Q1\": {}}"}},
                 {"type": "assistant", "message": {"content": [{"type": "text", "text": 'draft {"Q1": {"walkthrough": "x"}}'}]}},
                 {"type": "assistant", "message": {"content": [{"type": "tool_use", "input": {"message": final}}]}}]
        out, problems = ar.save(self.out / "realism/realism.md", "\n".join(map(json.dumps, lines)), transcript=True)
        self.assertEqual((load(out), problems), (self.replies["realism/realism.md"], []))

    def test_crosscheck_request_from_template(self):
        """依頼のひな形の「対象」だけを問題ID とみなす（返事の形の説明の行は数えない）。"""
        text = (self.root / "docs/authoring/templates/codex/crosscheck.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
        path = self.out / f"crosscheck-{EXAM}-pilot.md"
        path.write_text(text.replace("<問題ID>", IDS[0]), encoding="utf-8")
        self.assertEqual(ar.sheet_labels(path), [IDS[0]])

    def test_dropdown_shows_only_missed_rows(self):
        label = next(x for x, k in self.key.items() if k.get("type") == "dropdown")
        k = self.key[label]
        other = {"Yes": "No", "No": "Yes"}[k["answer"]["2"]]
        self.replies["sheet.md"][label] = {"choice": {**k["answer"], "2": other}, "confidence": 5, "also_defensible": [],
                                           "reasons": {i: f"reason {i}" for i in k["answer"]}}
        self.save_all()
        text = ar.show(self.root, self.ex, "pilot", 1)
        self.assertIn(f"合わなかった行：2（問題の {k['rows']['2']}）を {other} とした（正解は {k['answer']['2']}）", text)
        self.assertIn("reason 2", text)
        self.assertNotIn("reason 1", text)

    def test_does_not_overwrite_a_reply(self):
        self.save_all()
        self.assertStops("もう返事があります", self.save_all)

    def test_plan_show(self):
        out = ar.make_plan_sheets(self.root, self.ex, "1.1", 1, IDS)
        key = load(ar.plan_key_path(out))
        ans = {label: {"pick": k["answer"] if isinstance(k["answer"], dict) else k["answer"][0], "sure": 3, "why": "principle",
                       **{c: OK for c in ar.PLAN}} for label, k in key.items()}
        ans["Q1"].update(loophole=BAD, simplest="a form")
        ans["Q2"]["why"] = "shape"
        ar.save(out, json.dumps(ans), transcript=False)
        text = ar.plan_show(self.root, self.ex, "1.1", 1)
        self.assertIn("4／4（principle 3、shape 1、guess 0）", text)
        self.assertIn("× loophole：bad", text)
        self.assertIn("いちばん簡単な手：a form", text)
        self.assertEqual(text.count("\n## "), 2)

    def test_plan_show_reports_unusable_picks(self):
        """形が違う答えを、黙って「外れ」と数えない。"""
        out = ar.make_plan_sheets(self.root, self.ex, "1.1", 1, IDS)
        key = load(ar.plan_key_path(out))
        ans = {label: {"pick": "Yes" if isinstance(k["answer"], dict) else k["answer"][0], "why": "guess", **{c: OK for c in ar.PLAN}}
               for label, k in key.items()}
        ar.save(out, json.dumps(ans), transcript=False)
        self.assertIn("行ごとの答えがありません（1、2、3、4）", ar.plan_show(self.root, self.ex, "1.1", 1))

    def test_picks_of_two_options(self):
        k = {"letters": {"A": "a", "B": "b", "C": "c"}, "answer": ["A", "C"]}
        for choice in (["A", "C"], ["c", "a"], "A, C", "A C"):
            self.assertTrue(ar.picked(k, choice)[0], choice)
        self.assertFalse(ar.picked(k, ["A"])[0])
        self.assertEqual(ar.choice_problems(k, []), ["選んだ答えがありません"])


class Verdicts(Base):
    def write(self, verdict, ids, rnd=1, user=None):
        return ar.write_verdicts(self.root, self.ex, "pilot", rnd, verdict, ids, user, None)

    def verdicts(self):
        return load(self.root / f"docs/{EXAM}/review/verdicts.json")

    def test_pass_has_sha_and_status_reads_it(self):
        self.sheets()
        self.write("pass", IDS[:2], user="pending")
        self.write("fix", IDS[2:3])
        r, text = self.check(with_status=True)
        self.assertEqual(r.errors, [])
        self.assertEqual(self.verdicts()[IDS[0]], {"verdict": "pass", "round": 1, "sha256": cc.review_sha256(load(self.repo.question(IDS[0]))),
                                                   "batch": "pilot", "user": "pending"})
        self.assertIn("- Claude 直し：1問（1.1-003）", text)
        self.assertIn("- Claude 和訳へ出す（合格、未訳）：2問（1.1-001, 1.1-002）", text)
        self.assertNotIn("Codex 作問", text)

    def test_changed_after_sheet_is_refused(self):
        self.sheets()
        q = load(self.repo.question(IDS[0]))
        q["en"]["explanation"] = "New."
        dump(self.repo.question(IDS[0]), q)
        self.assertStops("用紙を作ったあとで変わっています", self.write, "pass", [IDS[0]])
        self.assertIn("この回の用紙にない", self.write("pass", [IDS[0]], rnd=2)[0])
        self.assertStops("もう 2 回目の判定", self.write, "pass", [IDS[0]])

    def test_user_ng_becomes_pending_after_fix(self):
        self.write("fix", [IDS[0]], user="ng")
        self.write("pass", [IDS[0]], rnd=2)
        self.assertEqual(self.verdicts()[IDS[0]]["user"], "pending")

    def test_drop(self):
        out = self.write("drop", [IDS[0]])
        self.assertEqual(len(out), 3)  # 消すファイル2つを知らせる
        self.assertNotIn("sha256", self.verdicts()[IDS[0]])

    def test_changed_note_needs_review_again(self):
        self.repo.add_gap(IDS[0])
        self.write("pass", [IDS[0]])
        self.assertIn("- Claude 再レビュー：なし", self.check(with_status=True)[1])
        self.repo.edit(self.repo.gap, ja={"status": "draft", "text": "訳です。"}, checked="2026-12-27")
        self.assertIn("- Claude 再レビュー：なし", self.check(with_status=True)[1])  # 和訳と確かめた日では戻らない
        self.repo.edit(self.repo.gap, en="Changed.")
        r, text = self.check(with_status=True)
        self.assertEqual(r.errors, [])
        self.assertIn("- Claude 再レビュー：1問（1.1-001）", text)

    def test_status_after_small_fix(self):
        """言い方だけを直した問題と、現場の確認役がまだ見ていない問題を分ける。"""
        path = self.root / f"docs/{EXAM}/review/realism.json"
        sha = cc.review_sha256(load(self.repo.question(IDS[0])))
        dump(path, {IDS[0]: {"sha256": sha, "triage": "ok"}})
        self.write("pass", IDS[:2])
        self.assertIn("- Claude 現場の確認：1問（1.1-002）", self.check(with_status=True)[1])
        q = load(self.repo.question(IDS[0]))
        q["en"]["explanation"] = "Use the 40."
        dump(self.repo.question(IDS[0]), q)
        self.write("pass", [IDS[0]], rnd=2)
        text = self.check(with_status=True)[1]
        self.assertIn("- Claude 現場の確認：1問（1.1-002）", text)
        self.assertRegex(text, r"（参考）.*：1問（1\.1-001）")

    def test_status_with_open_task(self):
        self.write("pass", IDS[:2])
        self.write("fix", [IDS[2]])
        self.repo.task([IDS[0], IDS[2]])
        text = self.check(with_status=True)[1]
        self.assertIn("- Claude 直し：なし", text)
        self.assertIn("- Claude 直し（控え。和訳から戻ってから）：1問（1.1-003）", text)
        self.assertIn("- Claude 和訳へ出す（合格、未訳）：1問（1.1-002）", text)
        self.assertIn("- Codex 和訳中：2問（1.1-001, 1.1-003）", text)
        self.repo.task([IDS[0], IDS[2]], status="完了")
        dump(self.repo.question(IDS[0]), translate(load(self.repo.question(IDS[0]))))
        text = self.check(with_status=True)[1]
        self.assertIn("- Codex 和訳中：なし", text)
        self.assertIn("- Claude 和訳の確認（戻った draft）：1問（1.1-001）", text)


class DocGaps(Base):
    def assertGapError(self, fragment):
        errs = self.check()[0].errors
        self.assertTrue(any(fragment in e for e in errs), errs)

    def test_three_places_agree(self):
        self.repo.add_gap(IDS[0])
        self.assertEqual(self.check()[0].errors, [])

    def test_question_and_plan_differ(self):
        self.repo.edit(self.repo.plan(IDS[0]), gaps=[{"id": "G-1.1-a", "handling": "guide"}])
        self.assertGapError("doc_gaps（なし）が、計画の gaps の guide（G-1.1-a）と違います")

    def test_compatible_needs_no_note(self):
        self.repo.add_gap(IDS[0], handling="compatible")
        self.assertEqual(self.check()[0].errors, [])

    def test_missing_file(self):
        self.repo.add_gap(IDS[0])
        self.repo.gap.unlink()
        self.assertGapError("がありません")

    def test_basis_and_reference_must_be_in_register(self):
        self.repo.add_gap(IDS[0])
        self.repo.edit(self.repo.gap, basis=["S99"])
        self.assertGapError("S99 が資料の台帳")


class Warnings(Base):
    def warnings(self):
        r = self.check()[0]
        self.assertEqual(r.errors, [])
        return "\n".join(r.warnings)

    def test_fixture_has_none(self):
        self.assertEqual(self.warnings(), "")

    def edit_plan(self, **changes):
        self.repo.edit(self.repo.plan(IDS[0]), **changes)

    def edit_options(self, **texts):
        q = load(self.repo.question(IDS[0]))
        for o in q["en"]["options"]:
            o["text"] = texts.get(o["id"], o["text"])
        dump(self.repo.question(IDS[0]), q)

    def test_plan(self):
        p = load(self.repo.plan(IDS[0]))
        self.edit_plan(situation="word " * 105, avoid=p["avoid"][:2],
                       correct=[{"point": "Do it because it helps", "basis": ["S01"]}])
        w = self.warnings()
        for want in ("situation が 105 語です（104 語まで", "誤り 3、行 2", "正解の point だけに理由"):
            self.assertIn(want, w)

    def test_plan_overlaps_example(self):
        text = "An insurer has a servicing agent that handles policy-change requests from brokers."
        path = self.root / "docs/authoring/plan-examples.md"
        path.write_text(f'## 例1：x\n\n```json\n"situation": "{text}"\n```\n', encoding="utf-8")
        self.edit_plan(situation=text)
        self.assertIn("計画の例1（plan-examples.md） と言い回しが重なっています", self.warnings())

    def test_options(self):
        self.edit_options(a="Use `foo` in the red step", b="Give each clerk a form, so clerks can read", c="Give each clerk a card", d="Give each clerk a list")
        w = self.warnings()
        for want in ("選択肢 3 つの書き出しが同じです（\"give each clerk …\"）", "識別子（foo）が正解の選択肢だけ", "誤りの選択肢だけに \", so X can …\""):
            self.assertIn(want, w)
        self.edit_options(d="All of the above")
        self.assertIn("ほかの選択肢を指しています", self.warnings())


class Likeness(Base):
    def setUp(self):
        super().setUp()
        self.base = self.root / f".cache/{EXAM}/likeness"
        (self.base / "sets").mkdir(parents=True)
        for name in (EXAM, "aa-other"):
            (self.base / f"sets/{name}.md").write_text(f"Sample of {name}\n", encoding="utf-8")
        dump(self.base / "drafts.json", [{"id": f"s{n}", "question": f"Draft {n}?", "options": ["x", "y"]} for n in range(1, 5)])

    def run_cli(self, *argv):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            ar.main(list(argv), root=self.root)
        return out.getvalue()

    def answer(self, name, good, elsewhere=3):
        """対象の問題のうち good 問を自分の試験で4点にした返事。ほかの試験の点は elsewhere。"""
        key = load(self.base / f"{name}-key.json")
        ids = sorted(k["id"] for k in key["questions"].values())
        other = "2" if key["own"] == "1" else "1"
        reply = {q: {"decides": "d", "scores": {key["own"]: 4 if ids.index(k["id"]) < good else 2, other: elsewhere}, "apart": ""}
                 for q, k in key["questions"].items()}
        ar.save(self.base / name / "likeness.md", json.dumps(reply), transcript=False)

    def test_drafts_work_before_the_exam_config_is_filled(self):
        (self.root / f"docs/{EXAM}/exam.json").unlink()
        self.assertIn("4問", self.run_cli("likeness", EXAM, "samples", "--drafts", f".cache/{EXAM}/likeness/drafts.json"))
        text = (self.base / "samples/likeness.md").read_text(encoding="utf-8")
        for want in ("Sample of aa-other", f"Sample of {EXAM}", "Draft 4?"):
            self.assertIn(want, text)
        self.assertNotIn("s4", text)

    def test_share_decides(self):
        for n, (good, elsewhere, wants) in enumerate((
                (3, 3, ("似ている問題（4点以上）：3／4。目安（4分の3）を満たして", "似ている問題：3／4。目安（半分）を満たして")),
                (2, 3, ("（4点以上）：2／4。目安（4分の3）より少ない", "似ている問題：2／4。目安（半分）を満たして")),
                (1, 5, ("（4点以上）：4／4。目安（4分の3）を満たして", "似ている問題：1／4。目安（半分）より少ない", "aa-other 3")))):
            self.run_cli("likeness", EXAM, f"n{n}", "--drafts", f".cache/{EXAM}/likeness/drafts.json")
            self.answer(f"n{n}", good, elsewhere)
            shown = self.run_cli("likeness-show", EXAM, f"n{n}")
            for want in wants:
                self.assertIn(want, shown)

    def test_ids_refuse_dropdown_and_missing_samples_stop(self):
        self.assertStops("ドロップダウン", self.run_cli, "likeness", EXAM, "pilot", "--ids", "1.1-004")
        self.run_cli("likeness", EXAM, "pilot", "--ids", "1.1-001,1.1-002")
        (self.base / f"sets/{EXAM}.md").unlink()
        self.assertStops("公式サンプルを置いて", self.run_cli, "likeness", EXAM, "again", "--ids", "1.1-001")

    def test_reader_goes_into_the_sheets(self):
        conf = load(self.root / f"docs/{EXAM}/exam.json")
        dump(self.root / f"docs/{EXAM}/exam.json", {**conf, "reader": "an auditor of agents"})
        self.ex = ar.exam_v2(self.root, EXAM)
        out = self.sheets()
        for name in ("realism/design.md", "realism/realism.md"):
            text = (out / name).read_text(encoding="utf-8")
            self.assertIn("as an auditor of agents.", text)
            self.assertNotIn("<reader>", text)
        plan = ar.make_plan_sheets(self.root, self.ex, "1.1", 1, list(IDS))
        self.assertIn("as an auditor of agents.", (plan / "2-story.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
