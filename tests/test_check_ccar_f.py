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
import exam_config  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "questions" / "ccar-f" / "d1" / "ccarf-og-1.3-900.json"
QID = "ccarf-og-1.3-002"  # 計画（docs/ccar-f/plan/d1/ccarf-og-1.3-002.json）にある1つ選ぶ問題


class Base(unittest.TestCase):
    """リポジトリの計画と台帳を一時フォルダに写し、そこで確かめる。"""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for rel in ("docs/ccar-f/exam.json", "docs/ccar-f/sources.md", "docs/ccar-f/plan", "data/exams/ccar-f.json"):
            src, dst = ROOT / rel, self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if src.is_dir() else shutil.copy)(src, dst)
        self.qroot = self.tmp / "questions"
        (self.qroot / "ccar-f" / "d1").mkdir(parents=True)
        self.plan_dir = self.tmp / "docs/ccar-f/plan"

    # 計画（plan/<分野>/<問題ID>.json を、{"items": [...]} の形でまとめて読み書きする）
    def plan(self):
        return {"items": [json.loads(f.read_text(encoding="utf-8")) for f in sorted(self.plan_dir.glob("*/*.json"))]}

    def save_plan(self, plan):
        for f in self.plan_dir.glob("*/*.json"):
            f.unlink()
        for it in plan["items"]:
            path = self.plan_dir / it["domain"] / f"{it['id']}.json"
            path.parent.mkdir(exist_ok=True)
            path.write_text(json.dumps(it, ensure_ascii=False, indent=2), encoding="utf-8")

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
        r, summary = check_ccar_f.run(self.tmp, self.qroot, samples, exam="ccar-f")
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
        self.item(plan, "ccarf-og-1.4-001")["scenario"] = "s3"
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
        n = sum(it["pattern"] == "direct" for it in self.plan()["items"])  # 計画が増えても通るように数える
        self.assertGreater(n, 5)
        r, summary = self.run_check()
        self.assertWarning(r, f"型 direct の問題が目安（5問）より多い（{n}問）")
        self.assertIn(f"型: direct {n}/5、", summary)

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
        src = self.plan_dir / "d1" / "ccarf-og-1.2-001.json"
        (self.plan_dir / "d3").mkdir(exist_ok=True)
        shutil.copy(src, self.plan_dir / "d3" / src.name)
        r = self.run_check()[0]
        self.assertError(r, "id が重複しています")
        self.assertError(r, "domain はフォルダ名と同じ 'd3'")

    def test_id_must_match_file_name(self):
        src = self.plan_dir / "d1" / "ccarf-og-1.2-001.json"
        src.rename(src.with_name("ccarf-og-1.2-099.json"))
        self.assertError(self.run_check()[0], "id はファイル名と同じ 'ccarf-og-1.2-099'")

    def test_scenario_must_exist(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["scenario"] = "s9"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "scenario 's9' は試験ファイルのシナリオではありません")

    def test_verified_must_be_date(self):
        plan = self.plan()
        self.item(plan, "ccarf-og-1.2-001")["verified"] = "yesterday"
        self.save_plan(plan)
        self.assertError(self.run_check()[0], "verified は YYYY-MM-DD")

    def test_scenario_files_are_not_used(self):
        (self.plan_dir / "s3.json").write_text('{"scenario": "s3", "items": []}', encoding="utf-8")
        self.assertError(self.run_check()[0], "1問ずつ置いてください")


