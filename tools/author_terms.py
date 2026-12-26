#!/usr/bin/env python3
"""承認済みの用語の補足（docs/authoring/terms.json）と、問題の supplement。

    ./dev author-terms check [--exam <試験ID>]              supplement の文面が terms.json と同じかを確かめる（直さない）
    ./dev author-terms apply <試験ID> --terms <用語,…> [--ids <ID,…>] [--write]
        英文に用語が出る問題を並べる。--write を付けると、補足を一字一句そのまま写す（docs/authoring/translation.md の「2」の1）

1つの問題に補足が2つ以上あるときは、terms.json の順に、半角の空白1つでつなぐ。
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIMILAR = 0.6  # 一致しない文面のうち、これより似ているものを「違い」、そうでないものを「一覧にない補足」とする


def load_terms(root: Path) -> list[dict]:
    return json.loads((root / "docs" / "authoring" / "terms.json").read_text(encoding="utf-8"))["terms"]


def questions(root: Path, exam: str | None) -> list[tuple[Path, dict]]:
    return [(p, json.loads(p.read_text(encoding="utf-8"))) for p in sorted((root / "data" / "questions").glob(f"{exam or '*'}/*/*.json"))]


def split_supplement(text: str, terms: list[dict], lang: str) -> tuple[list[str], str]:
    """補足の文から、terms.json の文面を抜き出す。(見つかった用語, 残りの文) を返す。"""
    found = []
    for t in sorted(terms, key=lambda t: -len(t[lang])):  # 長い文面から（短いものが、長いものの一部のことがある）
        if t[lang] in text:
            found.append(t["term"])
            text = text.replace(t[lang], "", 1)
    return found, " ".join(text.split())


def closest(text: str, terms: list[dict], lang: str) -> tuple[str | None, float]:
    best = max(terms, key=lambda t: difflib.SequenceMatcher(None, t[lang], text, autojunk=False).ratio(), default=None)
    return (best["term"], difflib.SequenceMatcher(None, best[lang], text, autojunk=False).ratio()) if best else (None, 0.0)


def check(root: Path, exam: str | None) -> tuple[list[str], int]:
    """(表示の行, 違いの数)。"""
    terms = load_terms(root)
    order = [t["term"] for t in terms]
    seen, diffs, notes, others = 0, [], [], []
    used: dict[str, set[str]] = {}
    for _, q in questions(root, exam):
        sup = q.get("supplement")
        if not sup:
            continue
        seen += 1
        (ja, rest_ja), (en, rest_en) = (split_supplement(sup.get(lang, ""), terms, lang) for lang in ("ja", "en"))
        for t in set(ja) | set(en):
            used.setdefault(t, set()).add(q["exam"])
        if sorted(ja) != sorted(en):
            diffs.append(f"{q['id']}: 日本語は {'、'.join(sorted(ja)) or 'なし'}、英語は {'、'.join(sorted(en)) or 'なし'} だけが一致")
        for lang, rest in (("ja", rest_ja), ("en", rest_en)):
            if rest:
                term, ratio = closest(rest, terms, lang)
                (diffs if ratio >= SIMILAR else others).append(
                    f"{q['id']}（{lang}）: " + (f"「{term}」の文面と違う：{rest}" if ratio >= SIMILAR else f"一覧にない補足：{rest[:60]}…"))
        if not rest_ja and ja == en:
            want = " ".join(t["ja"] for t in sorted((t for t in terms if t["term"] in ja), key=lambda t: order.index(t["term"])))
            if sup["ja"] != want:
                notes.append(f"{q['id']}: 文面は同じで、つなげ方（順番か空白）が違う（{'、'.join(ja)}）")
    if exam is None:
        for t in terms:
            real = used.get(t["term"], set())
            if real != set(t["exams"]):
                notes.append(f"terms.json の「{t['term']}」の exams が {sorted(t['exams'])}、実際に使っているのは {sorted(real)}")
    out = []
    for title, xs in (("文面の違い", diffs), ("一覧にない補足（問題ごとの補足。違いではない）", others), ("そのほか", notes)):
        if xs:
            out += [f"## {title}：{len(xs)}", ""] + [f"- {x}" for x in xs] + [""]
    return [*out, f"補足のある {seen} 問を、{len(terms)} 件の用語と比べました。文面の違い {len(diffs)} 件"], len(diffs)


def english(q: dict) -> str:
    en = q["en"]
    return " ".join([en["question"], *(o["text"] + " " + o.get("note", "") for o in en["options"]),
                     *(c["text"] for c in en.get("choices", [])), en["explanation"]])


def apply(root: Path, exam: str, names: list[str], ids: set[str] | None, *, write: bool) -> list[str]:
    terms = load_terms(root)
    unknown = [n for n in names if n not in [t["term"] for t in terms]]
    if unknown:
        raise SystemExit(f"terms.json にない用語です: {', '.join(unknown)}（補足は、承認済みの文面だけを写せます）")
    out = []
    for path, q in questions(root, exam):
        if ids is not None and q["id"] not in ids and q["id"].split("-og-")[-1] not in ids:
            continue
        text = english(q)
        hit = [t for t in terms if t["term"] in names
               and re.search(rf"(?<![A-Za-z0-9_]){re.escape(t.get('match', t['term']))}(?![A-Za-z0-9_])", text, re.I)]
        if not hit:
            continue
        new = {lang: " ".join(t[lang] for t in hit) for lang in ("ja", "en")}
        label = "、".join(t["term"] for t in hit)
        if q.get("supplement") == new:
            out.append(f"{q['id']}: もう入っています（{label}）")
        elif q.get("supplement"):
            out.append(f"{q['id']}: 別の補足があるので、写しません。手で直してください（{label}）")
        else:
            out.append(f"{q['id']}: {'写しました' if write else '写す候補'}（{label}）")
            if write:
                items = list(q.items())
                keys = list(q)
                at = keys.index("doc_gaps" if "doc_gaps" in keys else "ja") + 1  # 並び順は docs/data-format.md の「2」
                body = dict(items[:at] + [("supplement", new)] + items[at:])
                path.write_text(json.dumps(body, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out or ["英文に用語が出る問題はありません（複数形や別の書き方は探しません）"]


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(prog="./dev author-terms", description="用語の補足の確認と写し")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check").add_argument("--exam")
    p = sub.add_parser("apply")
    p.add_argument("exam")
    p.add_argument("--terms", required=True, help="exam.md の「10」の用語（カンマ区切り）")
    p.add_argument("--ids", help="この問題だけを見る")
    p.add_argument("--write", action="store_true", help="問題のファイルに書く（付けなければ、候補を並べるだけ）")
    args = ap.parse_args(argv)
    if args.cmd == "check":
        lines, n = check(root, args.exam)
        print("\n".join(lines))
        return 1 if n else 0
    split = lambda v: [x.strip() for x in v.split(",") if x.strip()]  # noqa: E731
    print("\n".join(apply(root, args.exam, split(args.terms), set(split(args.ids)) if args.ids else None, write=args.write)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
