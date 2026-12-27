#!/usr/bin/env python3
"""CCDV-P を作るのに使ったトークンを、セッションの記録から数えて保存する。

Claude Code の記録（~/.claude/projects/）は約1か月で消えるので、数えた結果を usage.json に残す。
コンテナからは記録が見えないので、Linux 側の python3 で動かす（標準ライブラリだけ）。

    python3 -I docs/ccdv-p/usage/measure.py --add "量産 b01〜b03"   # いまのセッションを登録して、数え直す
    python3 -I docs/ccdv-p/usage/measure.py                          # 登録済みのセッションを数え直す
    （ほかのセッションは --session <ID の頭8字>。手順書の見直しなど、CCDV-P の外の作業は --group flow）

記録が消えたセッションは、前に保存した数字をそのまま残す。会話の中身は保存しない。
"""
from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA, PAGE = HERE / "usage.json", HERE / "usage.md"
PROJECTS = Path.home() / ".claude" / "projects"
PREFIX = str(ROOT.parent / "claude-code-training").replace("/", "-")
KEYS = {"input": "input_tokens", "cache_write": "cache_creation_input_tokens",
        "cache_read": "cache_read_input_tokens", "output": "output_tokens"}
WEIGHT = {"input": 1, "cache_write": 1.25, "cache_read": 0.1, "output": 5}
WINDOW = 12_100_000  # Pro の5時間枠1回分の目安。2026-12-08〜14 に上限で止まった8回の平均（1,115万〜1,325万）
SINCE = "2026-12-26"  # 工程0を始めた日
GROUPS = {"exam": "CCDV-P の作成", "flow": "参考：手順書の見直し（CCDV-P の作成には含めない）"}


def weighted(c: dict) -> float:
    return sum(c.get(k, 0) * w for k, w in WEIGHT.items())