class Questions(Base):
    def test_matching_question_has_no_errors(self):
        self.save_question(self.question())
        r, summary = self.run_check()
        self.assertEqual(r.errors, [])
        items = [it for it in self.plan()["items"] if it["scenario"] == "s3"]  # 計画が増えても通るように数える
        multi = sum(it["type"] == "multi" for it in items)
        self.assertIn(f"s3        {len(items):>4}    37         1  {multi:>8}", summary)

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
        self.assertWarning(self.run_check()[0], "Task tool の初出に")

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

    def test_disallowed_tools_is_not_allowed_tools(self):
        q = self.question()
        q["en"]["options"][1]["text"] = "Add `Write` and `Edit` to `disallowedTools` in the explorer's definition."
        self.save_question(q)
        self.assertFalse(any("G-1.3-b" in w for w in self.run_check()[0].warnings))

    def test_task_tool_named_on_first_mention(self):
        q = self.question()
        q["en"]["question"] += " The coordinator calls the Task tool (named `Agent` in current versions of the Agent SDK)."
        q["en"]["options"][0]["text"] = "Make fewer Task tool calls."
        self.save_question(q)
        self.assertFalse(any("の初出に" in w for w in self.run_check()[0].warnings))

    def test_task_tool_named_later_only(self):
        q = self.question()
        q["en"]["question"] += " The coordinator calls the Task tool."
        q["en"]["options"][0]["text"] = "Use the Task tool (named `Agent` in current versions of the Agent SDK) twice."
        self.save_question(q)
        self.assertWarning(self.run_check()[0], "Task tool の初出に")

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
        done = check_ccar_f.blind(self.tmp, self.qroot, self.out, None, "t", "ccar-f")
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
        check_ccar_f.blind(self.tmp, self.qroot, self.out, None, "t", "ccar-f")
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
            check_ccar_f.blind(self.tmp, self.qroot, self.out, ["ccarf-og-1.2-009"], "t", "ccar-f")

    def test_grade(self):
        check_ccar_f.blind(self.tmp, self.qroot, self.out, None, "t", "ccar-f")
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


class Allocation(Base):
    def targets(self):
        return json.loads((self.tmp / "docs/ccar-f/plan/targets.json").read_text(encoding="utf-8"))

    def save_targets(self, t):
        (self.tmp / "docs/ccar-f/plan/targets.json").write_text(json.dumps(t, ensure_ascii=False), encoding="utf-8")

    def test_repository_allocation_sums_to_targets(self):
        t = self.targets()
        total = 0
        for ts, info in t["task_statements"].items():
            self.assertEqual(sum(info["allocation"].values()), info["items"], ts)
            total += info["items"]
        self.assertEqual(total, t["total"])

    def test_allocation_must_fit_scenarios(self):
        t = self.targets()
        t["task_statements"]["1.2"]["allocation"] = {"s1": 7}
        self.save_targets(t)
        self.assertError(self.run_check()[0], "s1 は、この TS を置けるシナリオではありません")

    def test_allocation_must_sum_to_items(self):
        t = self.targets()
        t["task_statements"]["1.3"]["allocation"] = {"s3": 5, "s4": 1}
        self.save_targets(t)
        self.assertError(self.run_check()[0], "allocation の合計（6）が問題数（7）と違います")

    def test_plan_over_allocation(self):
        t = self.targets()
        t["task_statements"]["1.3"]["allocation"] = {"s3": 1, "s4": 6}
        self.save_targets(t)
        self.assertError(self.run_check()[0], "TS 1.3 の s3 の問題が配分（1問）より多い")


