#!/usr/bin/env python3
"""ユーザーに見せる確認用のページを、問題の ja から作る（plan_format 2 の試験。関門②③④）。

    ./dev author-page <試験ID>                          作風の確認：verdicts.json の user が pending の問題
    ./dev author-page <試験ID> --ids <ID,…>             作風の確認：選んだ問題
    ./dev author-page <試験ID> --translation --ids <ID,…>  和訳の確認：選んだ問題と、「注意」の全件

書き出し先は .cache/<試験ID>/user-check/（--out で変えられる）。手順は docs/authoring/review.md の「8」と translation.md の「8」。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_ccar_f as cc  # noqa: E402
from author_review import exam_v2, fail, full_ids  # noqa: E402
from exam_config import Exam  # noqa: E402
from validate import GAP_ID_RE, JA_PUBLISHED  # noqa: E402

ROOT = cc.ROOT
POINT_RE = re.compile(r"^- 確認してほしい点：(.*?)(?=^- |^## |\Z)", re.S | re.M)


def ja_view(q: dict) -> dict:
    """問題の ja を、ページの形（options を id で引ける形）にする。"""
    ja = q["ja"]
    return {"question": ja.get("question"), "explanation": ja.get("explanation"),
            "options": {o["id"]: o for o in ja.get("options") or []},
            "choices": {c["id"]: c["text"] for c in ja.get("choices") or []}}


def pair(en: str | None, ja: str | None) -> str:
    return f'<div class="pair"><div class="en">{cc._esc(en)}</div><div class="ja">{cc._esc(ja)}</div></div>'


def gap_html(gid: str, g: dict) -> str:
    refs = "、".join(f'<a href="{html.escape(r["url"])}" target="_blank">{cc._esc(r["title"])}</a>' for r in g["references"])
    return (f'<div class="expl"><b>注意（{html.escape(gid)}、{g["checked"].replace("-", "/")} 時点）</b>'
            f'{pair(g["en"], g["ja"].get("text"))}<div class="note">{refs}</div></div>')


def reveal_html(q: dict, gaps: dict[str, dict], section: str) -> str:
    """解説の下に出すもの：「注意」、補足、確認してほしい点。正解を開くまで見えない。"""
    out = "".join(gap_html(g, gaps[g]) for g in q.get("doc_gaps", []) if g in gaps)
    sup = q.get("supplement")
    if sup:
        out += f'<div class="expl"><b>補足（このアプリの作成者による追記）</b>{pair(sup["en"], sup["ja"])}</div>'
    m = POINT_RE.search(section)
    if m and m.group(1).strip():
        text = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S).strip()
        out += f'<div class="expl"><b>確認してほしい点</b><div style="white-space:pre-line">{cc._esc(text)}</div></div>'
    return out


def gap_card(gid: str, g: dict, used: list[str]) -> str:
    """「注意」だけのカード。押しボタンの動きは問題のカードと同じ形にそろえる。"""
    return f"""
  <section class="card revealed" id="{gid}" data-id="{gid}">
    <header><h2>「注意」 {gid}</h2><span class="meta">使う問題：{html.escape('、'.join(used))}</span></header>
    {gap_html(gid, g)}
    <button class="show" type="button">正解と解説を見る</button>
    <div class="fb">
      <label><input type="radio" name="r-{gid}" value="ok"> 問題なし</label>
      <label><input type="radio" name="r-{gid}" value="ng"> 指摘あり</label>
      <textarea placeholder="指摘（任意）"></textarea>
    </div>
  </section>"""


def make_page(root: Path, ex: Exam, ids: list[str] | None, gap_ids: list[str] | None, *, translation: bool,
              commit: str, out: Path) -> list[str]:
    """ページを書き出し、知らせることの行を返す。gap_ids が None なら、和訳の確認では「注意」の全件を出す。"""
    vpath = root / ex.docs / "review" / "verdicts.json"
    verdicts = json.loads(vpath.read_text(encoding="utf-8")) if vpath.is_file() else {}
    if ids is None:
        if translation:
            fail("和訳の確認では、--ids で問題を選んでください（選び方は docs/authoring/translation.md の「8」）")
        ids = [k for k, v in verdicts.items() if isinstance(v, dict) and v.get("user") == "pending"]
    qroot = root / "data" / "questions"
    all_qs = {q["id"]: q for q in cc.load_questions(qroot, ex.name, None)}
    missing = [i for i in ids if i not in all_qs]
    if missing:
        fail(f"問題が見つかりません: {', '.join(missing)}")
    gaps = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(cc.gap_dir(qroot, ex.name).glob("*.json"))}
    cards = (gap_ids if gap_ids is not None else sorted(gaps)) if translation or gap_ids else []
    unknown = [g for g in cards if g not in gaps]
    if unknown:
        fail(f"「注意」が見つかりません: {', '.join(unknown)}")
    if not ids and not cards:
        fail("見せる問題がありません（verdicts.json に user が pending の問題がない）")
    shown_gaps = set(cards) | {g for i in ids for g in all_qs[i].get("doc_gaps", [])}
    status = {i: all_qs[i]["ja"]["status"] for i in ids} | {g: gaps[g]["ja"]["status"] for g in sorted(shown_gaps) if g in gaps}
    todo = [i for i, s in status.items() if s == "todo"]
    if todo:
        fail(f"まだ訳していないので、ページを作れません: {', '.join(todo)}")
    title = f"{ex.name.upper()} {'和訳' if translation else '作風'}の確認"
    lead = (f"見ている版：コミット <code>{html.escape(commit)}</code>。和訳は、問題データに入っている訳です。正解の選択肢は、アプリでは並べ替えて表示されます。"
            "「正解と解説を見る」を押すまで、正解、解説、「注意」、補足、確認してほしい点は隠れています。"
            "チェックの状態はこのブラウザに保存されます（ページの中身が変わると、最初からになります）。")
    if translation:
        lead += "見てほしいのは、日本語だけを読んで意味が取れるか、英文と違う意味に読めないか、訳から答えが分からないかです。"
    sections = {} if translation else {i: cc._review_section(root / ex.docs, verdicts.get(i, {}).get("batch", ""), i) for i in ids}
    used = {g: [i for i, q in all_qs.items() if g in q.get("doc_gaps", [])] for g in cards}
    style = cc.PageStyle(title=title, lead=lead, want=ids, ja={i: ja_view(all_qs[i]) for i in ids},
                         reveal={i: reveal_html(all_qs[i], gaps, sections.get(i, "")) for i in ids},
                         tail="".join(gap_card(g, gaps[g], used[g]) for g in cards), toc=[(g, g) for g in cards])
    cc.user_check_html(root, qroot, ex.name, None, out, ids, style)
    lines = [f"{out.relative_to(root) if out.is_relative_to(root) else out}（{len(ids)}問" + (f"、「注意」 {len(cards)}件" if cards else "") + "）"]
    draft = [i for i, s in status.items() if s not in JA_PUBLISHED]
    if draft:
        lines.append(f"注意：まだ checked でない訳があります（{', '.join(draft)}）")
    return lines


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(prog="./dev author-page", description="ユーザーに見せる確認用のページを、問題の ja から作る")
    ap.add_argument("exam", help="試験ID")
    ap.add_argument("--ids", help="問題ID（カンマ区切り。省くと、user が pending の問題）")
    ap.add_argument("--translation", action="store_true", help="和訳の確認（関門④）。「注意」の全件も出す")
    ap.add_argument("--gaps", help="「注意」を選んで出す（差のID のカンマ区切り。none で出さない）")
    ap.add_argument("--out", type=Path, help="書き出し先（既定: .cache/<試験ID>/user-check/style.html か translation.html）")
    ap.add_argument("--commit", default="-", help=argparse.SUPPRESS)  # dev が渡す
    args = ap.parse_args(argv)
    ex = exam_v2(root, args.exam)
    gap_ids = None if args.gaps is None else [g.strip() for g in args.gaps.split(",") if g.strip() not in ("", "none")]
    if gap_ids and not all(GAP_ID_RE.match(g) for g in gap_ids):
        fail("--gaps は、G-2.1-a のような差のID をカンマで区切ってください")
    out = args.out or Path(".cache") / ex.name / "user-check" / ("translation.html" if args.translation else "style.html")
    print("\n".join(make_page(root, ex, full_ids(ex, args.ids) if args.ids else None, gap_ids, translation=args.translation,
                              commit=args.commit, out=root / out)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