def scan(path: Path, seen: set[str]) -> tuple[dict, str, str]:
    """1つの記録の合計と、始まりと終わりの日時。同じ応答は1回だけ数える（途中の行は、出力が少なく書かれている）。"""
    calls: dict[str, dict] = {}
    first = last = ""
    with path.open(encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                o = json.loads(line)
            except ValueError:
                continue
            t = o.get("timestamp") or ""
            first, last = first or t, t or last
            m = o.get("message")
            if o.get("type") != "assistant" or not isinstance(m, dict) or not m.get("usage"):
                continue
            row = {k: m["usage"].get(v) or 0 for k, v in KEYS.items()}
            old = calls.get(m["id"])
            if old is None or row["output"] >= old["output"]:
                calls[m["id"]] = row
    total: Counter = Counter()
    for mid, row in calls.items():
        if mid not in seen:  # 枝分かれしたセッションは、元の会話の写しを持つ
            seen.add(mid)
            total.update(row)
            total["calls"] += 1
    return dict(total), first, last


def hidden_calls(folder: Path, seen: set[str]) -> dict:
    """会話に出ない呼び出し（会話の要約など）。本体の会話に足す。"""
    total: Counter = Counter()
    for p in folder.glob("subagents/model-calls/*.record"):
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                came = (json.loads(line).get("attachment") or {}).get("came") or {}
            except ValueError:
                continue
            u, rid = came.get("usage"), came.get("requestId")
            if u and rid not in seen:
                seen.add(rid)
                total.update({k: u.get(v) or 0 for k, v in KEYS.items()})
                total["calls"] += 1
    return dict(total)


def measure(sid: str, seen: set[str]) -> dict | None:
    found = sorted(PROJECTS.glob(f"{PREFIX}*/{sid}*.jsonl"))
    if not found:
        return None
    if len(found) > 1:
        raise SystemExit(f"{sid} に当てはまる記録が複数あります。ID を長くしてください")
    main, first, last = scan(found[0], seen)
    main = dict(Counter(main) + Counter(hidden_calls(found[0].with_suffix(""), seen)))
    roles: dict[str, Counter] = {}
    for p in sorted(found[0].with_suffix("").glob("subagents/**/*.jsonl")):
        meta = p.with_suffix(".meta.json")
        role = json.loads(meta.read_text(encoding="utf-8")).get("agentType", "?") if meta.exists() else "?"
        c = Counter(scan(p, seen)[0])
        c["runs"] = 1
        roles.setdefault(role, Counter()).update(c)
    return {"from": first[:16], "to": last[:16], "main": main, "subagents": {k: dict(v) for k, v in sorted(roles.items())}}


def size(s: dict) -> float:
    return weighted(s.get("main", {})) + sum(weighted(v) for v in s.get("subagents", {}).values())


def codex(old: dict) -> dict:
    """Codex の記録（.cache/ccdv-p/codex/*.log）にある "tokens used"。重みは付かない。"""
    out = dict(old)
    for tree in ("claude-code-training.claude", "claude-code-training.codex"):
        for p in (ROOT.parent / tree / ".cache" / "ccdv-p" / "codex").glob("*.log"):
            n = re.findall(r"^tokens used\s*\n\s*([\d,]+)", p.read_text(encoding="utf-8", errors="replace"), re.M)
            if n:
                out[p.stem] = int(n[-1].replace(",", ""))
    return dict(sorted(out.items()))


def unregistered(ids: set[str]) -> list[str]:
    """登録もれの候補：工程0のあとに動き、CCDV-P のファイルを3回以上あつかったセッション。"""
    out = []
    for p in PROJECTS.glob(f"{PREFIX}*/*.jsonl"):
        if p.stem in ids:
            continue
        n, last = 0, ""
        with p.open(encoding="utf-8", errors="replace") as f:
            for line in f:
                m = re.search(r'"timestamp":"([^"]+)"', line)
                last = m.group(1) if m else last
                if '"tool_use"' in line and re.search(r"(docs|questions|doc-gaps)/ccdv-p/", line):
                    n += 1
        if n >= 3 and last >= SINCE:
            out.append(f"{p.stem[:8]}（{n}回）")
    return out


def man(x: float) -> str:
    return f"{x / 10_000:,.1f}万"


def page(d: dict) -> str:
    out = ["# CCDV-P を作るのに使ったトークン（実測）", "",
           "- `measure.py` が作るファイル。手で直さない。数字のもとは `usage.json`",
           "- 「換算」は、入力1・キャッシュの書き込み1.25・読み直し0.1・出力5の重みで、入力に直したもの",
           f"- 「5時間枠」は、Pro の1回分を約{WINDOW // 10_000:,}万とした目安（2026-12-08〜14 に上限で止まった8回の平均。当時 Pro だったことは推定）",
           "- 動いているセッションは、数えた時点まで。次に数えたときに増える", ""]
    for g, title in GROUPS.items():
        rows = sorted((s for s in d["sessions"].values() if s["group"] == g), key=lambda s: s["from"])
        if not rows:
            continue
        a, b = sum(weighted(s["main"]) for s in rows), sum(size(s) for s in rows)
        out += [f"## {title}", "",
                f"**合計 {man(b)}**（本体の会話 {man(a)}、サブエージェント {man(b - a)}）。Pro の5時間枠で約{b / WINDOW:.1f}回分", "",
                "| 始まり（UTC） | セッション | 作業 | 本体 | サブエージェント | 合計 |", "|---|---|---|---|---|---|"]
        out += [f"| {s['from'].replace('T', ' ')} | {s['id'][:8]} | {s['work']} | {man(weighted(s['main']))} | "
                f"{man(size(s) - weighted(s['main']))} | {man(size(s))} |" for s in rows]
        roles: dict[str, Counter] = {}
        for s in rows:
            for k, v in s["subagents"].items():
                roles.setdefault(k, Counter()).update(v)
        if g == "exam" and roles:
            out += ["", "### サブエージェントの役ごと", "", "| 役 | 起動 | 合計 | 1回あたり |", "|---|---|---|---|"]
            out += [f"| `{k}` | {v['runs']} | {man(weighted(v))} | {man(weighted(v) / v['runs'])} |"
                    for k, v in sorted(roles.items(), key=lambda x: -weighted(x[1]))]
        out.append("")
    out += ["## Codex", "", "Codex の表示の数字（重みなし。Claude の利用枠には入らない）。", ""]
    if d["codex"]:
        out += [f"合計 {man(sum(d['codex'].values()))}", "", "| 記録 | トークン |", "|---|---|"]
        out += [f"| {k} | {v:,} |" for k, v in d["codex"].items()]
    else:
        out.append("まだ動かしていない。")
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="CCDV-P を作るのに使ったトークンを数えて保存する")
    ap.add_argument("--add", metavar="作業", help="セッションを登録する（登録済みなら、作業の名前を書き換える）")
    ap.add_argument("--session", default=os.environ.get("CLAUDE_CODE_SESSION_ID"), help="セッションの ID（省略すると、いまのセッション）")
    ap.add_argument("--group", choices=GROUPS, default="exam")
    args = ap.parse_args()
    d = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else {"sessions": {}, "codex": {}}
    if args.add:
        found = sorted(PROJECTS.glob(f"{PREFIX}*/{args.session}*.jsonl")) if args.session else []
        if len(found) != 1:
            raise SystemExit(f"セッションが1つに決まりません：{args.session}")
        sid = found[0].stem
        d["sessions"].setdefault(sid, {"id": sid}).update(work=args.add, group=args.group)
    seen: set[str] = set()
    for sid, s in sorted(d["sessions"].items(), key=lambda x: x[1].get("from", "9")):
        new = measure(sid, seen)
        if new and size(new) >= size(s):  # 記録が消えたり欠けたりしたら、前の数字を残す
            s.update(new)
        elif new is None:
            print(f"記録がないので、前の数字を残します：{sid[:8]}")
    d["codex"] = codex(d["codex"])
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    PAGE.write_text(page(d), encoding="utf-8")
    total = sum(size(s) for s in d["sessions"].values() if s["group"] == "exam")
    print(f"CCDV-P の作成：{man(total)}（Pro の5時間枠で約{total / WINDOW:.1f}回分）→ {PAGE.relative_to(ROOT)}")
    miss = unregistered(set(d["sessions"]))
    if miss:
        print("登録もれかもしれないセッション：" + "、".join(miss))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
