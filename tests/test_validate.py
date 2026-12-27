"""tools/validate.py と tools/build.py のテスト。

    python3 -m unittest discover -s tests
"""
import contextlib
import copy
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build  # noqa: E402
import validate  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures" / "questions"
SINGLE = "ccdv-f/d2/ccdvf-bz-d2-001.json"
MULTI = "ccdv-f/d7/ccdvf-bz-d7-005.json"
TODO = "ccar-p/d1/ccarp-bj-1.1-outcome-before-interface.json"
ORIGINAL = "ccar-f/d1/ccarf-og-1.3-900.json"
YES_NO = "ccar-p-2612/d3/ccarp2612-og-3.8-900.json"
PHASE = "ccar-p-2612/d3/ccarp2612-og-3.2-900.json"


class Base(unittest.TestCase):
    def setUp(self):
        # ツールが書く集計の表示（「ビルドを中止しました」など）で、テストの結果が読みにくくならないように隠す
        quiet = contextlib.redirect_stdout(io.StringIO())
        quiet.__enter__()
        self.addCleanup(quiet.__exit__, None, None, None)
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.qdir = self.tmp / "questions"
        shutil.copytree(FIXTURES, self.qdir)

    def load(self, rel):
        return json.loads((self.qdir / rel).read_text(encoding="utf-8"))

    def save(self, rel, q, *, new_rel=None):
        path = self.qdir / (new_rel or rel)
        if new_rel:
            (self.qdir / rel).unlink()
            path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(q, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def errors(self, **kw):
        report, _ = validate.validate(ROOT / "data", self.qdir, **kw)
        return report.errors

    def assertError(self, fragment, **kw):
        errs = self.errors(**kw)
        self.assertTrue(any(fragment in e for e in errs), f"'{fragment}' を含むエラーがありません: {errs}")


class ValidFixtures(Base):
    def test_fixtures_are_valid(self):
        self.assertEqual(self.errors(), [])

    def test_repo_data_is_valid(self):
        report, _ = validate.validate(ROOT / "data", ROOT / "data" / "questions")
        self.assertEqual(report.errors, [])


class InvalidQuestions(Base):
    def test_unknown_field(self):
        q = self.load(SINGLE); q["hint"] = "x"; self.save(SINGLE, q)
        self.assertError("仕様にないフィールド 'hint'")

    def test_answer_not_in_options(self):
        q = self.load(SINGLE); q["answer"] = ["z"]; self.save(SINGLE, q)
        self.assertError("en.options にない id")

    def test_option_ids_must_be_sequential(self):
        q = self.load(SINGLE); q["en"]["options"][1]["id"] = "c"; self.save(SINGLE, q)
        self.assertError("'b' にしてください")

    def test_single_with_two_answers(self):
        q = self.load(SINGLE); q["answer"] = ["a", "b"]; self.save(SINGLE, q)
        self.assertError("single の問題は")

    def test_multi_select_mismatch(self):
        q = self.load(MULTI); q["select"] = 3; self.save(MULTI, q)
        self.assertError("multi の問題は")

    def test_ja_option_ids_must_match_en(self):
        q = self.load(SINGLE); q["ja"]["options"].pop(); self.save(SINGLE, q)
        self.assertError("選択肢の id が en と一致しません")

    def test_ja_note_required_when_en_has_note(self):
        q = self.load(SINGLE); q["ja"]["options"][1]["note"] = ""; self.save(SINGLE, q)
        self.assertError("en に note があるので")

    def test_draft_requires_translation(self):
        q = self.load(TODO); q["ja"] = {"status": "draft"}; self.save(TODO, q)
        self.assertError("必須フィールド 'question'")

    def test_all_translated_statuses_accepted(self):
        """draft（確認前）・checked（AI の確認で OK）・reviewed（人が確認した）。docs/data-format.md「2-2」"""
        for status in ("draft", "checked", "reviewed"):
            q = self.load(SINGLE); q["ja"]["status"] = status; self.save(SINGLE, q)
            self.assertEqual(self.errors(), [], status)

    def test_unknown_status_rejected(self):
        q = self.load(SINGLE); q["ja"]["status"] = "approved"; self.save(SINGLE, q)
        self.assertError("todo / draft / checked / reviewed のどれか")

    def test_explanation_or_notes_required(self):
        q = self.load(TODO); q["en"]["options"][1]["note"] = ""; self.save(TODO, q)
        self.assertError("explanation が空の場合は")

    def test_newline_rejected(self):
        q = self.load(SINGLE); q["ja"]["question"] = "一行目\n二行目"; self.save(SINGLE, q)
        self.assertError("改行が含まれています")

    def test_wrong_folder(self):
        q = self.load(SINGLE)
        self.save(SINGLE, q, new_rel="ccdv-f/d3/ccdvf-bz-d2-001.json")
        self.assertError("置き場所を ccdv-f/d2/")

    def test_filename_must_match_id(self):
        q = self.load(SINGLE)
        self.save(SINGLE, q, new_rel="ccdv-f/d2/other.json")
        self.assertError("ファイル名を ccdvf-bz-d2-001.json にしてください")

    def test_duplicate_source_question(self):
        q = copy.deepcopy(self.load(SINGLE)); q["id"] = "ccdvf-bz-d2-999"
        self.save(SINGLE, q, new_rel="ccdv-f/d2/ccdvf-bz-d2-999.json")
        (self.qdir / SINGLE).write_text(json.dumps(self.load("ccdv-f/d2/ccdvf-bz-d2-999.json") | {"id": "ccdvf-bz-d2-001"}, ensure_ascii=False), encoding="utf-8")
        self.assertError("同じ元問題")

    def test_commit_must_match_exam_source(self):
        q = self.load(SINGLE); q["source"]["commit"] = "0" * 40; self.save(SINGLE, q)
        self.assertError("commit と一致しません")

    def test_unknown_source_abbr(self):
        q = self.load(SINGLE); q["id"] = "ccdvf-xx-d2-001"
        self.save(SINGLE, q, new_rel="ccdv-f/d2/ccdvf-xx-d2-001.json")
        self.assertError("出典の略号 'xx'")

    def test_non_mit_license(self):
        q = self.load(SINGLE); q["source"]["license"] = "CC-BY-4.0"; self.save(SINGLE, q)
        self.assertError("MIT 以外の出典は使えません")

    def test_broken_json(self):
        (self.qdir / SINGLE).write_text("{", encoding="utf-8")
        self.assertError("JSON の構文エラー")

    def test_supplement_is_optional_and_accepted(self):
        q = self.load(SINGLE)
        q = {**{k: v for k, v in q.items() if k not in ("references", "source")},
             "supplement": {"ja": "{a} が正解です。", "en": "{a} is correct."},
             "references": q["references"], "source": q["source"]}
        self.save(SINGLE, q)
        self.assertEqual(self.errors(), [])

    def test_supplement_rejects_unknown_keys(self):
        q = self.load(SINGLE); q["supplement"] = {"ja": "補足", "en": "note", "fr": "x"}; self.save(SINGLE, q)
        self.assertError("仕様にないフィールド 'fr'")

    def test_supplement_must_not_be_empty(self):
        q = self.load(SINGLE); q["supplement"] = {"ja": " ", "en": "note"}; self.save(SINGLE, q)
        self.assertError("supplement.ja: 空です")

    def test_supplement_requires_ja_and_en(self):
        q = self.load(SINGLE); q["supplement"] = {"ja": "補足"}; self.save(SINGLE, q)
        self.assertError("必須フィールド 'en'")

    def test_supplement_option_ref_must_exist(self):
        q = self.load(SINGLE); q["supplement"] = {"ja": "{z} は誤りです。", "en": "{z} is wrong."}; self.save(SINGLE, q)
        self.assertError("{z} は en.options にない選択肢です")

    def test_strict_counts(self):
        self.assertEqual(self.errors(), [])
        self.assertError("問題数が", strict_counts=True)


class Scenarios(Base):
    """シナリオを持つ試験（ccar-f）と、自作の問題。"""

    def test_scenario_is_required(self):
        q = self.load(ORIGINAL); del q["scenario"]; self.save(ORIGINAL, q)
        self.assertError("必須フィールド 'scenario'")

    def test_unknown_scenario(self):
        q = self.load(ORIGINAL); q["scenario"] = "s9"; self.save(ORIGINAL, q)
        self.assertError("ccar-f にないシナリオです")

    def test_domain_must_be_primary_domain_of_scenario(self):
        q = self.load(ORIGINAL); q["scenario"] = "s2"; self.save(ORIGINAL, q)
        self.assertError("シナリオ s2 の主な分野")

    def test_scenario_not_allowed_without_exam_scenarios(self):
        q = self.load(SINGLE); q["scenario"] = "s1"; self.save(SINGLE, q)
        self.assertError("シナリオを持たない試験です")

    def test_original_requires_every_note(self):
        q = self.load(ORIGINAL); q["en"]["options"][0]["note"] = ""; self.save(ORIGINAL, q)
        self.assertError("すべての選択肢に note が必要です")

    def test_original_source_keys(self):
        q = self.load(ORIGINAL); q["source"]["repo"] = "someone/repo"; self.save(ORIGINAL, q)
        self.assertError("仕様にないフィールド 'repo'")

    def test_original_id_format(self):
        q = self.load(ORIGINAL); q["id"] = "ccarf-og-sample"
        self.save(ORIGINAL, q, new_rel="ccar-f/d1/ccarf-og-sample.json")
        self.assertError("<TS>-<3桁の連番>")

    def test_original_id_must_match_domain(self):
        q = self.load(ORIGINAL); q["id"] = "ccarf-og-2.3-900"
        self.save(ORIGINAL, q, new_rel="ccar-f/d1/ccarf-og-2.3-900.json")
        self.assertError("ID の TS（2.x）と分野（d1）が一致しません")



class Dropdown(Base):
    """行ごとにドロップダウンで答えを選ぶ問題（docs/data-format.md の「2-5」）。"""

    def test_answer_must_cover_every_row(self):
        q = self.load(YES_NO); del q["answer"]["e"]; self.save(YES_NO, q)
        self.assertError("すべての行（a, b, c, d, e）の答えを1つずつ")

    def test_answer_must_be_a_choice(self):
        q = self.load(PHASE); q["answer"]["a"] = "gateway"; self.save(PHASE, q)
        self.assertError("行 a の答え 'gateway' は en.choices にありません")

    def test_answer_must_be_object(self):
        q = self.load(YES_NO); q["answer"] = ["a"]; self.save(YES_NO, q)
        self.assertError("行の id から答えの id へのオブジェクト")

    def test_select_is_row_count(self):
        q = self.load(YES_NO); q["select"] = 1; self.save(YES_NO, q)
        self.assertError("select を行の数（5）にしてください")

    def test_choices_required(self):
        q = self.load(YES_NO); del q["en"]["choices"]; self.save(YES_NO, q)
        self.assertError("必須フィールド 'choices'")

    def test_choices_only_for_dropdown(self):
        q = self.load(SINGLE); q["en"]["choices"] = [{"id": "yes", "text": "Yes"}, {"id": "no", "text": "No"}]; self.save(SINGLE, q)
        self.assertError("choices は dropdown の問題だけに書きます")

    def test_yes_no_order(self):
        q = self.load(YES_NO); q["en"]["choices"].reverse(); q["ja"]["choices"].reverse(); self.save(YES_NO, q)
        self.assertError("yes・no の2つを、この順番で")

    def test_yes_no_text(self):
        q = self.load(YES_NO); q["ja"]["choices"][0]["text"] = "はい"; self.save(YES_NO, q)
        self.assertError("'Yes' にしてください")

    def test_two_choices_must_be_yes_no(self):
        q = self.load(PHASE)
        for lang in ("en", "ja"):
            q[lang]["choices"] = q[lang]["choices"][:2]
        q["answer"]["f"] = "mcp-server"
        self.save(PHASE, q)
        self.assertError("3〜4個にしてください（いま 2 個）")

    def test_single_letter_choice_id(self):
        q = self.load(PHASE)
        for lang in ("en", "ja"):
            q[lang]["choices"][0]["id"] = "a"
        q["answer"] = {k: ("a" if v == "auth-server" else v) for k, v in q["answer"].items()}
        self.save(PHASE, q)
        self.assertError("2〜24文字にしてください")

    def test_ja_choices_must_match_en(self):
        q = self.load(PHASE); q["ja"]["choices"][2]["id"] = "api"; self.save(PHASE, q)
        self.assertError("答えの id が en と一致しません")

    def test_row_count(self):
        q = self.load(YES_NO)
        for lang in ("en", "ja"):
            q[lang]["options"] = q[lang]["options"][:2]
        q["answer"] = {"a": "yes", "b": "no"}; q["select"] = 2
        self.save(YES_NO, q)
        self.assertError("dropdown の行は3〜6個にしてください（いま 2 個）")

    def test_every_row_note_when_no_explanation(self):
        q = self.load(YES_NO); q["en"]["explanation"] = ""; q["ja"]["explanation"] = ""
        q["en"]["options"][1]["note"] = ""; q["ja"]["options"][1]["note"] = ""
        q["source"] = {"kind": "original", "license": "MIT"}
        self.save(YES_NO, q)
        self.assertError("dropdown ではすべての行")

    def test_supplement_can_point_to_rows(self):
        q = self.load(PHASE); q["supplement"] = {"ja": "{f} の補足。", "en": "About {f}."}; self.save(PHASE, q)
        self.assertEqual(self.errors(), [])

class Exams(Base):
    """試験ファイル（data/exams/）の検証。data/ を一時フォルダに複製して書き換える。"""

    def setUp(self):
        super().setUp()
        self.data = self.tmp / "data"
        shutil.copytree(ROOT / "data" / "exams", self.data / "exams")
        shutil.copyfile(ROOT / "data" / "editions.json", self.data / "editions.json")

    def exam(self, exam_id):
        return json.loads((self.data / "exams" / f"{exam_id}.json").read_text(encoding="utf-8"))

    def save_exam(self, ex):
        (self.data / "exams" / f"{ex['id']}.json").write_text(json.dumps(ex, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def errors(self, **kw):
        report, _ = validate.validate(self.data, self.qdir, **kw)
        return report.errors

    def test_repo_exams_are_valid(self):
        self.assertEqual(self.errors(), [])

    def test_edition_is_required(self):
        ex = self.exam("ccdv-f"); del ex["edition"]; self.save_exam(ex)
        self.assertError("必須フィールド 'edition'")

    def test_edition_date_must_exist(self):
        ex = self.exam("ccdv-f"); ex["edition"]["until"] = "2026-02-30"; self.save_exam(ex)
        self.assertError("YYYY-MM-DD の日付か null")

    def test_edition_from_must_not_be_after_until(self):
        ex = self.exam("ccdv-f"); ex["edition"] = {"from": "2026-12-07", "until": "2026-12-06"}; self.save_exam(ex)
        self.assertError("from が until より後")

    def test_question_id_must_use_exam_prefix(self):
        ex = self.exam("ccdv-f"); ex["id_prefix"] = "ccdvx"; self.save_exam(ex)
        self.assertError("'ccdvx-' で始めてください")

    def test_id_prefix_must_be_unique(self):
        ex = self.exam("ccar-p"); ex["id_prefix"] = "ccdvf"; self.save_exam(ex)
        self.assertError("id_prefix 'ccdvf' が複数の試験")

    def test_scenario_domain_must_exist(self):
        ex = self.exam("ccar-f"); ex["scenarios"][0]["domains"].append("d9"); self.save_exam(ex)
        self.assertError("domains にない分野です: 'd9'")

    def test_scenario_id_must_be_unique(self):
        ex = self.exam("ccar-f"); ex["scenarios"][1]["id"] = "s1"; self.save_exam(ex)
        self.assertError("シナリオID 's1' が重複しています")

    def test_original_source_has_no_commit(self):
        ex = self.exam("ccar-f"); ex["sources"][0]["commit"] = "0" * 40; self.save_exam(ex)
        self.assertError("仕様にないフィールド 'commit'")

    # ---- 版を確かめた日（data/editions.json。docs/data-format.md「4-3」） ----
    def editions(self):
        return json.loads((self.data / "editions.json").read_text(encoding="utf-8"))

    def save_editions(self, ed):
        (self.data / "editions.json").write_text(json.dumps(ed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def test_editions_file_is_required(self):
        (self.data / "editions.json").unlink()
        self.assertError("editions.json: ファイルがありません")

    def test_editions_checked_is_required(self):
        ed = self.editions(); ed["checked"] = None; self.save_editions(ed)
        self.assertError("版を確かめた日")
        ed["checked"] = "2026-13-01"; self.save_editions(ed)
        self.assertError("YYYY-MM-DD")

    def test_editions_must_list_every_current_exam(self):
        # 新しい試験を足して、確かめる対象に入れ忘れたとき
        new = {**self.exam("ccar-f"), "id": "ccao-f", "code": "CCAO-F", "id_prefix": "ccaof",
               "edition": {"from": None, "until": None}, "sources": []}
        self.save_exam(new)
        self.assertError("試験 'ccao-f' がありません")
        ed = self.editions(); ed["exams"]["ccao-f"] = "https://example.com/guide.pdf"; self.save_editions(ed)
        self.assertFalse([e for e in self.errors() if "試験 'ccao-f' がありません" in e])

    def test_editions_must_not_list_outdated_exam(self):
        ed = self.editions(); ed["exams"]["ccdv-f"] = "https://example.com/old.pdf"; self.save_editions(ed)
        self.assertError("旧版（2026-12-06 まで）なので、入れないでください")

    def test_edition_ending_after_checked_must_be_listed(self):
        # checked の時点でまだ受けられる版（until が checked 以降）は、確かめる対象に入れる
        ed = self.editions(); ed["checked"] = "2026-12-01"; self.save_editions(ed)
        self.assertError("試験 'ccdv-f' がありません")

    def test_editions_unknown_exam_and_bad_url(self):
        ed = self.editions(); ed["exams"]["nope"] = "http://example.com"; self.save_editions(ed)
        self.assertError("data/exams/ にない試験です")
        self.assertError("試験ガイドの URL（https://）")

    def test_unknown_exam_option(self):
        self.assertError("試験 'nope' がありません", only_exam="nope")

    def test_new_edition_can_hold_same_source_question(self):
        """試験ガイドの新しい版は別の試験として足す。同じ元問題を二重に持ってよい。"""
        old = self.exam("ccdv-f")
        old["edition"]["until"] = "2026-12-06"
        new = {**copy.deepcopy(old), "id": "ccdv-f-2612", "id_prefix": "ccdvf2612",
               "edition": {"from": "2026-12-07", "until": None}}
        self.save_exam(old)
        self.save_exam(new)
        q = self.load(SINGLE)
        q["id"], q["exam"] = "ccdvf2612-bz-d2-001", "ccdv-f-2612"
        target = self.qdir / "ccdv-f-2612/d2/ccdvf2612-bz-d2-001.json"
        target.parent.mkdir(parents=True)
        target.write_text(json.dumps(q, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])


class Build(Base):
    def test_build_outputs_bundles(self):
        out = self.tmp / "out"
        self.assertEqual(build.build(ROOT / "data", self.qdir, out), 0)
        index = json.loads((out / "index.json").read_text(encoding="utf-8"))
        counts = {e["id"]: (e["count"], e["translated"]) for e in index["exams"]}
        # サンプル問題のある試験だけが出る（問題が0問の試験は出さない）
        self.assertEqual(counts, {"ccdv-f": (2, 2), "ccar-p": (1, 0), "ccar-p-2612": (2, 2), "ccar-f": (1, 0)})
        self.assertEqual(index["editions_checked"], json.loads((ROOT / "data" / "editions.json").read_text(encoding="utf-8"))["checked"])
        editions = {e["id"]: e["edition"] for e in index["exams"]}
        self.assertEqual(editions["ccdv-f"], {"from": None, "until": "2026-12-06"})
        self.assertEqual(editions["ccar-f"], {"from": "2026-03-12", "until": "2026-12-09"})
        bundle = json.loads((out / "ccar-f.json").read_text(encoding="utf-8"))
        self.assertEqual([s["id"] for s in bundle["exam"]["scenarios"]], ["s1", "s2", "s3", "s4", "s5", "s6"])
        bundle = json.loads((out / "ccdv-f.json").read_text(encoding="utf-8"))
        self.assertEqual([q["id"] for q in bundle["questions"]], ["ccdvf-bz-d2-001", "ccdvf-bz-d7-005"])
        self.assertTrue((out / "NOTICE.md").exists())

    def test_build_hides_exam_without_questions(self):
        """問題が0問の試験は、一覧にもファイルにも出さない。1問でも入れば（和訳がまだでも）出す"""
        out = self.tmp / "out"

        def built():
            self.assertEqual(build.build(ROOT / "data", self.qdir, out), 0)
            index = json.loads((out / "index.json").read_text(encoding="utf-8"))
            files = {p.name for p in out.glob("*.json")} - {"index.json"}
            self.assertEqual({e["file"] for e in index["exams"]}, files)
            return {e["id"] for e in index["exams"]}

        self.assertTrue((ROOT / "data" / "exams" / "ccar-f.json").exists())
        self.assertIn("ccar-f", built())  # 未訳の1問だけ
        shutil.rmtree(self.qdir / "ccar-f")
        self.assertEqual(built(), {"ccdv-f", "ccar-p", "ccar-p-2612"})  # 前のビルドの ccar-f.json も残らない

    def test_build_hides_unchecked_translation(self):
        """draft の和訳は確認前なので公開しない（docs/data-format.md「2-2」）"""
        q = self.load(SINGLE); q["ja"]["status"] = "draft"; self.save(SINGLE, q)
        q = self.load(MULTI); q["ja"]["status"] = "reviewed"; self.save(MULTI, q)
        out = self.tmp / "out"
        self.assertEqual(build.build(ROOT / "data", self.qdir, out), 0)
        bundle = json.loads((out / "ccdv-f.json").read_text(encoding="utf-8"))
        ja = {q["id"]: q["ja"] for q in bundle["questions"]}
        self.assertEqual(ja["ccdvf-bz-d2-001"], {"status": "draft"})
        self.assertEqual(ja["ccdvf-bz-d7-005"]["status"], "reviewed")
        self.assertIn("question", ja["ccdvf-bz-d7-005"])
        index = json.loads((out / "index.json").read_text(encoding="utf-8"))
        self.assertEqual({e["id"]: e["translated"] for e in index["exams"]}["ccdv-f"], 1)

    def test_build_is_deterministic(self):
        a, b = self.tmp / "a", self.tmp / "b"
        build.build(ROOT / "data", self.qdir, a)
        build.build(ROOT / "data", self.qdir, b)
        for name in ("index.json", "ccdv-f.json", "ccar-p.json", "ccar-f.json"):
            self.assertEqual((a / name).read_bytes(), (b / name).read_bytes())

    def test_build_stops_on_error(self):
        q = self.load(SINGLE); q["answer"] = ["z"]; self.save(SINGLE, q)
        out = self.tmp / "out"
        self.assertEqual(build.build(ROOT / "data", self.qdir, out), 1)
        self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
