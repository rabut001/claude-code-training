#!/usr/bin/env python3
"""スキルの入口（docs/authoring/skills/<名前>/SKILL.md）と、そこへのリンクを確かめる。

    ./dev py tools/check_skills.py

同じ確認が tests/test_check_skills.py にもあり、./dev check と CI で動く。
見るもの：.claude/skills/ と .agents/skills/ のリンク切れ、名前の食い違い、どこからもリンクされていないスキル、
入口が指す docs/ のファイルと節（「1」など）があるか、入口の大きさ。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = "docs/authoring/skills"
LINKS = (".claude/skills", ".agents/skills")
MAX_BYTES = 2048  # 入口の大きさの目安（1つ2KBまで。skills-plan.md）
DOC_RE = re.compile(r"`(docs/(?!tasks/)[^`<>*]+\.(?:md|json))`((?:\s*の\s*(?:「[0-9]+(?:-[0-9]+)?」〜?)+)?)")
# 指示書（docs/tasks/）は例の名前なので、あるかを見ない
SKILL_REF_RE = re.compile(r"スキル `([a-z-]+)`")


def problems(root: Path) -> list[str]:
    out = []
    names = {p.parent.name for p in (root / SKILLS).glob("*/SKILL.md")}
    linked = set()
    for folder in LINKS:
        for link in sorted((root / folder).glob("*")):
            where = f"{folder}/{link.name}"
            if not link.is_symlink():
                out.append(f"{where}: リンクではありません（中身は {SKILLS}/ に置く）")
            elif not (link / "SKILL.md").is_file():
                out.append(f"{where}: リンクが切れています（{link.readlink()}）")
            elif link.resolve() != (root / SKILLS / link.name).resolve():
                out.append(f"{where}: 同じ名前の {SKILLS}/{link.name} を指していません（{link.readlink()}）")
            else:
                linked.add(link.name)
    out += [f"{SKILLS}/{n}: {' と '.join(LINKS)} のどちらからもリンクされていません" for n in sorted(names - linked)]
    for name in sorted(names):
        path = root / SKILLS / name / "SKILL.md"
        text, where = path.read_text(encoding="utf-8"), f"{SKILLS}/{name}/SKILL.md"
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        head = dict(re.findall(r"^(\w+): *(.+)$", m.group(1), re.M)) if m else {}
        if head.get("name") != name:
            out.append(f"{where}: 先頭の name がフォルダの名前（{name}）と違います")
        if not head.get("description"):
            out.append(f"{where}: 先頭に description がありません")
        size = len(text.encode("utf-8"))
        if size > MAX_BYTES:
            out.append(f"{where}: {size} バイトあります（{MAX_BYTES} バイトまで。決まりは手順書に書く）")
        for doc, sections in DOC_RE.findall(text):
            target = root / doc
            if not target.is_file():
                out.append(f"{where}: {doc} がありません")
                continue
            headings = set(re.findall(r"^#+ ([0-9]+(?:-[0-9]+)?)\.? ", target.read_text(encoding="utf-8"), re.M))
            out += [f"{where}: {doc} に「{s}」の節がありません" for s in re.findall(r"「([^」]+)」", sections) if s not in headings]
        out += [f"{where}: スキル {s} がありません" for s in SKILL_REF_RE.findall(text) if s not in names]
    return out


def main() -> int:
    found = problems(ROOT)
    print("\n".join(found) if found else "スキルの入口に問題はありません")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
