"""./dev のうち、試験を決めるところのテスト。docker と codex は、受け取った引数を記録するだけの偽物に替える。

    python3 -m unittest discover -s tests
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from author_fixture import EXAM, IDS, Repo, dump, load, translate  # noqa: E402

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

    def test_codex_prompt_of_past_exams_is_unchanged(self):
        prompt = ("AGENTS.md と docs/ccar-f/batches.md の「3. Codex の手順」に従って、指示書 docs/tasks/codex-011-ccar-f-b01.md を実行してください。"
                  "指示書・手順書・計画は app/ccar-f-batches ブランチにあり、取り込む前は git show app/ccar-f-batches:docs/ccar-f/batches.md や "
                  "git show app/ccar-f-batches:docs/tasks/codex-011-ccar-f-b01.md で読めます。まず指示書の「前提」を確かめ、満たしていなければ何も変えずに"
                  "止めてください。ただし、この指示書の前回の実行が残した変更（作業メモに再開位置として書いたもの）は前提を満たさない理由にせず、"
                  "その再開位置から続けてください。ユーザーは見ていないので、質問せずに最後まで進め、判断に迷う点は作業メモに書いてください。")
        calls = self.dev("codex", "docs/tasks/codex-011-ccar-f-b01.md")[1]
        self.assertTrue(calls.startswith(f"codex exec -C {self.tmp / 'wt'} -o .cache/ccar-f/codex/codex-011-ccar-f-b01-"), calls)
        self.assertTrue(calls.endswith(f".last.md {prompt}\n"), calls)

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


# 用紙の番号ごとに、選択肢だけの役の返事を書く。渡された引数と標準入力、作業フォルダの中身を記録する
CODEX_SHEET = '''#!/bin/bash
args="$*"; while [[ $# -gt 0 ]]; do case "$1" in -o) out="$2"; shift ;; -C) dir="$2"; shift ;; esac; shift; done
text="$(cat)"
{ echo "codex $args"; echo "files:$(ls -A "$dir" | wc -l)"; echo "$text"; } >>"$CALLS"
echo '{"Q1": {"choice": ["A"], "confidence": 1, "why": "guess"}, "Q2": {"choice": ["A"], "confidence": 1, "why": "guess"}}' >"$out"
exit "${CODEX_EXIT:-0}"
'''


class NewFlow(unittest.TestCase):
    """plan_format 2 の試験での起動と、和訳の受け渡し。リポジトリは仮のもの。"""

    def setUp(self):
        self.repo = Repo(self)
        self.root = self.repo.root
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.bin, self.calls, self.temp = self.tmp / "bin", self.tmp / "calls", self.tmp / "temp"
        self.bin.mkdir()
        self.temp.mkdir()
        shutil.copy(ROOT / "dev", self.root)
        shutil.copytree(ROOT / "tools", self.root / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        (self.root / ".gitignore").write_text(".cache/\n__pycache__/\n", encoding="utf-8")
        self.program("docker", DOCKER)
        self.program("codex", CODEX_SHEET)

    def program(self, name, text):
        (self.bin / name).write_text(text, encoding="utf-8")
        (self.bin / name).chmod(0o755)

    def dev(self, *args, **env):
        self.calls.write_text("", encoding="utf-8")
        p = subprocess.run(["bash", str(self.root / "dev"), *args], capture_output=True, text=True, stdin=subprocess.DEVNULL,
                           env={"PATH": f"{self.bin}:{os.environ['PATH']}", "HOME": str(self.tmp), "CALLS": str(self.calls),
                                "TMPDIR": str(self.temp), "CODEX_WORKTREE": str(self.tmp / "wt"), **env})
        return p, self.calls.read_text(encoding="utf-8")

    def sheet(self, extra=""):
        path = self.root / f".cache/{EXAM}/review/b01/r1/options-only.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# Options\n\n### Q1\n\nA. x\n\n### Q2\n\nA. y\n{extra}", encoding="utf-8")
        return path

    def test_codex_sheet(self):
        path = self.sheet()
        p, calls = self.dev("codex-sheet", str(path))  # フルパスでもよい
        self.assertEqual(p.returncode, 0, p.stderr)
        line = next(x for x in calls.splitlines() if x.startswith("codex "))
        for want in ("--skip-git-repo-check", "--ignore-rules", "-s read-only", "--disable shell_tool", f"-C {self.temp}/sheet."):
            self.assertIn(want, line)
        self.assertIn("files:0", calls)     # 作業フォルダは空
        self.assertIn("### Q1", calls)      # 用紙の中身は標準入力から渡る
        self.assertEqual(list(self.temp.iterdir()), [])  # 使ったフォルダは消える
        self.assertEqual(load(path.with_name("options-only-answers.json"))["Q2"]["why"], "guess")
        p, calls = self.dev("codex-sheet", str(path))
        self.assertEqual((p.returncode, calls), (2, ""))
        self.assertIn("もう返事があります", p.stderr)

    def test_codex_sheet_must_not_name_questions(self):
        p, calls = self.dev("codex-sheet", str(self.sheet(f"See {IDS[0]}.\n")))
        self.assertEqual((p.returncode, calls), (2, ""))
        self.assertIn("問題ID かリポジトリのパス", p.stderr)

        for path in ("docs/authoring/plan.md", f"docs/{EXAM}/exam.md", ".cache/x"):
            self.assertEqual(self.dev("codex-sheet", str(self.sheet(f"See {path}.\n")))[0].returncode, 2, path)

    def test_codex_sheet_may_show_ordinary_paths(self):
        """問題文に出てくる docs/incidents/ などは、このリポジトリのパスではない。"""
        p, _ = self.dev("codex-sheet", str(self.sheet("The team keeps runbooks in `docs/incidents/` and `docs/upgrades.md`.\n")))
        self.assertEqual(p.returncode, 0, p.stderr)

    def test_codex_sheet_failure_is_reported(self):
        path = self.sheet()
        p, _ = self.dev("codex-sheet", str(path), CODEX_EXIT="3")
        self.assertEqual(p.returncode, 1)
        self.assertFalse(path.with_name("options-only-answers.json").exists())

    def test_codex_read(self):
        path = self.root / f".cache/{EXAM}/review/b01/r1/crosscheck-{EXAM}-b01.md"
        path.parent.mkdir(parents=True)
        path.write_text("- 対象：\n  - `Q1`\n  - `Q2`\n", encoding="utf-8")
        p, calls = self.dev("codex-read", str(path))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn(f"codex exec --ignore-rules -s read-only -C {self.root}", calls)
        self.assertIn(f"スキル $author-crosscheck を使って、依頼 .cache/{EXAM}/review/b01/r1/crosscheck-{EXAM}-b01.md", calls)
        self.assertTrue(path.with_name("crosscheck-answers.json").is_file())

    def test_review_save_finds_subagent_record(self):
        sheet = self.root / f".cache/{EXAM}/review/b01/r1/realism/realism.md"
        sheet.parent.mkdir(parents=True)
        sheet.write_text("### Q1\n", encoding="utf-8")
        reply = json.dumps({"Q1": {c: {"ok": True, "note": ""} for c in ("cause", "obvious_check", "better_fix", "wording")}})
        dump(self.tmp / ".claude/projects/p/s/subagents/agent-abc1.jsonl", {})
        (self.tmp / ".claude/projects/p/s/subagents/agent-abc1.jsonl").write_text(
            json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": reply}]}}) + "\n", encoding="utf-8")
        p, _ = self.dev("review", "save", str(sheet), "abc1")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(load(sheet.with_name("realism-answers.json")), json.loads(reply))
        self.assertIn("サブエージェントの記録もありません", self.dev("review", "save", str(sheet), "zzz")[0].stderr)


@unittest.skipUnless(shutil.which("git"), "git がない（開発用コンテナが古いときは ./dev image で作り直す）")
class NewFlowWithGit(NewFlow):
    """git を本当に使うところ。NewFlow のテストも、git のあるリポジトリでもう一度動く。"""

    def setUp(self):
        super().setUp()
        self.program("codex", CODEX)
        self.git("init", "-q", "-b", f"app/{EXAM}-batches")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "test")
        (self.root / "docs/glossary.md").write_text("| a | b |\n", encoding="utf-8")
        self.commit("start")
        self.task = self.repo.task(IDS[:2], commit=self.git("rev-parse", "HEAD"))
        self.commit("task")
        if self._testMethodName in vars(NewFlow):
            self.program("codex", CODEX_SHEET)

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True, text=True).stdout.strip()

    def commit(self, msg):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", msg)

    def translate_on_branch(self, **extra):
        """Codex の代わりに、content/* で訳してコミットし、app/* に戻る。"""
        self.git("switch", "-q", "-c", f"content/{EXAM}-translate")
        for iid in IDS[:2]:
            dump(self.repo.question(iid), {**translate(load(self.repo.question(iid))), **extra})
        path = self.root / self.task
        path.write_text(path.read_text(encoding="utf-8").replace("状態：未着手", "状態：完了"), encoding="utf-8")
        with open(self.root / "docs/glossary.md", "a", encoding="utf-8") as f:
            f.write("| c | d |\n")
        self.commit("ja")
        self.git("switch", "-q", f"app/{EXAM}-batches")

    def test_codex_names_the_skill(self):
        (self.tmp / "wt").mkdir()
        p, calls = self.dev("codex", self.task)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn(f"スキル $author-translate を使って、指示書 {self.task} を実行してください", calls)
        self.assertIn(f"git show app/{EXAM}-batches:docs/authoring/skills/author-translate/SKILL.md", calls)
        self.assertNotIn(f"docs/{EXAM}/batches.md", calls)

    def test_codex_needs_committed_task(self):
        (self.tmp / "wt").mkdir()
        with open(self.root / self.task, "a", encoding="utf-8") as f:
            f.write("足した行\n")
        p, calls = self.dev("codex", self.task)
        self.assertEqual(p.returncode, 2)
        self.assertIn("コミットされていません", p.stderr)
        self.assertNotIn("codex exec", calls)

    def test_verify(self):
        self.translate_on_branch()
        self.repo.edit(self.repo.question(IDS[2]), difficulty=3)  # 渡していない問題は、自分の側で直してよい
        self.commit("other work")
        p, _ = self.dev("translate", "verify", self.task)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("決めた所だけが変わっています", p.stdout)
        self.assertIn("渡したファイルは変わっていません", p.stdout)
        before = self.git("rev-parse", "HEAD")
        self.git("merge", "-q", "--no-edit", f"content/{EXAM}-translate")
        self.assertIn("まだ取り込んでいない変更がありません", self.dev("translate", "verify", self.task)[0].stdout)
        out = self.dev("translate", "diff", before, "HEAD", self.task)[0].stdout
        self.assertIn("変わったのは 2 件です", out)
        self.assertIn("- 今の訳：手順あを行う", out)

    def test_verify_finds_changed_english_and_own_changes(self):
        self.translate_on_branch(tags=["x"])
        self.repo.edit(self.repo.question(IDS[0]), tags=["y"])
        self.commit("own")
        self.repo.edit(self.repo.question(IDS[1]), tags=["z"])
        p, _ = self.dev("translate", "verify", self.task)
        self.assertEqual(p.returncode, 1)
        self.assertIn(f"{IDS[0]}: ja のほかが変わっています（tags）", p.stdout)
        self.assertIn("渡したあとで 1 件変わっています", p.stdout)
        self.assertIn("コミットしていない変更があります", p.stdout)

    def test_sheets_need_committed_questions(self):
        self.repo.edit(self.repo.question(IDS[2]), tags=["y"])
        p, _ = self.dev("review", "sheets", EXAM, "b01", "1", "--ids", "1.1-003")
        self.assertEqual(p.returncode, 2)
        self.assertIn("コミットしていない変更があります", p.stderr)
        p, _ = self.dev("review", "sheets", EXAM, "b01", "1", "--ids", "1.1-001")  # ほかの問題の変更は止める理由にしない
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue((self.root / f".cache/{EXAM}/review/b01/r1/realism/design.md").is_file())


if __name__ == "__main__":
    unittest.main()
