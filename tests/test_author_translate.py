"""和訳の道具（author_task.py・author_translate.py・author_page.py・author_terms.py）と、「注意」の検証・ビルドのテスト。

    python3 -m unittest discover -s tests
"""
import contextlib
import copy
import io
import json
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import author_page  # noqa: E402
import author_task  # noqa: E402
import author_terms  # noqa: E402
import author_translate as at  # noqa: E402
import build  # noqa: E402
import validate  # noqa: E402
from author_fixture import EXAM, GAP, IDS, ROOT, Repo, dump, load, translate  # noqa: E402

GAP_PATH = f"data/doc-gaps/{EXAM}/G-1.1-a.json"


class Base(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)
        self.root = self.repo.root

    def assertStops(self, fragment, fn, *args, **kw):
        with self.assertRaises(SystemExit) as cm:
            fn(*args, **kw)
        self.assertIn(fragment, str(cm.exception))


class TaskFile(Base):
    def test_template_can_be_read(self):
        t = author_task.load_task(self.root / self.repo.task(extra=[GAP_PATH]))
        self.assertEqual((t.exam, t.branch, t.app, t.commit, t.done), (EXAM, f"content/{EXAM}-translate", f"app/{EXAM}-batches", "0123456", False))
        self.assertEqual(len(t.files), 5)

    def test_unfilled_template_is_error(self):
        for name in ("translate.md", "translation-fix.md"):
            task, errs = author_task.parse_task((ROOT / "docs/authoring/templates/codex" / name).read_text(encoding="utf-8"))
            self.assertIsNone(task)
            self.assertTrue(any("渡したときのコミット" in e for e in errs), errs)

    def test_files_outside_the_exam_are_refused(self):
        name = self.repo.task(extra=["data/questions/ccar-f/d1/ccarf-og-1.2-001.json", f"data/questions/{EXAM}/../x.json"])
        self.assertStops("問題か「注意」のパスではありません", author_task.load_task, self.root / name)


