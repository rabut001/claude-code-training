"""和訳の指示書（docs/authoring/templates/codex/ の translate.md・translation-fix.md を埋めたもの）を読む。

author_translate.py（取り込む前の確認、中身の確認）、check_ccar_f.py（--status）、./dev codex が使う。
読むのは、先頭の「- 名前：`値`」の行と、「## 渡すファイル」の下の ```text の中（1行1パス）。
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

FIELDS = {"exam": "試験ID", "branch": "ブランチ", "app": "取り込むブランチ", "commit": "渡したときのコミット"}
REF_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]*$")
COMMIT_RE = re.compile(r"^[0-9a-f]{7,40}$")
STATUS_RE = re.compile(r"^- 状態：(.*)$", re.M)
FILES_RE = re.compile(r"^## 渡すファイル\s*$.*?^```text\s*$\n(.*?)^```\s*$", re.S | re.M)


@dataclass(frozen=True)
class Task:
    exam: str
    branch: str       # Codex のブランチ
    app: str          # 取り込むブランチ（Claude Code の側）
    commit: str       # 渡したときのコミット
    status: str       # 未着手・作業中・完了
    files: tuple[str, ...]

    @property
    def done(self) -> bool:
        return self.status.startswith("完了")


def listed_path_re(exam: str) -> re.Pattern:
    e = re.escape(exam)
    return re.compile(rf"^data/(?:questions/{e}/d[0-9]+/[a-z0-9][a-z0-9.-]*|doc-gaps/{e}/G-[0-9]+\.[0-9]+-[a-z])\.json$")


def parse_task(text: str) -> tuple[Task | None, list[str]]:
    """指示書の文を読む。(中身, 間違いの一覧) を返す。間違いがあれば中身は None。"""
    errs, got = [], {}
    for key, label in FIELDS.items():
        found = re.findall(rf"^- {label}：`([^`\n]*)`", text, re.M)
        if len(found) != 1:
            errs.append(f"「- {label}：`…`」の行を1つにしてください（いま {len(found)}）")
            continue
        got[key] = found[0].strip()
        if not (COMMIT_RE if key == "commit" else REF_RE).match(got[key]):
            errs.append(f"{label} の {found[0]!r} を、{'7〜40桁のコミット' if key == 'commit' else '実際の名前'}にしてください")
    status = STATUS_RE.search(text)
    if not status:
        errs.append("「- 状態：」の行がありません")
    m = FILES_RE.search(text)
    files = [x.strip() for x in m.group(1).splitlines() if x.strip()] if m else []
    if not files:
        errs.append("「## 渡すファイル」の下の ```text に、1行1つのパスがありません")
    if "exam" in got:
        path_re = listed_path_re(got["exam"])
        errs += [f"渡すファイルの {f!r} は、{got['exam']} の問題か「注意」のパスではありません" for f in files if not path_re.match(f)]
    errs += [f"渡すファイルの {f} が2回あります" for f in sorted({f for f in files if files.count(f) > 1})]
    if errs:
        return None, errs
    return Task(status=status.group(1).strip(), files=tuple(files), **got), []


def load_task(path: Path) -> Task:
    """指示書のファイルを読む。間違いがあれば、並べて終わる。"""
    if not path.is_file():
        raise SystemExit(f"指示書がありません: {path}")
    task, errs = parse_task(path.read_text(encoding="utf-8"))
    if task is None:
        raise SystemExit("\n".join([f"指示書 {path} に間違いがあります:"] + [f"- {e}" for e in errs]))
    return task


def open_tasks(root: Path, exam: str) -> list[tuple[Path, Task]]:
    """その試験の、まだ戻っていない（「状態」が完了でない）和訳の指示書。形の合わない指示書は数えない。"""
    out = []
    for path in sorted((root / "docs" / "tasks").glob(f"codex-*-{exam}-translate-*.md")):
        task, _ = parse_task(path.read_text(encoding="utf-8"))
        if task is not None and task.exam == exam and not task.done:
            out.append((path, task))
    return out


def without_codex_parts(text: str) -> str:
    """指示書から、Codex が書いてよい所（「状態」の行と「作業メモ」の節）を除いた文。"""
    text = STATUS_RE.sub("- 状態：", text, count=1)
    return re.sub(r"^## 作業メモ.*?(?=^## |\Z)", "", text, count=1, flags=re.S | re.M).rstrip()
