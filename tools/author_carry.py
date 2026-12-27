#!/usr/bin/env python3
"""部分更新で、旧版の問題・計画・判定を新しい試験へ写す（docs/authoring/update.md の「5」）。

    ./dev author-carry <新しい試験ID>                 残す問題を写し、外す問題の番号を使用済みにする
    ./dev author-carry <新しい試験ID> --fix <ID,…>    直す問題を写す（そのバッチを始めるときに。判定は「直す」になる）

- 仕分けは docs/<新しい試験ID>/triage.md から読む。旧版の試験ID は「- 旧版：`<試験ID>`」の行、直す・外す問題は、表の
  「| `<旧版の問題ID>` | 直す |」か「| … | 外す |」の行。表にない旧版の問題は、残す問題とみなす
- 問題ID は、略号だけを新しい試験のものに変える（ccarf-og-1.2-003 → ccarf2612-og-1.2-003）。計画の中の、ほかの問題を指す ID も同じ
- 計画には carried_from（旧版の問題ID）を足す。旧版の形のままでよい印で、check_ccar_f.py が見る。計画を書き直したら消す
- 参考資料の URL は、台帳の .md の形なら、読みやすいページ（.md を除いた URL）に直す。計画と問題の両方を同じに直す
- 判定は、旧版で合格していて、そのあと変わっていない問題だけを引き継ぐ。問題ID と URL が変わるので、sha256 は計算し直す
- 直す問題の和訳は、英文が変わるので未訳（todo）に戻す。残す問題の和訳は、状態ごと引き継ぐ
- もうあるファイルと判定は変えない。何度動かしてもよい。旧版の側は読むだけ
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_ccar_f as cc  # noqa: E402
from author_review import exam_v2, fail, read_json, write_json  # noqa: E402
from exam_config import Exam, load_exam  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FROM_RE = re.compile(r"^- 旧版：`([^`]+)`", re.M)
ROW_RE = re.compile(r"^\|\s*`([^`|]+-og-[0-9.]+-[0-9]+)`\s*\|\s*([^|]*?)\s*\|", re.M)
FIX, DROP = "直す", "外す"
BATCH = "carried"  # verdicts.json の batch。旧版の判定を引き継いだ印


def read_triage(root: Path, new: Exam) -> tuple[Exam, dict[str, str]]:
    """仕分けの表。（旧版の試験, {旧版の問題ID: 直す・外す}）"""
    path = root / new.docs / "triage.md"
    where = path.relative_to(root)
    if not path.is_file():
        fail(f"仕分けがありません: {where}")
    text = path.read_text(encoding="utf-8")
    m = FROM_RE.search(text)
    if not m or "<" in m.group(1):
        fail(f"{where} に「- 旧版：`<旧版の試験ID>`」の行がありません")
    old = load_exam(root, m.group(1))
    if old.name == new.name:
        fail(f"{where} の旧版が、新しい試験と同じです")
    rows: dict[str, str] = {}
    for iid, what in ROW_RE.findall(text):
        if not old.id_re.match(iid):
            fail(f"{where}: {iid} は、{old.name} の問題ID ではありません")
        if what not in (FIX, DROP):
            fail(f"{where}: {iid} の扱いは「{FIX}」か「{DROP}」にしてください（いまは「{what}」。残す問題は書かない）")
        if iid in rows:
            fail(f"{where}: {iid} が2回あります")
        rows[iid] = what
    return old, rows


def new_id(old: Exam, new: Exam, iid: str) -> str:
    return iid.replace(f"{old.prefix}-og-", f"{new.prefix}-og-", 1)


def readable(refs: list[dict]) -> list[dict]:
    """参考資料の URL を、学習者が読みやすいページにする（どちらの形も、台帳の URL として認められる。cc.reference_urls）"""
    return [{**r, "url": r["url"].removesuffix(".md")} for r in refs]


def files_of(root: Path, ex: Exam, iid: str) -> tuple[Path, Path]:
    """（計画, 問題）"""
    d = f"d{ex.id_re.match(iid).group(1)}"
    return root / ex.docs / "plan" / d / f"{iid}.json", root / "data" / "questions" / ex.name / d / f"{iid}.json"


def carry(root: Path, name: str, fix: list[str] | None) -> list[str]:
    new = exam_v2(root, name)
    old, rows = read_triage(root, new)
    if old.axes != new.axes:
        fail(f"exam.json の axes が旧版と違います（旧版 {list(old.axes)}、新しい試験 {list(new.axes)}）。旧版の計画を写せません")
    questions = {q["id"]: q for q in (read_json(p) for p in sorted((root / "data" / "questions" / old.name).glob("*/*.json")))}
    verdicts = read_json(root / old.docs / "review" / "verdicts.json")
    unknown = sorted(rows.keys() - questions.keys())
    if unknown:
        fail(f"triage.md に、旧版にない問題があります: {', '.join(unknown)}")
    if fix is None:
        ids = sorted(questions.keys() - rows.keys())
    else:
        ids = [new_id(new, old, i if "-og-" in i else f"{old.prefix}-og-{i}") for i in fix]  # 新しいID、旧版のID、1.1-001 のどれでも
        wrong = [i for i in ids if rows.get(i) != FIX]
        if wrong:
            fail(f"triage.md で「{FIX}」になっていない問題です: {', '.join(wrong)}")

    stale = [i for i in ids if (verdicts.get(i) or {}).get("verdict") != "pass"
             or verdicts[i].get("sha256") != cc.review_sha256(questions[i])]
    if stale and fix is None:
        fail(f"旧版で合格していないか、合格のあとで変わった問題は、そのまま残せません。triage.md で「{FIX}」にしてください: {', '.join(stale)}")
    noted = [i for i in ids if questions[i].get("doc_gaps")]
    if noted:
        fail(f"「注意」（doc_gaps）のある問題を写すことには、まだ対応していません: {', '.join(noted)}")
    lost = [i for i in ids if not files_of(root, old, i)[0].is_file()]
    if lost:
        fail(f"旧版に計画がない問題です: {', '.join(lost)}")

    # ここまでで全部確かめてから書く
    path = root / new.docs / "review" / "verdicts.json"
    data = read_json(path) if path.is_file() else {
        "_comment": "Review verdicts, written by ./dev review verdict (docs/authoring/review.md, section 5) and ./dev author-carry "
                    "(batch: carried = the previous edition's verdict, docs/authoring/update.md, section 5)."}
    copied, kept = 0, []
    for iid in ids:
        nid = new_id(old, new, iid)
        (old_plan, _), (plan, question) = files_of(root, old, iid), files_of(root, new, nid)
        if plan.exists() or question.exists() or nid in data:
            kept.append(nid)
            continue
        text = json.dumps(read_json(old_plan), ensure_ascii=False).replace(f"{old.prefix}-og-", f"{new.prefix}-og-")
        p = json.loads(text)
        write_json(plan, {**p, "references": readable(p["references"]), cc.CARRIED: iid})
        q = {**questions[iid], "id": nid, "exam": new.name, "references": readable(questions[iid]["references"])}
        if fix is not None:
            q["ja"] = {"status": "todo"}
        write_json(question, q)
        entry = {"verdict": "pass" if fix is None else "fix", "round": 1, "sha256": cc.review_sha256(q), "batch": BATCH}
        if fix is None and "user" in verdicts[iid]:
            entry["user"] = verdicts[iid]["user"]
        data[nid] = entry
        copied += 1
    out = [f"{old.name} → {new.name}：{copied}問を写しました（{'残す' if fix is None else FIX}問題）"]
    if kept:
        out.append(f"もうあるので変えていない問題：{len(kept)}問" + (f"（{', '.join(cc.short(i, new) for i in kept)}）" if len(kept) <= 10 else ""))
    if fix is None:
        for iid in (i for i, what in sorted(rows.items()) if what == DROP):
            nid = new_id(old, new, iid)
            left = [p.relative_to(root).as_posix() for p in files_of(root, new, nid) if p.exists()]
            if left:
                out.append(f"外す問題のファイルが残っています。消してから、もう一度動かしてください: {'、'.join(left)}")
            else:
                data[nid] = {"verdict": "drop", "round": 1, "batch": BATCH}  # 番号を使い回さないため
        for what in (FIX, DROP):
            some = sorted(cc.short(i, old) for i, w in rows.items() if w == what)
            out.append(f"{what}問題：{len(some)}問" + (f"（{', '.join(some)}）" if some else ""))
    write_json(path, data)
    return out


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(prog="./dev author-carry", description="部分更新で、旧版の問題・計画・判定を新しい試験へ写す")
    ap.add_argument("exam", metavar="試験ID", help="新しい試験の ID")
    ap.add_argument("--fix", metavar="ID,…", help="直す問題を写す（triage.md で「直す」にした問題。1.1-005 のように略してもよい）")
    args = ap.parse_args(argv)
    fix = [i.strip() for i in args.fix.split(",") if i.strip()] if args.fix is not None else None
    if fix == []:
        fail("--fix に問題ID がありません")
    print("\n".join(carry(root, args.exam, fix)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