class Verify(Base):
    """git の代わりに、4つの版の写しと、変わったファイルの一覧を作って渡す。"""

    def setUp(self):
        super().setUp()
        self.task = self.repo.task(IDS[:2])
        self.snap = self.root / "snap"
        for side in ("handed", "base", "codex", "own"):
            for rel in (*self.files(), self.task):
                (self.snap / side / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(self.root / rel, self.snap / side / rel)
        for rel in self.files():
            dump(self.snap / "codex" / rel, translate(load(self.snap / "codex" / rel)))
        text = (self.snap / "codex" / self.task).read_text(encoding="utf-8")
        (self.snap / "codex" / self.task).write_text(
            text.replace("状態：未着手", "状態：完了").replace("- なし", "- 1.1-001：迷った"), encoding="utf-8")
        self.changed = [("M", r) for r in (*self.files(), self.task, "docs/glossary.md")]

    def files(self):
        return [self.repo.question(i).relative_to(self.root).as_posix() for i in IDS[:2]]

    def verify(self, merged=True):
        (self.snap / "changed.txt").write_text("".join(f"{k}\t{p}\n" for k, p in self.changed), encoding="utf-8")
        ok, lines = at.verify(self.root, self.task, self.snap, merged=merged)
        return ok, "\n".join(lines)

    def edit(self, side, n, fn):
        path = self.snap / side / self.files()[n]
        q = load(path)
        fn(q)
        dump(path, q)

    def test_ok(self):
        ok, text = self.verify()
        self.assertTrue(ok, text)
        self.assertIn("決めた所だけが変わっています", text)
        self.assertIn("渡したファイルは変わっていません", text)

    def assertBad(self, fragment, **kw):
        ok, text = self.verify(**kw)
        self.assertFalse(ok)
        self.assertIn(fragment, text)

    def test_english_and_supplement(self):
        self.edit("codex", 0, lambda q: q["en"]["options"][1].update(text="X"))
        self.edit("codex", 1, lambda q: q.update(supplement={"ja": "x", "en": "x"}))
        self.assertBad(f"{IDS[0]}: ja のほかが変わっています（en.b.text）")
        self.assertBad(f"{IDS[1]}: ja のほかが変わっています（supplement）")

    def test_status_checked_is_not_for_codex(self):
        self.edit("codex", 0, lambda q: q["ja"].update(status="checked"))
        self.assertBad("ja.status が checked です")

    def test_other_files(self):
        self.changed += [("A", "notes.txt"), ("M", f"data/questions/{EXAM}/d1/{IDS[2]}.json"), ("D", "docs/glossary.md")]
        self.assertBad("notes.txt: 渡していないファイルが変わっています（追加）")
        self.assertBad(f"{IDS[2]}.json: 渡していないファイルが変わっています（変更）")
        self.assertBad("docs/glossary.md: 渡していないファイルが変わっています（削除）")

    def test_deleted_or_broken_question(self):
        self.changed[0] = ("D", self.files()[0])
        (self.snap / "codex" / self.files()[1]).write_text("{", encoding="utf-8")
        self.assertBad("ファイルが削除されています")
        self.assertBad("JSON として読めません")

    def test_task_body(self):
        path = self.snap / "codex" / self.task
        path.write_text(path.read_text(encoding="utf-8").replace("上から順に訳す", "好きに訳す"), encoding="utf-8")
        self.assertBad("「状態」と「作業メモ」のほかが変わっています")

    def test_nothing_to_merge(self):
        self.changed = []
        self.assertBad("まだ取り込んでいない変更がありません")

    def test_handed_commit_not_merged(self):
        self.assertBad("渡したときのコミット（0123456）が入っていません", merged=False)

    def test_own_side_is_reported_but_not_an_error(self):
        self.edit("own", 1, lambda q: q["en"].update(explanation="New."))
        ok, text = self.verify()
        self.assertTrue(ok)
        self.assertIn("渡したあとで 1 件変わっています", text)
        self.assertIn(f"{IDS[1]}: en.explanation", text)

    def test_untranslated(self):
        self.edit("codex", 1, lambda q: q.update(ja={"status": "todo"}))
        self.changed.pop(1)
        ok, text = self.verify()
        self.assertTrue(ok)
        self.assertIn(f"まだ訳していないもの：1 件（{IDS[1]}）", text)


class Check(Base):
    def found(self, en, ja, name="a.note"):
        return [f"{k}：{m}" for k, m in at.check_field(name, en, ja)]

    def assertFound(self, fragment, *args):
        found = self.found(*args)
        self.assertTrue(any(fragment in f for f in found), found)

    def test_good_translations_are_clean(self):
        for en, ja in (
                ("Only `max_tokens` changes.", "変わるのは `max_tokens` だけです。"),
                ("It costs 1.2 million tokens for two teams.", "2つのチームで120万トークンかかります。"),
                ("The 150 million budget in March.", "3月の1億5,000万の予算です。"),
                ("It rose from 2.0 to 2.3 billion.", "20億から23億に増えました。"),
                ("A 1M-token window for twenty-six runs.", "26回の実行に1Mトークンのウィンドウです。"),
                ("The B2B team works each day.", "B2B のチームは1日ごとに働きます。"),
                ("However, it had moved.", "しかし、移動していました。"),
                ("The model reads a .docx file.", "モデルは.docxファイルを読みます。")):
            self.assertEqual(self.found(en, ja), [], ja)

    def test_problems(self):
        self.assertFound("空の欄", "Text.", "")
        self.assertFound("バッククォート", "Use `a` and `b`.", "`a` を使います。")
        self.assertFound("英文の 40 が訳にない", "For 40 clerks.", "事務員が使います。")
        self.assertFound("訳の 50 が英文にない", "For 40 clerks.", "50人中40人の事務員です。")
        self.assertFound("半角の句読点", "Yes, it is.", "はい,そうです。")
        self.assertFound("数字と単位の空白", "40 items.", "40 件です。")
        self.assertFound("避ける言い方", "Clerks can read it.", "読むことを可能にする状態です。")
        self.assertFound("英文にない「だけ」「しか」", "It moves the call.", "呼び出しを移すだけです。")
        self.assertFound("です・ます調と「。」で終わっていない", "It is.", "そうだ。")
        self.assertFound("「。」で終わっている", "Do it", "それを行う。", "a.text")
        self.assertFound("敬体", "Do it", "それを行います", "a.text")

    def test_question_end_and_yes_no(self):
        q = translate(load(self.repo.question(IDS[3])))
        self.assertEqual(at.check_item(q), [])
        q["ja"]["choices"][0]["text"] = "はい"
        self.assertIn("Yes・No", [k for _, k, _ in at.check_item(q)])
        q = translate(load(self.repo.question(IDS[0])))
        for end in ("？（2つ選択）", "2つ選んでください。（2つ選択）", "ですか？"):
            q["ja"]["question"] = "40人が使います。" + end
            self.assertNotIn("文末", [k for _, k, _ in at.check_item(q)], end)
        q["ja"]["question"] = "40人が使う手順"
        self.assertIn("文末", [k for _, k, _ in at.check_item(q)])

    def test_balance_counts_only_translated_single(self):
        for iid in IDS[:2]:
            dump(self.repo.question(iid), translate(load(self.repo.question(iid))))
        q = load(self.repo.question(IDS[0]))
        q["ja"]["options"][0]["text"] = "とても長い正解の選択肢の訳"
        dump(self.repo.question(IDS[0]), q)
        text = "\n".join(at.check(self.root, at.targets(self.root, self.repo.task(), None)))
        self.assertIn("1つ選ぶ問題 2 問の累計", text)
        self.assertIn("正解がいちばん長い：日本語 1／2", text)
        self.assertIn("← 目安の外", text)
        self.assertIn(f"まだ訳していないもの：{IDS[2]}, {IDS[3]}", text)

    def test_targets_by_id(self):
        self.assertEqual(at.targets(self.root, EXAM, "1.1-001,G-1.1-a"), [f"data/questions/{EXAM}/d1/{IDS[0]}.json", GAP_PATH])
        self.assertStops("形が違います", at.targets, self.root, EXAM, "x")

    def test_diff_shows_only_changed_fields(self):
        snap = self.root / "d"
        rel = f"data/questions/{EXAM}/d1/{IDS[0]}.json"
        before = translate(load(self.repo.question(IDS[0])))
        after = copy.deepcopy(before)
        after["ja"]["options"][1]["note"] = "新しい理由です。"
        dump(snap / "before" / rel, before)
        dump(snap / "after" / rel, after)
        (snap / "files.txt").write_text(rel + "\n", encoding="utf-8")
        text = "\n".join(at.diff(snap))
        self.assertIn("### b.note\n- 英文：Note for", text)
        self.assertIn("- 前の訳：理由です。\n- 今の訳：新しい理由です。", text)
        self.assertEqual(text.count("### "), 1)


class Notes(Base):
    """「注意」（doc_gaps）の検証とビルド。"""

    def setUp(self):
        super().setUp()
        self.repo.add_gap(IDS[0])

    def validate(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return validate.validate(self.root / "data", self.root / "data/questions")[0]

    def assertError(self, fragment):
        errs = self.validate().errors
        self.assertTrue(any(fragment in e for e in errs), errs)

    def test_ok(self):
        self.assertEqual(self.validate().errors, [])

    def test_file_must_exist_and_be_used(self):
        self.repo.edit(self.repo.question(IDS[1]), doc_gaps=["G-1.1-b"])
        self.assertError("G-1.1-b.json がありません")
        q = load(self.repo.question(IDS[0]))
        del q["doc_gaps"]
        dump(self.repo.question(IDS[0]), q)
        self.assertError("どの問題の doc_gaps にもありません")

    def test_shape(self):
        for change, want in (({"id": "G-1.1-b"}, "ファイル名を G-1.1-b.json"), ({"exam": "ccar-f"}, "フォルダの名前と同じ"),
                             ({"checked": None}, "確かめた日"), ({"basis": []}, "資料の番号"), ({"references": []}, "1件にしてください"),
                             ({"en": "a\nb"}, "改行"), ({"ja": {"status": "draft"}}, "必須フィールド 'text'"),
                             ({"ja": {"status": "todo", "text": "x"}}, "text を書かない"), ({"extra": 1}, "仕様にないフィールド")):
            dump(self.repo.gap, {**GAP, **change})
            self.assertError(want)

    def test_question_field(self):
        for value, want in (([], "1つ以上"), (["G-1-a"], "差の ID"), (["G-1.1-a"] * 2, "同じ ID")):
            self.repo.edit(self.repo.question(IDS[0]), doc_gaps=value)
            self.assertError(want)

    def test_length_is_a_warning(self):
        self.repo.edit(self.repo.gap, en="word " * 35 + "word", ja={"status": "draft", "text": "あ" * 101})
        r = self.validate()
        self.assertEqual(r.errors, [])
        self.assertTrue(any("36 語です" in w for w in r.warnings) and any("101 字です" in w for w in r.warnings), r.warnings)

    def bundle(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(build.build(self.root / "data", self.root / "data/questions", self.root / "out"), 0)
        return load(self.root / "out" / f"{EXAM}.json")

    def test_build(self):
        self.repo.edit(self.repo.gap, ja={"status": "draft", "text": "訳です。"})
        gap = self.bundle()["doc_gaps"]["G-1.1-a"]
        self.assertEqual(gap, {"checked": GAP["checked"], "references": GAP["references"], "en": GAP["en"], "ja": {"status": "draft"}})
        self.repo.edit(self.repo.gap, ja={"status": "checked", "text": "訳です。"})
        b = self.bundle()
        self.assertEqual(b["doc_gaps"]["G-1.1-a"]["ja"]["text"], "訳です。")
        self.assertEqual([q.get("doc_gaps") for q in b["questions"]], [["G-1.1-a"], None, None, None])

    def test_exam_without_notes_has_no_key(self):
        self.repo.gap.unlink()
        self.repo.edit(self.repo.question(IDS[0]), doc_gaps=["G-1.1-a"])
        q = load(self.repo.question(IDS[0]))
        del q["doc_gaps"]
        dump(self.repo.question(IDS[0]), q)
        self.assertNotIn("doc_gaps", self.bundle())


class Page(Base):
    def setUp(self):
        super().setUp()
        self.repo.add_gap(IDS[0])
        self.repo.edit(self.repo.gap, ja={"status": "checked", "text": "注意の訳です。"})
        for iid in (IDS[0], IDS[3]):
            dump(self.repo.question(iid), translate(load(self.repo.question(iid)), "checked"))
        self.repo.edit(self.repo.question(IDS[0]), supplement={"ja": "補足の訳です。", "en": "Extra."})
        dump(self.root / f"docs/{EXAM}/review/verdicts.json", {
            i: {"verdict": "pass", "round": 1, "sha256": "0" * 64, "batch": "pilot", "user": "pending"} for i in (IDS[0], IDS[3])})
        (self.root / f"docs/{EXAM}/review/pilot.md").write_text(
            f"# x\n\n## {IDS[0]}\n\n- 決め手：40\n- 確認してほしい点：言い方が\n  固くないか\n\n## {IDS[3]}\n\n- 決め手：y\n", encoding="utf-8")

    def page(self, *argv):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            author_page.main([EXAM, "--out", "p.html", "--commit", "abc1234", *argv], root=self.root)
        return (self.root / "p.html").read_text(encoding="utf-8"), out.getvalue()

    def test_pending_questions_from_ja(self):
        html, out = self.page()
        self.assertIn("2問", out)
        for want in ("手順あを行う", "注意の訳です。", "補足の訳です。", "言い方が\n  固くないか", "2026/12/26 時点", "abc1234", "作風の確認の結果"):
            self.assertIn(want, html)
        self.assertNotIn("仮の訳", html)
        card = html.split(f'data-id="{IDS[0]}"')[1].split("</section>")[0]
        hidden = card.index('<div class="reveal">\n      <div class="expl"><b>解説')
        for want in ("注意の訳です。", "補足の訳です。", "確認してほしい点"):  # 正解を開くまで見えない
            self.assertGreater(card.index(want), hidden)

    def test_format_label(self):
        self.assertIn("・1つ選ぶ・", self.page("--ids", "1.1-001")[0])
        q = load(self.repo.question(IDS[0]))
        dump(self.repo.question(IDS[0]), {**q, "type": "multi", "select": 2, "answer": ["a", "b"]})
        html = self.page("--ids", "1.1-001")[0]
        self.assertIn("・2つ選ぶ・", html)
        self.assertNotIn("・1つ選ぶ・", html)

    def test_translation_shows_every_note(self):
        html, out = self.page("--translation", "--ids", "1.1-004")
        self.assertIn("1問、「注意」 1件", out)
        self.assertIn('id="G-1.1-a"', html)
        self.assertIn("ZZ-NEW 和訳の確認の結果", html)
        self.assertNotIn(f'id="{IDS[0]}"', html)

    def test_untranslated_is_refused_and_draft_is_told(self):
        self.assertStops("まだ訳していない", self.page, "--ids", "1.1-002")
        dump(self.repo.question(IDS[1]), translate(load(self.repo.question(IDS[1]))))
        self.assertIn("まだ checked でない訳", self.page("--ids", "1.1-002")[1])


class Terms(Base):
    def setUp(self):
        super().setUp()
        self.terms = [{"term": "clerks", "ja": "事務員は、事務をする人です。", "en": "Clerks do office work."},
                      {"term": "agent", "ja": "エージェントは、道具を使うモデルです。", "en": "An agent is a model with tools."}]
        dump(self.root / "docs/authoring/terms.json", {"terms": self.terms})

    def test_apply_then_check(self):
        before = self.repo.question(IDS[0]).read_text(encoding="utf-8")
        self.assertIn("写す候補", author_terms.apply(self.root, EXAM, ["agent", "clerks"], {"1.1-001"}, write=False)[0])
        self.assertEqual(self.repo.question(IDS[0]).read_text(encoding="utf-8"), before)
        author_terms.apply(self.root, EXAM, ["agent", "clerks"], None, write=True)
        q = load(self.repo.question(IDS[0]))
        self.assertEqual(q["supplement"]["en"], "Clerks do office work. An agent is a model with tools.")  # terms.json の順
        self.assertEqual(author_terms.check(self.root, None)[1], 0)
        self.assertEqual(validate.validate(self.root / "data", self.root / "data/questions")[0].errors, [])

    def test_order_after_doc_gaps(self):
        self.repo.add_gap(IDS[0])
        q = load(self.repo.question(IDS[0]))
        order = [k for k in q if k not in ("doc_gaps", "references", "source")] + ["doc_gaps", "references", "source"]
        dump(self.repo.question(IDS[0]), {k: q[k] for k in order})
        author_terms.apply(self.root, EXAM, ["clerks"], {IDS[0]}, write=True)
        keys = list(load(self.repo.question(IDS[0])))
        self.assertEqual(keys[keys.index("doc_gaps"):][:3], ["doc_gaps", "supplement", "references"])  # data-format.md の「2」の順

    def test_term_with_its_own_search_word(self):
        self.terms[0].update(term="事務員", match="clerks")
        dump(self.root / "docs/authoring/terms.json", {"terms": self.terms})
        self.assertIn("写す候補（事務員）", author_terms.apply(self.root, EXAM, ["事務員"], {"1.1-001"}, write=False)[0])

    def test_every_term_can_be_found_in_english(self):
        """日本語の用語は英文で見つからないので、match が要る。"""
        for t in author_terms.load_terms(ROOT):
            self.assertTrue(t.get("match", t["term"]).isascii(), t["term"])

    def test_difference_is_found(self):
        self.repo.edit(self.repo.question(IDS[0]), supplement={"ja": "事務員は、事務をしない人です。", "en": self.terms[0]["en"]})
        lines, n = author_terms.check(self.root, None)
        self.assertGreater(n, 0)
        self.assertIn("「clerks」の文面と違う", "\n".join(lines))

    def test_unknown_term(self):
        self.assertStops("terms.json にない用語", author_terms.apply, self.root, EXAM, ["x"], None, write=True)

    def choose(self, *names, **over):
        dump(self.root / "docs" / EXAM / "terms.json", {"schema": 1, "exam": EXAM, "terms": list(names), **over})

    def test_terms_chosen_for_the_exam(self):
        """選んだ用語は docs/<試験ID>/terms.json から読む。選んでいない用語の補足は、違いとして知らせる。"""
        self.choose("clerks")
        self.assertIn("写しました（clerks）", author_terms.apply(self.root, EXAM, None, {"1.1-001"}, write=True)[0])
        self.assertEqual(author_terms.check(self.root, None)[1], 0)
        self.choose("agent")
        lines, n = author_terms.check(self.root, None)
        self.assertEqual(n, 1)
        self.assertIn("「clerks」は、この試験で選んでいない用語です", "\n".join(lines))
        self.assertStops("--terms は付けないで", author_terms.apply, self.root, EXAM, ["clerks"], None, write=False)

    def test_bad_exam_file_is_refused(self):
        for want, names, over in (("にない用語", ["x"], {}), ("2つあります", ["agent", "agent"], {}), ("ではありません", ["agent"], {"exam": "other"}),
                                  ("配列にして", [], {"terms": "agent"})):
            self.choose(*names, **over)
            self.assertStops(want, author_terms.apply, self.root, EXAM, None, None, write=False)

    def test_past_exam_needs_terms(self):
        self.assertStops("--terms <用語,…> を付けて", author_terms.apply, self.root, EXAM, None, None, write=False)


if __name__ == "__main__":
    unittest.main()
