#!/usr/bin/env python3
"""Markdown の、指定した節だけを出す（手順書を全部読まずに済ませるため）。

使い方:
    ./dev sections <ファイル> <節の番号>...   例: ./dev sections docs/authoring/authoring-guide.md 1 2 5-1

節の番号は、見出しの先頭の番号（「## 5. 問題の書き方」は 5、「### 5-1. 問題文」は 5-1）。
5 と書くと、その下の 5-1、5-2 … も出る。題と最初の節の前の文は、いつも出す。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HEAD_RE = re.compile(r"^(#{2,6}) (?:([0-9]+(?:-[0-9]+)*)[. ])?")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def split(text: str) -> list[tuple[int, str | None, str]]:
    """[(見出しの深さ, 番号, 文)]。最初の節の前は (0, None, …)。コードの囲みの中の # は見出しとみなさない。"""
    out, fence = [(0, None, "")], False
    for line in text.splitlines(keepends=True):
        fence ^= bool(FENCE_RE.match(line))
        m = None if fence else HEAD_RE.match(line)
        if m:
            out.append((len(m.group(1)), m.group(2), line))
        else:
            depth, num, body = out[-1]
            out[-1] = (depth, num, body + line)
    return out


def pick(text: str, wanted: list[str]) -> str:
    parts = split(text)
    missing = [w for w in wanted if w not in {num for _, num, _ in parts}]
    if missing:
        have = "、".join(num for _, num, _ in parts if num)
        raise SystemExit(f"節がありません: {'、'.join(missing)}（ある節：{have or 'なし'}）")
    out, inside = [parts[0][2]], 0  # inside：選んだ節の深さ（その下の節も出す）
    for depth, num, body in parts[1:]:
        if inside and depth > inside:
            out.append(body)
            continue
        inside = depth if num in wanted else 0
        if inside:
            out.append(body)
    return "".join(out)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) < 2 or args[0].startswith("-"):
        raise SystemExit("使い方: ./dev sections <ファイル> <節の番号>...（例: docs/authoring/authoring-guide.md 1 2 5-1）")
    path = Path(args[0])
    if not path.is_file():
        raise SystemExit(f"ファイルがありません: {path}")
    print(pick(path.read_text(encoding="utf-8"), args[1:]), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