class Status(Base):
    def setUp(self):
        super().setUp()
        self.vpath = self.tmp / "docs/ccar-f/review/verdicts.json"
        self.vpath.parent.mkdir(parents=True, exist_ok=True)

    def save_verdicts(self, v):
        self.vpath.write_text(json.dumps(v), encoding="utf-8")

    def sha(self):
        path = self.qroot / "ccar-f" / "d1" / f"{QID}.json"
        return check_ccar_f.review_sha256(json.loads(path.read_text(encoding="utf-8")))

    def status(self):
        r, text = check_ccar_f.run(self.tmp, self.qroot, None, exam="ccar-f", with_status=True)
        return r, text

    def test_planned_and_unreviewed(self):
        self.save_question(self.question())
        r, text = self.status()
        self.assertEqual(r.errors, [])
        self.assertIn("Claude レビュー：1問（1.3-002）", text)
        self.assertIn("Codex 作問：", text)
        self.assertNotIn("1.3-002", text.split("Codex 作問：")[1].splitlines()[0])

    def test_fix_then_changed_is_rereview(self):
        q = self.question()
        self.save_question(q)
        self.save_verdicts({QID: {"verdict": "fix", "round": 1, "sha256": self.sha(), "batch": "t"}})
        self.assertIn("Codex 直し：1問（1.3-002）", self.status()[1])
        q["en"]["explanation"] = "Subagents see only their own prompt and the spawning call."
        self.save_question(q)
        self.assertIn("Claude 再レビュー：1問（1.3-002）", self.status()[1])

    def test_pass_and_user_check(self):
        self.save_question(self.question())
        self.save_verdicts({QID: {"verdict": "pass", "round": 1, "sha256": self.sha(), "batch": "t", "user": "pending"}})
        r, text = self.status()
        self.assertEqual(r.errors, [])
        self.assertIn("ユーザー 作風の確認：1問（1.3-002）", text)
        self.assertRegex(text, r"\n1\.3 .* 1 +0\n")  # 合格 1、捨てた 0

    def test_translation_keeps_pass(self):
        # 和訳（ja）と補足（supplement）はレビューの対象ではないので、足しても再レビューにならない
        q = self.question()
        self.save_question(q)
        self.save_verdicts({QID: {"verdict": "pass", "round": 1, "sha256": self.sha(), "batch": "t"}})
        q["ja"] = {"status": "draft", "question": "訳した問題文です。",
                   "options": [{"id": o["id"], "text": "訳", "note": "訳です。"} for o in q["en"]["options"]],
                   "explanation": "訳した解説です。"}
        q["supplement"] = {"ja": "補足です。", "en": "A supplement."}
        self.save_question(q)
        text = self.status()[1]
        self.assertNotIn("再レビュー：1問", text)
        self.assertRegex(text, r"\n1\.3 .* 1 +0\n")  # 合格 1、捨てた 0
        q["en"]["question"] += " Changed."
        self.save_question(q)
        self.assertIn("Claude 再レビュー：1問（1.3-002）", self.status()[1])

    def test_pass_needs_sha(self):
        self.save_question(self.question())
        self.save_verdicts({QID: {"verdict": "pass", "round": 1, "batch": "t"}})
        self.assertError(self.status()[0], "sha256（--sha で表示）を書いてください")

    def test_dropped_must_leave_plan(self):
        self.save_verdicts({QID: {"verdict": "drop", "round": 3, "batch": "t"}})
        self.assertError(self.status()[0], "捨てた問題が計画に残っています")

    def test_dropped_id_counts_in_sequence(self):
        plan = self.plan()
        plan["items"] = [it for it in plan["items"] if it["id"] != "ccarf-og-1.2-004"]
        self.save_plan(plan)
        self.assertWarning(self.run_check()[0], "TS 1.2 の連番")
        self.save_verdicts({"ccarf-og-1.2-004": {"verdict": "drop", "round": 3, "batch": "t"}})
        r, text = self.status()
        self.assertFalse(any("TS 1.2 の連番" in w for w in r.warnings), r.warnings)
        self.assertRegex(text, r"\n1\.2 .* 1\n")  # 捨てた 1

    def test_unknown_verdict(self):
        self.save_verdicts({QID: {"verdict": "ok", "round": 1, "batch": "t"}})
        self.assertError(self.status()[0], "verdict は")



