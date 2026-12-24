"""作成コマンド（tools/new_exam.py）と、作った直後の検証のテスト。ひな形はテスト用のものを使う。
試験IDの zz-new は、本物の試験とぶつからない名前にしてある。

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
import build  # noqa: E402
import new_exam  # noqa: E402
import validate  # noqa: E402

FILES = {
    "exam/README-full.md": "# <試験名>（`<試験ID>`）【全更新】\n\n- `docs/<試験ID>/`、`review/<バッチ>.md`<br>\n",
    "exam/README-partial.md": "# <試験名>（`<試験ID>`）【部分更新】\n",
    "exam/exam.md": "# `<試験ID>`\n",
    "exam/exam.json": '{"exam": "<試験ID>", "asks": ["<問い方>"]}\n',
    "exam/plan/targets.json": '{"total": "<数>"}\n',
    "exam/notes/00-exam.md": "まとめ\n",
    "exam/notes/ts/_skill.md": "<スキル>\n",
    "exam/triage.md": "# 仕分け\n",
    "data-exam.json": '{"schema": 1, "id": "<試験ID>", "id_prefix": "<略号>", "exam": {"questions": "<問題数>"}}\n',
}


class NewExam(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for rel, text in FILES.items():
            path = self.tmp / new_exam.TEMPLATES / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        shutil.copytree(ROOT / "data" / "exams", self.tmp / "data" / "exams")
        shutil.copy(ROOT / "data" / "editions.json", self.tmp / "data")

    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            new_exam.main(list(argv), root=self.tmp)
        return out.getvalue()

    def tree(self):
        return {p.relative_to(self.tmp).as_posix(): p.read_bytes() for p in self.tmp.rglob("*") if p.is_file()}

    def created(self, flow):
        before = self.tree()
        self.run_main("zz-new", "--flow", flow)
        after = self.tree()
        self.assertEqual({k: after[k] for k in before}, before)  # 前からあるファイルは変えない
        return sorted(after.keys() - before.keys())

    def assertRefused(self, fragment, *argv):
        before = self.tree()
        with self.assertRaises(SystemExit) as cm:
            self.run_main(*argv)
        self.assertIn(fragment, str(cm.exception))
        self.assertEqual(self.tree(), before)

    def test_full(self):
        self.assertEqual(self.created("full"), [
            "data/exams/zz-new.json", "docs/zz-new/README.md", "docs/zz-new/exam.json", "docs/zz-new/exam.md",
            "docs/zz-new/notes/00-exam.md", "docs/zz-new/plan/targets.json"])
        readme = (self.tmp / "docs/zz-new/README.md").read_text(encoding="utf-8")
        self.assertIn("# <試験名>（`zz-new`）【全更新】", readme)  # <試験ID> だけを置き換える

    def test_partial(self):
        files = self.created("partial")
        self.assertIn("docs/zz-new/triage.md", files)
        self.assertIn("【部分更新】", (self.tmp / "docs/zz-new/README.md").read_text(encoding="utf-8"))
        self.assertFalse(any("README-" in f for f in files))

    def test_report_lists_blanks(self):
        out = self.run_main("zz-new", "--flow", "full")
        self.assertIn("docs/zz-new/README.md:1  <試験名>", out)
        self.assertIn("docs/zz-new/README.md:3  <バッチ>\n", out)  # <br> は数えない
        self.assertIn("data/exams/zz-new.json:1  <略号> <問題数>", out)

    def test_existing_folder_or_file_changes_nothing(self):
        (self.tmp / "docs/zz-new").mkdir()
        self.assertRefused("もうあります: docs/zz-new", "zz-new", "--flow", "full")
        (self.tmp / "docs/zz-new").rmdir()
        (self.tmp / "data/exams/zz-new.json").write_text("{}", encoding="utf-8")
        self.assertRefused("もうあります: data/exams/zz-new.json", "zz-new", "--flow", "full")

    def test_bad_arguments(self):
        self.assertRefused("試験IDは", "ZZ NEW", "--flow", "full")
        self.assertRefused("試験IDは", "../x", "--flow", "full")
        self.assertRefused("2", "zz-new")  # --flow は必須（argparse の終了コード 2）
        self.assertRefused("2", "zz-new", "--flow", "both")

    def test_broken_templates(self):
        (self.tmp / new_exam.TEMPLATES / "exam/exam.json").write_text('{"n": <数>}', encoding="utf-8")
        self.assertRefused("JSON として読めません", "zz-new", "--flow", "full")
        (self.tmp / new_exam.TEMPLATES / "data-exam.json").unlink()
        self.assertRefused("ひな形がありません", "zz-new", "--flow", "full")

    def test_check_says_unfinished_until_filled(self):
        """作った直後は、書きかけだと分かるエラー1件になり、ビルドも止まる。"""
        self.run_main("zz-new", "--flow", "full")
        qdir = ROOT / "tests" / "fixtures" / "questions"
        errors = validate.validate(self.tmp / "data", qdir)[0].errors
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("書きかけの試験です。まだ <…> が 2 か所残っています（id_prefix: <略号>、exam.questions: <問題数>）", errors[0])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(build.build(self.tmp / "data", qdir, self.tmp / "out"), 1)
        self.assertFalse((self.tmp / "out").exists())

    def test_repository_templates_can_be_rendered(self):
        """リポジトリのひな形がそろったら、どちらの流れでも作れること（書いている途中は飛ばす）。"""
        if not (ROOT / new_exam.TEMPLATES / "data-exam.json").is_file():
            self.skipTest("docs/authoring/templates/data-exam.json がまだない")
        for flow in new_exam.FLOWS:
            files = new_exam.plan_files(ROOT, "zz-test", flow)
            self.assertIn(Path("docs/zz-test/README.md"), files)


class Unfilled(unittest.TestCase):
    def test_only_blanks_are_found(self):
        self.assertEqual(validate.unfilled({"a": ["<数>", "x <なし／ID> y"], "b": {"c": "<N>"}}),
                         ["a[0]: <数>", "a[1]: <なし／ID>", "b.c: <N>"])
        self.assertEqual(validate.unfilled({"a": "Wrap it in <example> tags.", "b": 1, "c": "1 < 2 > 0"}), [])


if __name__ == "__main__":
    unittest.main()
