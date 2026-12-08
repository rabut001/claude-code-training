"""tools/check_ccar_f.py のテスト。

    python3 -m unittest discover -s tests
"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_ccar_f  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "questions" / "ccar-f" / "d1" / "ccarf-og-1.3-900.json"
QID = "ccarf-og-1.3-002"  # 計画（docs/ccar-f/plan/s3.json）にある1つ選ぶ問題


class Base(unittest.TestCase):
    """リポジトリの計画と台帳を一時フォルダに写し、そこで確かめる。"""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for rel in ("docs/ccar-f/sources.md", "docs/ccar-f/plan", "data/exams/ccar-f.json"):
            src, dst = ROOT / rel, self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if src.is_dir() else shutil.copy)(src, dst)
        self.qroot = self.tmp / "questions"
        (self.qroot / "ccar-f" / "d1").mkdir(parents=True)
        self.plan_path = self.tmp / "docs/ccar-f/plan/s3.json"

    # 計画
    def plan(self):
        return json.loads(self.plan_path.read_text(encoding="utf-8"))

    def save_plan(self, plan):
        self.plan_path.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")

    def item(self, plan, iid):
        return next(it for it in plan["items"] if it["id"] == iid)

    # 問題
    def question(self):
        q = json.loads(FIXTURE.read_text(encoding="utf-8"))
        q["id"] = QID
        q["subdomain"] = "1.3 Configure subagent invocation, context passing, and spawning"
        q["en"]["explanation"] = "Subagents start with only what the coordinator gives them."
        q["references"] = self.item(self.plan(), QID)["references"]
        return q

    def save_question(self, q, name=None):
        path = self.qroot / "ccar-f" / q["domain"] / f"{name or q['id']}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(q, ensure_ascii=False, indent=2), encoding="utf-8")

    def run_check(self, samples=None):
        r, summary = check_ccar_f.run(self.tmp, self.qroot, samples)
        return r, summary

    def assertError(self, r, text):
        self.assertTrue(any(text in e for e in r.errors), f"{text!r} がエラーにない: {r.errors}")

    def assertWarning(self, r, text):
        self.assertTrue(any(text in w for w in r.warnings), f"{text!r} が警告にない: {r.warnings}")


class Plans(Base):
    def test_repository_plan_has_no_errors(self):
        r, summary = self.run_check()
        self.assertEqual(r.errors, [])
        n = sum(it["ts"] == "1.2" for it in self.plan()["items"])  # 計画が増えても通るように数える
        self.assertIn(f"1.2 {n}/7", summary)

    def test_knowledge_distractor_needs_basis(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.3-003")["wrong"][0]["basis"] = []
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "basis が空です")

    def test_judgment_distractor_may_have_no_basis(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["wrong"][0]["basis"] = []
        self.save_plan(plan)
        self.assertEqual(self.run_check()[0].errors, [])

    def test_basis_must_be_in_register(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["correct"][0]["basis"] = ["S99"]
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "S99 が資料の台帳")

    def test_ts_must_fit_scenario(self):
        plan = self.plan()
        it = self.item(plan, "ccarf-og-1.2-001")
        it["id"], it["ts"] = "ccarf-og-1.4-001", "1.4"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "TS 1.4 はシナリオ s3 に置けません")

    def test_id_must_match_ts(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["ts"] = "1.3"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "id の TS と ts")

    def test_multi_needs_select_n(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.3-001")["ask"] = "most-effective"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "select-n")

    def test_multi_select_matches_correct(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.3-001")["select"] = 3
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "select を correct の数")

    def test_pattern_required(self):
        plan = self.plan()
        del self.item(plan, "ccarf-og-1.2-001")["pattern"]
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "pattern がありません")

    def test_unknown_pattern(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["pattern"] = "scenario"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "pattern は direct")

    def test_knowledge_pattern_needs_knowledge_distractor(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["pattern"] = "knowledge"  # 誤りの選択肢はどれも judgment
        self.save_plan(plan)
        r = self.run_check()[0]
        self.assertEqual(r.errors, [])
        self.assertWarning(r, "知識の誤り（kind: knowledge）の選択肢がありません")

    def test_pattern_over_target(self):
        targets_path = self.tmp / "docs/ccar-f/plan/targets.json"
        targets = json.loads(targets_path.read_text(encoding="utf-8"))
        targets["patterns"]["direct"] = 5
        targets_path.write_text(json.dumps(targets), encoding="utf-8")
        r, summary = self.run_check()
        self.assertWarning(r, "型 direct の問題が目安（5問）より多い（6問）")
        self.assertIn("型: direct 6/5、", summary)

    def test_unknown_trap(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["wrong"][0]["trap"] = "straw-man"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "straw-man")

    def test_over_target(self):
        plan = self.plan()
        base = self.item(plan, "ccarf-og-1.2-001")
        for n in range(4, 9):
            plan["items"].append(dict(base, id=f"ccarf-og-1.2-{n:03d}"))
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "TS 1.2 の問題が目標（7問）より多い（8問）")

    def test_references_required(self):
        plan = self.plan()
        del self.item(plan, "ccarf-og-1.2-001")["references"]
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "references がありません")

    def test_reference_url_must_be_in_register(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["references"] = [{"title": "Blog", "url": "https://example.com/post"}]
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "資料の台帳にありません")

    def test_reference_title_must_match_register(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["references"][0]["title"] = "Research system"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "題名は台帳のとおり")

    def test_reference_url_with_or_without_md(self):
        plan = self.plan()
        url = check_ccar_f.load_sources(self.tmp / "docs/ccar-f/sources.md")["S32"][1]
        self.assertTrue(url.endswith(".md"))
        self.item(plan, "ccarf-og-1.2-001")["references"] = [{"title": "Agent SDK: Subagents in the SDK", "url": url}]
        self.save_plan(plan)
        self.assertEqual(self.run_check()[0].errors, [])

    def test_duplicate_id(self):
        plan = self.plan()
        plan["items"].append(dict(self.item(plan, "ccarf-og-1.2-001")))
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "id が重複しています")


class Questions(Base):
    def test_matching_question_has_no_errors(self):
        self.save_question(self.question())
        r, summary = self.run_check()
        self.assertEqual(r.errors, [])
        self.assertIn(f"s3        {len(self.plan()['items']):>4}         1         1", summary)

    def test_question_not_in_plan(self):
        q = self.question()
        q["id"] = "ccarf-og-1.3-900"
        self.save_question(q)
        self.assertError(self.run_check()[0], "出題計画にありません")

    def test_fields_must_match_plan(self):
        q = self.question()
        q["difficulty"] = 3
        q["subdomain"] = "1.3 Subagents"
        self.save_question(q)
        r = self.run_check()[0]
        self.assertError(r, "difficulty が計画")
        self.assertError(r, "subdomain は 1.3")

    def test_option_count_must_match_plan(self):
        q = self.question()
        q["en"]["options"] = q["en"]["options"][:3]
        self.save_question(q)
        self.assertError(self.run_check()[0], "選択肢の数が計画（4個）")

    def test_every_option_needs_note(self):
        q = self.question()
        q["en"]["options"][0]["note"] = ""
        self.save_question(q)
        self.assertError(self.run_check()[0], "選択肢 a に note がありません")

    def test_explanation_required(self):
        q = self.question()
        q["en"]["explanation"] = ""
        self.save_question(q)
        self.assertError(self.run_check()[0], "explanation が空です")

    def test_references_must_match_plan(self):
        q = self.question()
        q["references"] = q["references"][:1]
        self.save_question(q)
        self.assertError(self.run_check()[0], "計画の references をそのまま写して")

    def test_wrong_place(self):
        self.save_question(self.question(), name="other-name")
        self.assertError(self.run_check()[0], "置き場所は")

    def test_task_tool_without_agent_name(self):
        q = self.question()
        q["en"]["question"] += " The coordinator uses the Task tool."
        self.save_question(q)
        self.assertWarning(self.run_check()[0], "G-1.3-a")

    def test_long_notes_and_explanation(self):
        q = self.question()
        q["en"]["options"][0]["note"] = " ".join(["word"] * 21)   # 誤りの選択肢（正解は c）
        q["en"]["options"][2]["note"] = " ".join(["word"] * 26)   # 正解
        q["en"]["explanation"] = " ".join(["word"] * 31)
        self.save_question(q)
        r = self.run_check()[0]
        self.assertWarning(r, "選択肢 a の note が 21 語です（誤りは 20 語まで）")
        self.assertWarning(r, "選択肢 c の note が 26 語です（正解は 25 語まで）")
        self.assertWarning(r, "explanation が 31 語です")
        self.assertWarning(r, "理由と解説の合計")

    def test_short_feedback_has_no_length_warning(self):
        self.save_question(self.question())
        r = self.run_check()[0]
        self.assertFalse(any("語です" in w and ("note" in w or "explanation" in w or "合計" in w) for w in r.warnings),
                         r.warnings)

    def test_allowed_tools_in_option(self):
        q = self.question()
        q["en"]["options"][1]["text"] = "Add the Task tool to the coordinator's `allowedTools` list."
        self.save_question(q)
        self.assertWarning(self.run_check()[0], "G-1.3-b")

    def test_task_tool_named_on_first_mention(self):
        q = self.question()
        q["en"]["question"] += " The coordinator calls the Task tool (named `Agent` in current versions of the Agent SDK)."
        q["en"]["options"][0]["text"] = "Make fewer Task tool calls."
        self.save_question(q)
        self.assertFalse(any("G-1.3-a" in w for w in self.run_check()[0].warnings))

    def test_task_tool_named_later_only(self):
        q = self.question()
        q["en"]["question"] += " The coordinator calls the Task tool."
        q["en"]["options"][0]["text"] = "Use the Task tool (named `Agent` in current versions of the Agent SDK) twice."
        self.save_question(q)
        self.assertWarning(self.run_check()[0], "G-1.3-a")

    def test_overlap_with_sample_questions(self):
        q = self.question()
        self.save_question(q)
        samples = self.tmp / "guide.txt"
        samples.write_text("9. Sample Questions\n\nQuestion 1: " + q["en"]["question"]
                           + "\nCorrect Answer: A. Because.\n", encoding="utf-8")
        r = self.run_check(samples)[0]
        self.assertWarning(r, "公式サンプル Q1 と言い回しが重なっています")

    def test_no_overlap_warning_for_unrelated_text(self):
        self.save_question(self.question())
        samples = self.tmp / "guide.txt"
        samples.write_text("9. Sample Questions\n\nQuestion 1: A CI job hangs waiting for interactive input "
                           "from the terminal during a nightly build.\nCorrect Answer: A.\n", encoding="utf-8")
        r = self.run_check(samples)[0]
        self.assertFalse(any("公式サンプル" in w for w in r.warnings), r.warnings)


class Blind(Base):
    def setUp(self):
        super().setUp()
        self.q = self.question()
        self.save_question(self.q)
        self.out = self.tmp / "blind"

    def test_sheet_hides_answer_and_notes(self):
        done = check_ccar_f.blind(self.tmp, self.qroot, self.out, None, "t")
        self.assertEqual(done, [QID])
        sheet = (self.out / "sheet.md").read_text(encoding="utf-8")
        only = (self.out / "options-only.md").read_text(encoding="utf-8")
        self.assertIn(self.q["en"]["question"], sheet)
        self.assertIn("Scenario: Multi-Agent Research System", sheet)
        self.assertNotIn(self.q["en"]["question"], only)
        self.assertNotIn(QID, sheet)
        self.assertNotIn(QID, only)
        for o in self.q["en"]["options"]:
            self.assertIn(o["text"], sheet)
            self.assertNotIn(o["note"], sheet)
            self.assertIn(o["text"], only)

    def test_key_maps_letters_to_answer(self):
        check_ccar_f.blind(self.tmp, self.qroot, self.out, None, "t")
        key = json.loads((self.out / "key.json").read_text(encoding="utf-8"))["Q1"]
        self.assertEqual(key["id"], QID)
        self.assertEqual(sorted(key["letters"].values()), ["a", "b", "c", "d"])
        self.assertEqual([key["letters"][l] for l in key["answer"]], self.q["answer"])
        sheet = (self.out / "sheet.md").read_text(encoding="utf-8")
        text = {o["id"]: o["text"] for o in self.q["en"]["options"]}
        for letter, oid in key["letters"].items():
            self.assertIn(f"{letter}. {text[oid]}", sheet)

    def test_unknown_id(self):
        with self.assertRaises(SystemExit):
            check_ccar_f.blind(self.tmp, self.qroot, self.out, ["ccarf-og-1.2-009"], "t")

    def test_grade(self):
        check_ccar_f.blind(self.tmp, self.qroot, self.out, None, "t")
        key = json.loads((self.out / "key.json").read_text(encoding="utf-8"))["Q1"]
        wrong = next(l for l in key["letters"] if l not in key["answer"])
        (self.out / "answers.json").write_text(json.dumps({
            "full": {"Q1": {"choice": key["answer"], "confidence": 4, "also_defensible": [wrong]}},
            "options_only": {"Q1": {"choice": [wrong], "confidence": 2}},
        }), encoding="utf-8")
        row = check_ccar_f.grade(self.out)[1]
        self.assertIn(QID, row)
        self.assertIn("○", row)
        self.assertIn(wrong, row)
        self.assertIn("外れ（2）", row)


if __name__ == "__main__":
    unittest.main()