class Ccdvf2612(unittest.TestCase):
    """--exam ccdv-f-2612：シナリオの代わりに現場（setting）と材料（material）がある。"""

    PID = "ccdvf2612-og-2.1-001"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for rel in ("docs/ccdv-f-2612/exam.json", "docs/ccdv-f-2612/sources.md", "docs/ccdv-f-2612/plan", "data/exams/ccdv-f-2612.json"):
            src, dst = ROOT / rel, self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if src.is_dir() else shutil.copy)(src, dst)
        self.qroot = self.tmp / "questions"
        self.qroot.mkdir()
        self.path = self.tmp / "docs/ccdv-f-2612/plan/d2" / f"{self.PID}.json"

    def run_check(self):
        return check_ccar_f.run(self.tmp, self.qroot, None, exam="ccdv-f-2612")

    def edit(self, **kw):
        it = json.loads(self.path.read_text(encoding="utf-8"))
        it.update(kw)
        self.path.write_text(json.dumps(it), encoding="utf-8")
        return it

    def copy_as(self, it, n, **kw):
        iid = f"ccdvf2612-og-2.1-{n:03d}"
        (self.path.parent / f"{iid}.json").write_text(json.dumps(dict(it, id=iid, **kw)), encoding="utf-8")

    def test_repository_plan_has_no_errors(self):
        r, summary = self.run_check()
        self.assertEqual(r.errors, [])
        self.assertIn("材料: ", summary)

    def test_setting_must_be_in_targets(self):
        self.edit(setting="hospital")
        self.assertTrue(any("setting 'hospital'" in e for e in self.run_check()[0].errors))

    def test_material_is_required(self):
        it = json.loads(self.path.read_text(encoding="utf-8"))
        del it["material"]
        self.path.write_text(json.dumps(it), encoding="utf-8")
        self.assertTrue(any("material None" in e for e in self.run_check()[0].errors))

    def test_id_prefix(self):
        self.edit(id="ccarf-og-2.1-001")
        self.assertTrue(any("ccdvf2612-og-<TS>" in e for e in self.run_check()[0].errors))

    def test_same_setting_three_times_in_a_skill_warns(self):
        it = self.edit()
        self.copy_as(it, 901)
        self.copy_as(it, 902)
        r = self.run_check()[0]
        self.assertTrue(any(f"現場 {it['setting']} を 3 問" in w for w in r.warnings), r.warnings)

    def test_invented_name_warns(self):
        it = json.loads(self.path.read_text(encoding="utf-8"))
        it["wrong"][0]["trap"] = "nonexistent-feature"
        self.path.write_text(json.dumps(it), encoding="utf-8")
        self.assertTrue(any("nonexistent-feature" in w for w in self.run_check()[0].warnings))

    def test_question_must_not_have_scenario(self):
        q = json.loads(FIXTURE.read_text(encoding="utf-8"))
        q.update(id=self.PID, domain="d2", scenario="s1")
        (self.qroot / "ccdv-f-2612" / "d2").mkdir(parents=True)
        (self.qroot / "ccdv-f-2612" / "d2" / f"{self.PID}.json").write_text(json.dumps(q), encoding="utf-8")
        self.assertTrue(any("scenario を書きません" in e for e in self.run_check()[0].errors))

    def test_samples_of_guide_v1_1(self):
        text = ("7. Sample Questions\nIntro.\n\nSample 1 · Domain 2 — Applications\n\nA developer integrates a stream.\n"
                "\nSample 2 · Domain 5 — Models\n\nA document-review service sends requests.\n"
                "\nAnswer key and rationale\n\nSample 1: B. Because.\n")
        path = self.tmp / "guide.txt"
        path.write_text(text, encoding="utf-8")
        samples = check_ccar_f.load_samples(path)
        self.assertEqual(sorted(samples), ["Q1", "Q2"])
        self.assertIn(("a", "document", "review", "service", "sends", "requests"), samples["Q2"])


class Main(unittest.TestCase):
    def test_missing_questions_folder_stops(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SystemExit) as cm:
                check_ccar_f.main(["--exam", "ccar-f", "--questions", str(Path(d) / "nowhere")])
            self.assertIn("問題フォルダがありません", str(cm.exception.code))


class Ccarp2612(unittest.TestCase):
    """--exam ccar-p-2612：現場と材料があり、1つ選ぶ問題とドロップダウンの問題。問い方と誤りの手口が増え、語数の目安が違う。"""

    PID = "ccarp2612-og-3.8-001"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for rel in ("docs/ccar-p-2612/exam.json", "docs/ccar-p-2612/sources.md", "docs/ccar-p-2612/plan", "data/exams/ccar-p-2612.json"):
            src, dst = ROOT / rel, self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if src.is_dir() else shutil.copy)(src, dst)
        self.qroot = self.tmp / "questions"
        self.qroot.mkdir()
        self.path = self.tmp / "docs/ccar-p-2612/plan/d3" / f"{self.PID}.json"

    def run_check(self):
        return check_ccar_f.run(self.tmp, self.qroot, None, exam="ccar-p-2612")

    def edit(self, **kw):
        it = json.loads(self.path.read_text(encoding="utf-8"))
        it.update(kw)
        self.path.write_text(json.dumps(it), encoding="utf-8")
        return it

    def test_repository_plan_has_no_errors(self):
        r, _ = self.run_check()
        self.assertEqual(r.errors, [])

    def test_no_multi(self):
        self.edit(type="multi", select=2, ask="select-n")
        self.assertTrue(any("type は single か dropdown" in e for e in self.run_check()[0].errors))

    def test_extra_ask_and_trap_are_accepted(self):
        it = self.edit(ask="binding-constraint")
        it["wrong"][0]["trap"] = "control-for-other-property"
        self.path.write_text(json.dumps(it), encoding="utf-8")
        self.assertEqual(self.run_check()[0].errors, [])

    def test_asks_are_per_exam(self):
        load = lambda name: exam_config.load_exam(ROOT, name)  # noqa: E731
        self.assertNotIn("binding-constraint", load("ccdv-f-2612").asks)
        self.assertIn("binding-constraint", load("ccar-p-2612").asks)
        self.assertEqual(load("ccar-p-2612").stem_words, (50, 110))


