"""スキルの入口とリンク（tools/check_skills.py）のテスト。

    python3 -m unittest discover -s tests
"""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_skills  # noqa: E402


class Skills(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        self.path = self.root / "docs/authoring/skills/one/SKILL.md"
        self.path.parent.mkdir(parents=True)
        (self.root / "docs/a.md").write_text("## 1. x\n\n### 1-1. y\n", encoding="utf-8")
        self.write("`docs/a.md` の「1」「1-1」")
        (self.root / ".claude/skills").mkdir(parents=True)
        self.link = self.root / ".claude/skills/one"
        self.link.symlink_to("../../docs/authoring/skills/one")

    def write(self, body, name="one"):
        self.path.write_text(f"---\nname: {name}\ndescription: x\n---\n\n{body}\n", encoding="utf-8")

    def assertProblem(self, fragment):
        found = check_skills.problems(self.root)
        self.assertTrue(any(fragment in p for p in found), found)

    def test_repository(self):
        self.assertEqual(check_skills.problems(ROOT), [])

    def test_ok(self):
        self.assertEqual(check_skills.problems(self.root), [])

    def test_broken_or_missing_link(self):
        self.link.unlink()
        self.assertProblem("どちらからもリンクされていません")
        self.link.symlink_to("../../docs/authoring/skills/gone")
        self.assertProblem("リンクが切れています")

    def test_entry(self):
        for body, name, want in (("`docs/b.md`", "one", "docs/b.md がありません"), ("`docs/a.md` の「1」「9」", "one", "「9」の節がありません"),
                                 ("あ" * 700, "one", "バイトあります"), ("x", "two", "name がフォルダの名前"), ("スキル `gone`", "one", "スキル gone がありません")):
            self.write(body, name)
            self.assertProblem(want)


if __name__ == "__main__":
    unittest.main()
