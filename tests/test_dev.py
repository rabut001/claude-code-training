"""./dev のうち、試験を決めるところのテスト。docker と codex は、受け取った引数を記録するだけの偽物に替える。

    python3 -m unittest discover -s tests
"""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# docker compose run --rm -T dev <コマンド> の <コマンド> を、そのまま実行する
DOCKER = '#!/bin/bash\nwhile [[ "$1" != dev ]]; do shift; done; shift; echo "$*" >>"$CALLS"; exec "$@"\n'
CODEX = '#!/bin/bash\necho "codex $*" >>"$CALLS"\n'
GIT = '#!/bin/bash\necho "git $*" >>"$CALLS"; exit 1\n'


class Dev(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.repo, self.bin, self.calls = self.tmp / "repo", self.tmp / "bin", self.tmp / "calls"
        self.repo.mkdir()
        self.bin.mkdir()
        (self.tmp / "wt").mkdir()
        shutil.copy(ROOT / "dev", self.repo)
        shutil.copytree(ROOT / "tools", self.repo / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        for rel in ("docs/ccar-f/exam.json", "docs/ccar-f/sources.md", "docs/ccar-f/plan/targets.json", "data/exams/ccar-f.json",
                    "docs/ccar-p-2612/exam.json"):
            (self.repo / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / rel, self.repo / rel)
        for name, text in (("docker", DOCKER), ("codex", CODEX), ("git", GIT)):
            (self.bin / name).write_text(text, encoding="utf-8")
            (self.bin / name).chmod(0o755)

    def dev(self, *args, **env):
        self.calls.write_text("", encoding="utf-8")
        p = subprocess.run(["bash", str(self.repo / "dev"), *args], capture_output=True, text=True, stdin=subprocess.DEVNULL,
                           env={"PATH": f"{self.bin}:{os.environ['PATH']}", "HOME": str(self.tmp), "CALLS": str(self.calls),
                                "CODEX_WORKTREE": str(self.tmp / "wt"), **env})
        return p, self.calls.read_text(encoding="utf-8")

    def test_codex_exam_from_file_name(self):
        for task, exam in (("codex-011-ccar-f-b01.md", "ccar-f"), ("codex-009-fix-ccar-f-pilot2.md", "ccar-f"),
                           ("codex-260-translate-ccar-p-2612.md", "ccar-p-2612")):
            p, calls = self.dev("codex", f"docs/tasks/{task}")
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn(f"docs/{exam}/batches.md", calls)
            self.assertIn(f"app/{exam}-batches", calls)

    def test_codex_longest_id_wins(self):
        (self.repo / "docs/ccar-p").mkdir()
        shutil.copy(ROOT / "docs/ccar-p-2612/exam.json", self.repo / "docs/ccar-p")
        self.assertIn("docs/ccar-p-2612/", self.dev("codex", "docs/tasks/codex-1-ccar-p-2612-b01.md")[1])
        self.assertIn("docs/ccar-p/", self.dev("codex", "docs/tasks/codex-1-ccar-p-b01.md")[1])

    def test_codex_unknown_exam_is_error(self):
        # 試験IDがない、知らない試験、まだフォルダのない別の版、区切りの合わない名前
        for task in ("codex-001-import.md", "codex-300-zz-new-b01.md", "codex-300-ccar-f-2705-b01.md", "codex-300-ccar-fx-b01.md"):
            p, calls = self.dev("codex", f"docs/tasks/{task}")
            self.assertEqual(p.returncode, 2, task)
            self.assertIn("試験が決まりません", p.stderr)
            self.assertIn("ccar-p-2612", p.stderr)
            self.assertEqual(calls, "")

    def test_author_status_reads_questions_ref(self):
        p, calls = self.dev("author-status", "ccar-f")
        self.assertIn("git archive content/ccar-f-author data/questions/ccar-f", calls)
        self.assertIn("問題: content/ccar-f-author の", p.stdout)
        self.assertIn("計画が目標に足りない TS", p.stdout)
        path = self.repo / "docs/ccar-f/exam.json"
        path.write_text(path.read_text(encoding="utf-8").replace("content/ccar-f-author", "app/ccar-f-batches"), encoding="utf-8")
        self.assertIn("git archive app/ccar-f-batches ", self.dev("author-status", "ccar-f")[1])

    def test_author_ref_still_wins(self):
        self.assertIn("git archive my/branch ", self.dev("author-status", "ccar-f", AUTHOR_REF="my/branch")[1])
        self.assertIn("git archive my/branch ", self.dev("ccarf-status", CCARF_REF="my/branch")[1])

    def test_author_status_unknown_exam_is_error(self):
        p, calls = self.dev("author-status", "ccdv-x")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("試験 'ccdv-x' の設定", p.stderr)
        self.assertNotIn("git archive", calls)


if __name__ == "__main__":
    unittest.main()
