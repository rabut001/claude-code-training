"""試験の設定（docs/<試験ID>/exam.json。tools/exam_config.py）と、それを使う確認のテスト。

    python3 -m unittest discover -s tests
"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_ccar_f  # noqa: E402
import exam_config  # noqa: E402
import fetch_sources  # noqa: E402

BASE_ASKS = {"first-step", "most-effective", "root-cause", "best-approach", "evaluate-proposal", "select-n"}


class Load(unittest.TestCase):
    """approval-3-2.md の「4-2」の例の形（CCDV-P の仮の値）を読む。"""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.conf = {
            "schema": 1, "exam": "ccdv-p", "plan_format": 2, "questions_ref": "app/ccdv-p-batches",
            "axes": ["setting", "material"], "types": ["single"],
            "asks": ["first-step", "most-effective", "root-cause", "best-approach", "evaluate-proposal"],
            "banned_traps": ["nonexistent-feature"],
            "words": {"stem": [80, 120], "stem_max": 140, "option": [15, 35]},
            "first_mentions": [], "banned_terms": [],
        }
        self.write("data/exams/ccdv-p.json", {"id": "ccdv-p", "id_prefix": "ccdvp"})

    def write(self, rel, obj):
        path = self.tmp / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")

    def load(self, **changes):
        conf = {k: v for k, v in {**self.conf, **changes}.items() if v is not None}
        self.write("docs/ccdv-p/exam.json", conf)
        return exam_config.load_exam(self.tmp, "ccdv-p")

    def assertBad(self, *fragments, **changes):
        with self.assertRaises(exam_config.ConfigError) as cm:
            self.load(**changes)
        for f in fragments:
            self.assertIn(f, str(cm.exception))

    def test_example_is_valid(self):
        ex = self.load(_comment="メモ")
        self.assertEqual((ex.prefix, ex.plan_format, ex.questions_ref), ("ccdvp", 2, "app/ccdv-p-batches"))
        self.assertEqual((ex.stem_words, ex.stem_max, ex.dropdown_stem_words), ((80, 120), 140, None))

    def test_unknown_exam_is_error(self):
        self.load()
        for name in ("ccdv-x", "../docs/ccdv-p", ""):
            with self.assertRaises(exam_config.ConfigError) as cm:
                exam_config.load_exam(self.tmp, name)
            self.assertIn("使える試験: ccdv-p", str(cm.exception))

    def test_all_mistakes_are_listed_at_once(self):
        self.assertBad("axes の 'place'", "asks の 'why'", "schema は 1", "words がありません",
                       axes=["place"], asks=["why"], schema=2, words=None)

    def test_names_must_be_known(self):
        self.assertBad("types の 'essay'", types=["essay"])
        self.assertBad("banned_traps の 'nope'", banned_traps=["nope"])
        self.assertBad("asks は1つ以上", asks=[])

    def test_exam_must_match_folder(self):
        self.assertBad("exam はフォルダの名前と同じ 'ccdv-p'", exam="ccdv-f")

    def test_plan_format(self):
        self.assertBad("plan_format は 1 か 2", plan_format=3)
        self.assertBad("plan_format は 1 か 2", plan_format=True)

    def test_types_need_their_asks(self):
        self.assertBad("select-n を入れてください", types=["single", "multi"])
        self.assertBad("types に dropdown がある", "words.dropdown_stem がありません", types=["single", "dropdown"])

    def test_words(self):
        self.assertBad("目安の上（120）より小さく", words={"stem": [80, 120], "stem_max": 110, "option": [15, 35]})
        self.assertBad("words.option は目安の [下, 上]", words={"stem": [80, 120], "option": [35, 15]})
        self.assertBad("words に知らない項目 row", words={"stem": [80, 120], "option": [15, 35], "row": [8, 20]})

    def test_terms(self):
        self.assertBad("first_mentions の write には、term", first_mentions=[{"term": "Task tool", "write": "Agent tool"}])
        self.assertBad("banned_terms は", banned_terms=["allowedTools"])

    def test_unfilled_template(self):
        self.assertBad("書きかけです", "words.stem[1]: <上>", words={"stem": [80, "<上>"], "option": [15, 35]})
        self.write("data/exams/ccdv-p.json", {"id_prefix": "<略号>"})
        self.assertBad("id_prefix（問題IDの略号）がまだありません")

    def test_repository_configs_keep_past_values(self):
        """過去の3試験は、設定をコードに書いていたとき（EXAMS）と同じ値のまま。"""
        f, d, p = (exam_config.load_exam(ROOT, n) for n in ("ccar-f", "ccdv-f-2612", "ccar-p-2612"))
        self.assertEqual([x.prefix for x in (f, d, p)], ["ccarf", "ccdvf2612", "ccarp2612"])
        self.assertEqual([x.plan_format for x in (f, d, p)], [1, 1, 1])
        self.assertEqual([x.questions_ref for x in (f, d, p)],
                         ["content/ccar-f-author", "content/ccdv-f-2612-author", "content/ccar-p-2612-author"])
        self.assertEqual([x.axes for x in (f, d, p)], [("scenario",), ("setting", "material"), ("setting", "material")])
        self.assertEqual([x.types for x in (f, d, p)], [("single", "multi"), ("single", "multi"), ("single", "dropdown")])
        self.assertEqual((f.asks, d.asks), (BASE_ASKS, BASE_ASKS))
        self.assertEqual(p.asks, BASE_ASKS | {"binding-constraint", "fails-first", "missing-element"} | exam_config.DROPDOWN_ASKS)
        self.assertEqual([x.banned_traps for x in (f, d, p)], [set(), {"nonexistent-feature"}, {"nonexistent-feature"}])
        self.assertEqual([(x.stem_words, x.option_words) for x in (f, d, p)],
                         [((30, 100), (8, 35)), ((30, 100), (8, 35)), ((50, 110), (10, 35))])
        self.assertEqual((p.dropdown_stem_words, [x.stem_max for x in (f, d, p)]), ((50, 90), [None] * 3))


class CommandLine(unittest.TestCase):
    def run_main(self, main, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = main(list(argv))
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def test_unknown_exam_stops_both_tools(self):
        for main in (check_ccar_f.main, fetch_sources.main):
            code, out, _ = self.run_main(main, "--exam", "ccdv-x")
            self.assertIn("試験 'ccdv-x' の設定", str(code))
            self.assertEqual(out, "")

    def test_exam_is_required(self):
        """付け忘れたときに、別の試験を確かめて「エラー 0 件」と出さない。"""
        for main in (check_ccar_f.main, fetch_sources.main):
            code, out, _ = self.run_main(main)
            self.assertIn("--exam <試験ID> を付けてください", str(code))
            self.assertIn("ccar-f", str(code))
            self.assertEqual(out, "")
        self.assertEqual(self.run_main(check_ccar_f.main, "--exam", "ccar-f", "--questions-ref"), (0, "content/ccar-f-author\n", ""))


class PlanFormat2(unittest.TestCase):
    """plan_format 2 の計画と問題。計画は、段階3-1の試しの計画（writer-eval/plan-new-922.json と同じ形）を CCAR-P 2612 の資料で確かめる。"""

    EXAM = "ccar-p-2612"
    ID = "ccarp2612-og-3.4-001"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for rel in (f"docs/{self.EXAM}/sources.md", f"docs/{self.EXAM}/plan/targets.json", f"docs/{self.EXAM}/exam.json",
                    f"data/exams/{self.EXAM}.json"):
            (self.tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / rel, self.tmp / rel)
        self.set_conf(plan_format=2)
        self.item = {
            "id": self.ID, "domain": "d3", "ts": "3.4", "setting": "public-sector", "material": "requirement",
            "verified": "2026-12-24", "type": "single", "select": 1, "difficulty": 2, "pattern": "tradeoff", "ask": "best-approach",
            "situation": "A city's housing benefit office runs an assistant that answers residents' questions.",
            "keep": ["The assistant and the published rules are inside the city's account."],
            "withhold": [],
            "question": "Which monitoring strategy best meets the city's requirements?",
            "tests": "Wrong answers need a quality signal measured continuously on production traffic.",
            "correct": [{"point": "Grade a sample inside the account.", "basis": ["S86"]}],
            "wrong": [{"point": f"Wrong {i}.", "why_wrong": "It breaks the data rule.", "kind": "judgment", "trap": t, "basis": ["S86"]}
                      for i, t in enumerate(("ignores-constraint", "unreliable-proxy", "after-the-fact"))],
            "references": [],
            "avoid": ["Wrong 1 falls to the data rule."],
        }
        title, url = check_ccar_f.load_sources(self.tmp / f"docs/{self.EXAM}/sources.md")["S86"]
        self.item["references"] = [{"title": title, "url": url}]

    def set_conf(self, **changes):
        path = self.tmp / f"docs/{self.EXAM}/exam.json"
        path.write_text(json.dumps({**json.loads(path.read_text(encoding="utf-8")), **changes}), encoding="utf-8")

    def run_check(self, written=None, **changes):
        it = {k: v for k, v in {**self.item, **changes}.items() if v is not None}
        path = self.tmp / f"docs/{self.EXAM}/plan/d3/{self.ID}.json"
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(it), encoding="utf-8")
        if written:
            q = self.tmp / f"questions/{self.EXAM}/d3/{self.ID}.json"
            q.parent.mkdir(parents=True, exist_ok=True)
            q.write_text(json.dumps(written), encoding="utf-8")
        return check_ccar_f.run(self.tmp, self.tmp / "questions", None, exam=self.EXAM)[0]

    def assertError(self, fragment, **changes):
        errs = self.run_check(**changes).errors
        self.assertTrue(any(fragment in e for e in errs), f"{fragment!r} がエラーにない: {errs}")

    def test_minimal_plan(self):
        self.assertEqual(self.run_check().errors, [])

    def test_optional_keys(self):
        r = self.run_check(show=['{"type": "overloaded_error"}'],
                           gaps=[{"id": "G-2.1-a", "handling": "compatible"}, {"id": "G-3.4-b", "handling": "guide"}])
        self.assertEqual(r.errors, [])

    def test_required_keys(self):
        for k in ("keep", "withhold", "question", "avoid"):
            self.assertError(f"{k} がありません", **{k: None})

    def test_shapes(self):
        self.assertError("keep は1つ以上", keep=[])
        self.assertError("keep は1つ以上", keep="text")
        self.assertError("withhold は空でない文字列の配列", withhold=[""])
        self.assertError("question が空です", question=" ")
        self.assertError("show は1つ以上", show=[])
        self.assertError("avoid は1つ以上", avoid=[])
        self.assertError("avoid は空でない文字列の配列", avoid="text")

    def test_gaps(self):
        self.assertError("gaps は1つ以上", gaps=[])
        self.assertError('{ "id", "handling" }', gaps=[{"id": "G-2.1-a"}])
        for bad in ("2.1-a", "G-2.1-A", "G-2.1-ab", 3):
            self.assertError("G-<スキルの番号>-<英小文字1字>", gaps=[{"id": bad, "handling": "guide"}])
        self.assertError("スキル 9.9 が", gaps=[{"id": "G-9.9-a", "handling": "guide"}])
        self.assertError("handling は compatible か guide", gaps=[{"id": "G-2.1-a", "handling": "CHANGED"}])
        self.assertError("G-2.1-a が重複", gaps=[{"id": "G-2.1-a", "handling": "guide"}] * 2)

    def test_format_1_rejects_new_keys(self):
        self.set_conf(plan_format=1)
        self.assertError("知らない項目 keep があります")
        r = self.run_check(keep=None, withhold=None, question=None, avoid=None)
        self.assertEqual(r.errors, [])

    def test_unfilled_targets(self):
        path = self.tmp / f"docs/{self.EXAM}/plan/targets.json"
        path.write_text(json.dumps({**json.loads(path.read_text(encoding="utf-8")), "total": "<全体の数>"}), encoding="utf-8")
        self.assertError("total: <全体の数>")

    # ---- 問題：語数、使わない手口、名前の決まり ----
    def question(self, stem, option="Keep the text inside."):
        return {"id": self.ID, "domain": "d3", "type": "single", "select": 1, "difficulty": 2, "answer": ["a"],
                "subdomain": "", "references": self.item["references"], "source": {"kind": "original", "license": "MIT"},
                "en": {"question": stem, "explanation": "Because.",
                       "options": [{"id": i, "text": option, "note": "Note."} for i in "abcd"]}, "ja": {"status": "todo"}}

    def stem_warnings(self, n):
        return [w for w in self.run_check(self.question(" ".join(["word"] * n))).warnings if "問題文が" in w]

    def test_stem_length_has_two_messages(self):
        self.set_conf(words={"stem": [80, 120], "stem_max": 140, "option": [1, 35], "dropdown_stem": [50, 90]})
        self.assertEqual(self.stem_warnings(120), [])
        self.assertIn("問題文が 121 語です（目安は 80〜120 語、上限は 140 語）", self.stem_warnings(121)[0])
        self.assertIn("問題文が 140 語です", self.stem_warnings(140)[0])
        over = self.stem_warnings(141)
        self.assertEqual(len(over), 1)
        self.assertIn("問題文が 141 語で、上限の 140 語を超えています", over[0])

    def test_banned_trap_warns(self):
        self.set_conf(banned_traps=["after-the-fact"])
        self.assertTrue(any("誤りの手口 after-the-fact を使いません" in w for w in self.run_check().warnings))

    def test_terms_come_from_config(self):
        self.set_conf(banned_terms=[{"term": "budget_tokens", "why": "G-2.1-a"}],
                      first_mentions=[{"term": "Agent tool", "write": "the Agent tool (formerly Task)"}])
        r = self.run_check(self.question("They set budget_tokens. They call the Agent tool."))
        self.assertTrue(any("question に budget_tokens が出ています（G-2.1-a）" in w for w in r.warnings), r.warnings)
        self.assertTrue(any("Agent tool の初出に" in w for w in r.warnings), r.warnings)
        r = self.run_check(self.question("They call the Agent tool (formerly Task). The Agent tool ran."))
        self.assertFalse(any("初出" in w or "出ています" in w for w in r.warnings), r.warnings)


if __name__ == "__main__":
    unittest.main()
