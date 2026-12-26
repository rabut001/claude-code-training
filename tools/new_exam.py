#!/usr/bin/env python3
"""新しい試験のフォルダを、ひな形から作る（docs/authoring/setup.md）。

使い方（開発用コンテナ経由）:
    ./dev new-exam <試験ID> --flow full       # 全更新
    ./dev new-exam <試験ID> --flow partial    # 部分更新

すること:
- docs/authoring/templates/exam/ を docs/<試験ID>/ に写す
  - README-full.md・README-partial.md は、選んだ流れのほうだけを README.md にする
  - 名前が _ で始まるファイルとフォルダは写さない（1つずつ写して使うひな形。notes/ts/_skill.md など）
  - triage.md は部分更新のときだけ写す
- docs/authoring/templates/data-exam.json を data/exams/<試験ID>.json に写す
- 中身の <試験ID> を置き換える。ほかの <…> は、書く人が埋めるので残す
- 作ったファイルと、まだ <…> が残っている所を表示する

同じ名前のファイルやフォルダがあれば、何も変えずにエラーにする。
作った直後の ./dev check は、わざとエラーになる：data/exams/<試験ID>.json に <…> が残っている間は、書きかけの試験として
検証とビルドを止める（tools/validate.py）。書きかけの試験がアプリに出るのを防ぐため。
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import EXAM_ID_RE, PLACEHOLDER_RE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = "docs/authoring/templates"
FLOWS = {"full": "全更新", "partial": "部分更新"}
PARTIAL_ONLY = {"triage.md"}
HTML_TAGS = {"br", "details", "summary", "sub", "sup", "kbd", "code", "b", "i"}


def plan_files(root: Path, exam: str, flow: str) -> dict[Path, str]:
    """作るファイル {リポジトリからのパス: 中身}。ここでは何も書かない。"""
    src = root / TEMPLATES / "exam"
    data_exam = root / TEMPLATES / "data-exam.json"
    chosen = src / f"README-{flow}.md"
    for p in (chosen, data_exam):
        if not p.is_file():
            raise SystemExit(f"ひな形がありません: {p.relative_to(root)}")
    if (src / "README.md").exists():
        raise SystemExit(f"{TEMPLATES}/exam/README.md は置かないでください（流れのひな形から作る README.md とぶつかります）")
    pairs = [(data_exam, Path("data/exams") / f"{exam}.json")]
    for path in sorted(src.rglob("*")):
        rel = path.relative_to(src)
        if path.is_dir() or any(part.startswith("_") for part in rel.parts):
            continue
        if rel.as_posix() in {f"README-{f}.md" for f in FLOWS}:
            if path != chosen:
                continue
            rel = Path("README.md")
        if rel.as_posix() in PARTIAL_ONLY and flow != "partial":
            continue
        pairs.append((path, Path("docs") / exam / rel))
    out = {}
    for path, dst in pairs:
        text = path.read_text(encoding="utf-8").replace("<試験ID>", exam)
        if dst.suffix == ".json":
            try:
                json.loads(text)
            except ValueError as e:
                raise SystemExit(f"ひな形が JSON として読めません: {path.relative_to(root)}（{e}）") from None
        out[dst] = text
    return out


def create(root: Path, exam: str, flow: str) -> dict[Path, str]:
    """試験のフォルダを作り、作ったファイルを返す。先にすべて確かめ、途中で失敗したら作った分を消す。"""
    if not EXAM_ID_RE.match(exam):
        raise SystemExit(f"試験IDは、英小文字・数字をハイフンでつないだものにしてください: {exam!r}（例: ccdv-p、ccar-f-2705）")
    files = plan_files(root, exam, flow)
    folder, data_exam = root / "docs" / exam, root / "data" / "exams" / f"{exam}.json"
    for p in (folder, data_exam):
        if p.exists() or p.is_symlink():
            raise SystemExit(f"もうあります: {p.relative_to(root)}（何も変えていません）")
    try:
        for rel, text in files.items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    except BaseException:
        shutil.rmtree(folder, ignore_errors=True)  # どちらも、上でないことを確かめてから作ったもの
        data_exam.unlink(missing_ok=True)
        raise
    return files


def blanks(text: str) -> list[tuple[int, list[str]]]:
    """まだ <…> が残っている行（行番号, 印）。HTML のタグは数えない。"""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        found = [m for m in PLACEHOLDER_RE.findall(line) if m.strip("</>").split(" ")[0].lower() not in HTML_TAGS]
        if found:
            out.append((n, found))
    return out


def report(files: dict[Path, str], exam: str, flow: str) -> str:
    lines = [f"{exam} のフォルダを作りました（{FLOWS[flow]}）", "", "作ったファイル:"]
    lines += [f"  {rel}" for rel in files]
    lines += ["", "まだ <…> が残っている所（ファイルの名前の書き方を説明する <…> は、残してかまいません）:"]
    total = 0
    for rel, text in files.items():
        for n, found in blanks(text):
            total += len(found)
            lines.append(f"  {rel}:{n}  {' '.join(found)}")
    if not total:
        lines.append("  なし")
    data_exam = f"data/exams/{exam}.json"
    lines += ["", "次にすること:",
              f"  1. docs/{exam}/README.md を開いて、工程0から進める。先に試験ガイドを台帳に載せて取得し、読んでから、下の2つを埋める（docs/authoring/setup.md の「3」の4から）"]
    if blanks(files[Path(data_exam)]):
        lines.append(f"  2. {data_exam} の <…> をすべて埋める。それまで ./dev check は「書きかけの試験です」のエラーになります（わざとです）")
    else:
        lines.append(f"  2. {data_exam} の中身を確かめる")
    lines.append("  3. data/editions.json に、この試験の試験ガイドの URL を足す（足すまで ./dev check がエラーになります）")
    return "\n".join(lines)


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(prog="./dev new-exam", description="新しい試験のフォルダを、ひな形から作る")
    ap.add_argument("exam", metavar="試験ID", help="新しい試験の ID（例: ccdv-p）")
    ap.add_argument("--flow", required=True, choices=sorted(FLOWS), help="full: 全更新、partial: 部分更新")
    args = ap.parse_args(argv)
    files = create(root, args.exam, args.flow)
    print(report(files, args.exam, args.flow))
    return 0


if __name__ == "__main__":
    sys.exit(main())