class Ccarp2612Dropdown(unittest.TestCase):
    """--exam ccar-p-2612 のドロップダウンの問題（作問ガイドの「4-6」）。計画と問題は、サンプル問題（tests/fixtures）から作る。"""

    DID = "ccarp2612-og-3.8-004"
    FIXTURE = ROOT / "tests/fixtures/questions/ccar-p-2612/d3/ccarp2612-og-3.8-900.json"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for rel in ("docs/ccar-p-2612/exam.json", "docs/ccar-p-2612/sources.md", "docs/ccar-p-2612/plan", "data/exams/ccar-p-2612.json"):
            src, dst = ROOT / rel, self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if src.is_dir() else shutil.copy)(src, dst)
        # 実際の計画に左右されないように、スキル 3.8 の計画と YES/NO のドロップダウンの計画は外してから、このテストの計画を置く
        for path in (self.tmp / "docs/ccar-p-2612/plan").glob("d*/ccarp2612-og-*.json"):
            p = json.loads(path.read_text(encoding="utf-8"))
            if p.get("ts") == "3.8" or (p.get("type") == "dropdown" and str(p.get("ask", "")).startswith("yes-no")):
                path.unlink()
        self.qroot = self.tmp / "questions"
        self.q = json.loads(self.FIXTURE.read_text(encoding="utf-8"))
        self.q["id"] = self.DID
        self.q["ja"] = {"status": "todo"}
        self.plan = {
            "id": self.DID, "setting": "retail", "material": "trace", "verified": "2026-12-14",
            "domain": "d3", "ts": "3.8", "type": "dropdown", "select": 5, "difficulty": 2,
            "pattern": "tradeoff", "ask": "yes-no-effective",
            "situation": "A carrier tool creates a label per call; the wrapper makes a new key per attempt.",
            "tests": "One idempotency key per action, reused on retries; read-only calls need no guard.",
            "choices": [{"id": "yes", "text": "Yes"}, {"id": "no", "text": "No"}],
            "rows": [
                {"point": o["text"], "answer": self.q["answer"][o["id"]], "why": o["note"], "kind": "judgment", "basis": ["S01", "S47"]}
                for o in self.q["en"]["options"]
            ],
            "references": self.q["references"],
        }
        self.plan["rows"][1]["trap"] = "rarer-not-removed"
        self.save_plan()

    def save_plan(self):
        path = self.tmp / "docs/ccar-p-2612/plan/d3" / f"{self.DID}.json"
        path.write_text(json.dumps(self.plan), encoding="utf-8")

    def save_question(self):
        path = self.qroot / "ccar-p-2612/d3" / f"{self.DID}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.q, ensure_ascii=False), encoding="utf-8")

    def run_check(self):
        return check_ccar_f.run(self.tmp, self.qroot, None, exam="ccar-p-2612")

    def assertError(self, fragment):
        errs = self.run_check()[0].errors
        self.assertTrue(any(fragment in e for e in errs), f"'{fragment}' を含むエラーがありません: {errs}")

    def test_plan_has_no_errors(self):
        r, summary = self.run_check()
        self.assertEqual(r.errors, [])
        self.assertRegex(summary, r"ドロップダウン: [0-9]+/13（yes-no 1/7")

    def test_rows_required(self):
        del self.plan["rows"]; self.save_plan()
        self.assertError("rows がありません")

    def test_correct_not_allowed(self):
        self.plan["correct"] = [{"point": "x", "basis": ["S01"]}]; self.save_plan()
        self.assertError("correct は dropdown の問題には書きません")

    def test_ask_must_be_dropdown_ask(self):
        self.plan["ask"] = "most-effective"; self.save_plan()
        self.assertError("ドロップダウンの問題の ask は")

    def test_select_is_row_count(self):
        self.plan["select"] = 1; self.save_plan()
        self.assertError("select を行の数（5）にしてください")

    def test_row_count(self):
        self.plan["rows"] = self.plan["rows"][:3]; self.plan["select"] = 3; self.save_plan()
        self.assertError("行は4〜6個にしてください")

    def test_not_all_yes(self):
        for x in self.plan["rows"]:
            x["answer"] = "yes"
        self.save_plan()
        self.assertError("すべて Yes・すべて No にしない")

    def test_every_row_needs_basis(self):
        self.plan["rows"][2]["basis"] = []; self.save_plan()
        self.assertError("basis が空です")

    def test_selection_needs_three_or_four_choices(self):
        self.plan["ask"] = "phase"; self.save_plan()
        self.assertError("yes・no 以外")  # 段階の問題に Yes/No の一覧は使えない
        self.plan["choices"] = [{"id": "intake", "text": "Intake"}, {"id": "model", "text": "Model call"}]
        for x in self.plan["rows"]:
            x["answer"] = "intake"
        self.plan["rows"][0]["answer"] = "model"
        self.save_plan()
        self.assertError("選択の形の choices は3〜4個にしてください")

    def test_selection_answer_concentration_warns(self):
        self.plan["ask"] = "actor"
        self.plan["choices"] = [{"id": "agent", "text": "Agent"}, {"id": "tool", "text": "Tool"}, {"id": "person", "text": "Person"}]
        for x, a in zip(self.plan["rows"], ["agent", "agent", "agent", "agent", "tool"]):
            x["answer"] = a
        self.save_plan()
        r, _ = self.run_check()
        self.assertEqual(r.errors, [])
        self.assertTrue(any("答え agent に 4 行が集まっています" in w for w in r.warnings))

    def test_six_rows_over_limit(self):
        targets_path = self.tmp / "docs/ccar-p-2612/plan/targets.json"
        t = json.loads(targets_path.read_text(encoding="utf-8")); t["dropdown"]["six_rows_max"] = 0
        targets_path.write_text(json.dumps(t), encoding="utf-8")
        self.plan["rows"].append(dict(self.plan["rows"][0])); self.plan["select"] = 6; self.save_plan()
        self.assertError("6行のドロップダウンの問題は 0 問までです")

    def test_question_matches_plan(self):
        self.save_question()
        r, _ = self.run_check()
        self.assertEqual(r.errors, [])

    def test_question_answer_must_follow_rows(self):
        self.q["answer"]["a"] = "no"; self.save_question()
        self.assertError("answer は計画の rows の順に")

    def test_question_choices_must_match_plan(self):
        self.q["en"]["choices"][0]["text"] = "YES"; self.save_question()
        self.assertError("en.choices は計画の choices をそのまま写してください")

    def test_question_needs_instruction(self):
        self.q["en"]["question"] = self.q["en"]["question"].replace("select Yes", "choose Yes"); self.save_question()
        r, _ = self.run_check()
        self.assertTrue(any("select Yes if" in w for w in r.warnings))

    def test_condition_in_instruction_warns(self):
        q = self.q["en"]["question"]
        self.q["en"]["question"] = q.replace("if it is effective for this problem", "if it would stop duplicates without losing recovery")
        self.assertNotEqual(self.q["en"]["question"], q)
        self.save_question()
        r, _ = self.run_check()
        self.assertTrue(any("最後の指示の文に条件（'without'）" in w for w in r.warnings), r.warnings)

    def test_new_fixture_has_no_length_warnings(self):
        self.save_question()
        r, _ = self.run_check()
        self.assertEqual([w for w in r.warnings if self.DID in w], [])

    def test_blind_and_grade(self):
        self.save_question()
        out = self.tmp / "blind"
        check_ccar_f.blind(self.tmp, self.qroot, out, None, "t", "ccar-p-2612")
        sheet = (out / "sheet.md").read_text(encoding="utf-8")
        only = (out / "options-only.md").read_text(encoding="utf-8")
        key = json.loads((out / "key.json").read_text(encoding="utf-8"))["Q1"]
        self.assertEqual(key["type"], "dropdown")
        self.assertIn("Answers: Yes / No", sheet)
        self.assertNotIn(self.q["en"]["question"], only)
        text = {o["id"]: o for o in self.q["en"]["options"]}
        for n, oid in key["rows"].items():
            self.assertIn(f"{n}. {text[oid]['text']}", sheet)
            self.assertNotIn(text[oid]["note"], sheet)
            self.assertEqual(key["answer"][n], "Yes" if self.q["answer"][oid] == "yes" else "No")
        flipped = dict(key["answer"]); flipped["1"] = "No" if flipped["1"] == "Yes" else "Yes"
        (out / "answers.json").write_text(json.dumps({
            "full": {"Q1": {"choice": key["answer"], "confidence": 4}},
            "options_only": {"Q1": {"choice": flipped, "confidence": 2}},
        }), encoding="utf-8")
        row = check_ccar_f.grade(out)[1]
        self.assertIn("○ 5/5行", row)
        self.assertIn("4/5行（2）", row)

    def test_realism_sheet_and_record(self):
        self.save_question()
        out = self.tmp / "realism"
        check_ccar_f.realism(self.tmp, self.qroot, out, None, "t", "ccar-p-2612")
        sheet = (out / "realism.md").read_text(encoding="utf-8")
        key = json.loads((out / "key.json").read_text(encoding="utf-8"))["Q1"]
        self.assertEqual(key["id"], self.DID)
        self.assertEqual(key["sha256"], check_ccar_f.review_sha256(self.q))
        self.assertIn(self.q["en"]["question"], sheet)
        self.assertIn("— intended: ", sheet)  # 確認役には意図した答えを見せる
        self.assertNotIn(self.q["en"]["options"][0]["note"], sheet)
        record = self.tmp / "docs/ccar-p-2612/review/realism.json"
        flagged = {"Q1": {"walkthrough": "w", "cause": {"ok": False, "note": "n"}, "obvious_check": {"ok": True},
                          "better_fix": {"ok": False, "note": "m"}, "wording": {"ok": True}, "most_serious": "s"}}
        (out / "realism-answers.json").write_text(json.dumps(flagged), encoding="utf-8")
        check_ccar_f.record_realism(out, record, "2026-12-18")
        e = json.loads(record.read_text(encoding="utf-8"))[self.DID]
        self.assertEqual((e["flags"], e["confirmed"], e["triage"], e["runs"]), (["cause", "better_fix"], ["cause", "better_fix"], "pending", 1))
        # 2回目：同じ sha256 で cause だけが出たら、2回とも出た cause だけが confirmed に残る
        flagged["Q1"]["better_fix"] = {"ok": True}
        (out / "realism-answers.json").write_text(json.dumps(flagged), encoding="utf-8")
        check_ccar_f.record_realism(out, record, "2026-12-18")
        e = json.loads(record.read_text(encoding="utf-8"))[self.DID]
        self.assertEqual((e["confirmed"], e["runs"]), (["cause"], 2))
        # 2回目で何も出なければ、仕分けは要らない
        flagged["Q1"]["cause"] = {"ok": True}
        (out / "realism-answers.json").write_text(json.dumps(flagged), encoding="utf-8")
        check_ccar_f.record_realism(out, record, "2026-12-18")
        self.assertEqual(json.loads(record.read_text(encoding="utf-8"))[self.DID]["triage"], "ok")

    def test_user_check_html(self):
        self.save_question()
        review = self.tmp / "docs/ccar-p-2612/review"
        review.mkdir(parents=True, exist_ok=True)
        (review / "verdicts.json").write_text(json.dumps({self.DID: {"verdict": "pass", "round": 1, "sha256": "x",
                                                                     "batch": "b99", "user": "pending"}}), encoding="utf-8")
        (review / "b99.md").write_text(f"## {self.DID}\n\n- 判定：合格\n", encoding="utf-8")
        ja = self.tmp / "ja.json"
        ja.write_text(json.dumps({self.DID: {"question": "和訳の問題文"}}, ensure_ascii=False), encoding="utf-8")
        out = self.tmp / "check.html"
        n = check_ccar_f.user_check_html(self.tmp, self.qroot, "ccar-p-2612", ja, out, None)
        page = out.read_text(encoding="utf-8")
        self.assertEqual(n, 1)
        self.assertIn("<title>CCAR-P 2612 作風の確認（1問）</title>", page)
        self.assertIn("和訳の問題文", page)
        self.assertIn("判定：合格", page)
        self.assertNotIn("{{", page)


if __name__ == "__main__":
    unittest.main()
