#!/usr/bin/env python3
"""CCAR-F の出題計画と自作の問題を確かめ、進み具合を集計する。

作問ガイド（docs/ccar-f/authoring-guide.md）と指示書（docs/tasks/claude-001-ccar-f-roadmap.md）の
工程4・7・8で使う。tools/validate.py が問題ファイルの形を確かめるのに対して、こちらは
「計画どおりか」「作問ガイドの目安に合うか」を確かめる。

使い方（開発用コンテナ経由）:
    ./dev py tools/check_ccar_f.py                 # docs/ccar-f/plan/ と data/questions/ccar-f/
    ./dev py tools/check_ccar_f.py --questions tests/fixtures/questions

レビュー（docs/ccar-f/review/README.md）で使う機能:
    ./dev py tools/check_ccar_f.py --questions <問題フォルダ> --blind .cache/ccar-f/review/<バッチ> [--ids <ID>,...]
        正解を隠した問題用紙（sheet.md、options-only.md）と、採点用の鍵（key.json）を作る
    ./dev py tools/check_ccar_f.py --grade .cache/ccar-f/review/<バッチ>
        解答（answers.json）を鍵と照らして採点する

エラーが1つでもあれば終了コード 1 を返す。標準ライブラリだけで動く。
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAM = "ccar-f"
ID_RE = re.compile(r"^ccarf-og-([0-9])\.([0-9])-([0-9]{3})$")
TS_RE = re.compile(r"^[0-9]\.[0-9]$")
SOURCE_ROW_RE = re.compile(r"^\|\s*(S[0-9]{2})\s*\|\s*(.+?)\s*\|\s*(https://\S+?)\s*\|")
# 問題の型（作問ガイドの「3-1」）。配分の目安は plan/targets.json の patterns
PATTERNS = ("direct", "symptom", "tradeoff", "knowledge")
ASKS = {"first-step", "most-effective", "root-cause", "best-approach", "evaluate-proposal", "select-n"}
KINDS = {"judgment", "knowledge"}
TRAPS = {
    # 判断の誤り
    "prompt-instead-of-enforcement", "vague-instruction", "over-engineered", "solves-different-problem",
    "blames-wrong-component", "unreliable-proxy", "suppresses-signal", "shifts-burden", "overreacts-to-failure",
    "more-capacity", "over-privileged", "premature-action", "ignores-constraint", "guesses-instead-of-asking",
    "self-review",
    # 知識の誤り
    "nonexistent-feature", "wrong-scope", "wrong-mechanism", "false-limitation",
}
ITEM_KEYS = {"id", "domain", "ts", "type", "select", "difficulty", "pattern", "ask", "situation", "tests",
             "correct", "wrong", "references", "avoid"}
ITEM_REQUIRED = ITEM_KEYS - {"avoid"}
CORRECT_KEYS = {"point", "basis"}
WRONG_KEYS = {"point", "why_wrong", "kind", "trap", "basis"}
WRONG_REQUIRED = WRONG_KEYS - {"trap"}
NUMBER_WORDS = {2: "TWO", 3: "THREE", 4: "FOUR"}

# 作問ガイドの目安（警告だけ）
STEM_WORDS = (30, 100)
OPTION_WORDS = (8, 35)
OPTION_RATIO = 1.5
NOTE_WORDS = {"correct": 25, "wrong": 20}   # 理由（note）の語数の上限
EXPLANATION_WORDS = 30                      # 解説の語数の上限
FEEDBACK_WORDS = 110                        # 4択の問題の理由と解説の合計の上限（目安は 80〜100語）
FEEDBACK_PER_EXTRA_OPTION = 15              # 選択肢が5つ以上のとき、1つにつき足す語数
TASK_TOOL_FIRST = re.compile(r"Task tool \(named `Agent` in current versions of the Agent SDK\)")
LONGEST_CORRECT_SHARE = 1 / 3  # 正解が最も長い選択肢になっている割合の上限（12問以上で確かめる）
SHINGLE = 6                      # 公式サンプルとの重なりを見る語の並びの長さ
SHINGLE_SHARE = 0.08             # 問題の語の並びのうち、サンプルと同じものの割合の上限


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def err(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


def nonempty(v) -> bool:
    return isinstance(v, str) and v.strip() != ""


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


def load_json(r: Report, path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        r.err(str(path), f"JSON を読めません（{e}）")
        return None


def load_sources(path: Path) -> dict[str, tuple[str, str]]:
    """資料の台帳（docs/ccar-f/sources.md）から {番号: (題名, URL)} を読む。"""
    out = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            m = SOURCE_ROW_RE.match(line)
            if m:
                out[m.group(1)] = (m.group(2), m.group(3))
    return out


def reference_urls(sources: dict[str, tuple[str, str]]) -> dict[str, str]:
    """参考資料に書いてよい {URL: 題名}。台帳の URL が .md で終わるものは、読みやすいページ（.md を除いた URL）も認める。"""
    out = {}
    for title, url in sources.values():
        out[url] = title
        if url.endswith(".md"):
            out[url[:-3]] = title
    return out


def check_references(r: Report, where: str, refs, sources: dict[str, tuple[str, str]]) -> None:
    if not isinstance(refs, list) or not 1 <= len(refs) <= 3:
        r.err(where, "references は1〜3件の配列にしてください")
        return
    urls = reference_urls(sources)
    for ref in refs:
        if not isinstance(ref, dict) or set(ref) != {"title", "url"}:
            r.err(where, "references の1件は { \"title\", \"url\" } にしてください")
        elif ref["url"] not in urls:
            r.err(where, f"references の URL {ref['url']!r} が資料の台帳にありません")
        elif ref["title"] != urls[ref["url"]]:
            r.err(where, f"references の題名は台帳のとおり {urls[ref['url']]!r} にしてください")


def load_samples(path: Path | None) -> dict[str, set[tuple[str, ...]]]:
    """試験ガイドのテキストから、公式サンプル問題ごとの語の並び（問題文と選択肢）を作る。"""
    if path is None or not path.is_file():
        return {}
    text = path.read_text(encoding="utf-8", errors="replace")
    start = text.find("9. Sample Questions")
    if start < 0:
        return {}
    text = text[start:]
    parts = re.split(r"\nQuestion ([0-9]+):", text)[1:]
    out = {}
    for i in range(0, len(parts) - 1, 2):
        body = parts[i + 1].split("Correct Answer:")[0]
        out[f"Q{parts[i]}"] = shingles(words(body))
    return out


def shingles(ws: list[str]) -> set[tuple[str, ...]]:
    return {tuple(ws[i:i + SHINGLE]) for i in range(len(ws) - SHINGLE + 1)}


# ---------------------------------------------------------------- 計画

def check_basis(r: Report, where: str, basis, sources: dict[str, tuple[str, str]], *, required: bool) -> None:
    if not isinstance(basis, list) or not all(isinstance(b, str) for b in basis):
        r.err(where, "basis は資料の番号（S01 など）の配列にしてください")
        return
    if required and not basis:
        r.err(where, "basis が空です（正解と知識の誤りには資料の裏付けが必須）")
    for b in basis:
        if b not in sources:
            r.err(where, f"basis の {b} が資料の台帳（docs/ccar-f/sources.md）にありません")


def check_item(r: Report, where: str, it: dict, scenario: str, targets: dict, sources: dict[str, tuple[str, str]]) -> None:
    if not isinstance(it, dict):
        r.err(where, "計画の1問はオブジェクトにしてください")
        return
    for k in sorted(ITEM_REQUIRED - it.keys()):
        r.err(where, f"{k} がありません")
    for k in sorted(it.keys() - ITEM_KEYS):
        r.err(where, f"知らない項目 {k} があります")
    iid, ts, dom = it.get("id"), it.get("ts"), it.get("domain")
    m = ID_RE.match(iid) if isinstance(iid, str) else None
    if not m:
        r.err(where, "id は ccarf-og-<TS>-<3桁の連番> にしてください（例: ccarf-og-1.2-001）")
    elif f"{m.group(1)}.{m.group(2)}" != ts:
        r.err(where, f"id の TS と ts（{ts}）が違います")
    tsinfo = targets["task_statements"].get(ts) if isinstance(ts, str) else None
    if tsinfo is None:
        r.err(where, f"ts {ts!r} は試験ガイドの Task Statement ではありません（plan/targets.json）")
    else:
        if dom != f"d{ts[0]}":
            r.err(where, f"domain は d{ts[0]} にしてください（TS {ts} の分野）")
        if scenario not in tsinfo["scenarios"]:
            r.err(where, f"TS {ts} はシナリオ {scenario} に置けません（置けるのは {', '.join(tsinfo['scenarios'])}）")
    typ, sel = it.get("type"), it.get("select")
    correct, wrong = it.get("correct"), it.get("wrong")
    if typ not in ("single", "multi"):
        r.err(where, "type は single か multi にしてください")
    if it.get("difficulty") not in (1, 2, 3):
        r.err(where, "difficulty は 1・2・3 のどれかにしてください")
    pattern = it.get("pattern")
    if pattern not in PATTERNS:
        r.err(where, f"pattern は {', '.join(PATTERNS)} のどれかにしてください")
    ask = it.get("ask")
    if ask not in ASKS:
        r.err(where, f"ask は {', '.join(sorted(ASKS))} のどれかにしてください")
    elif (ask == "select-n") != (typ == "multi"):
        r.err(where, "複数選ぶ問題（multi）の ask は select-n、1つ選ぶ問題では select-n 以外にしてください")
    for k in ("situation", "tests"):
        if k in it and not nonempty(it[k]):
            r.err(where, f"{k} が空です")
    if not isinstance(correct, list) or not correct:
        r.err(where, "correct は1つ以上の要素を持つ配列にしてください")
        correct = []
    if not isinstance(wrong, list) or len(wrong) < 3:
        r.err(where, "wrong は3つ以上の要素を持つ配列にしてください")
        wrong = wrong if isinstance(wrong, list) else []
    if typ == "single" and (sel != 1 or len(correct) != 1):
        r.err(where, "1つ選ぶ問題は select 1、correct 1つにしてください")
    if typ == "multi" and (not isinstance(sel, int) or sel < 2 or sel != len(correct)):
        r.err(where, "複数選ぶ問題は select を correct の数（2以上）と同じにしてください")
    if pattern == "knowledge" and not any(isinstance(w, dict) and w.get("kind") == "knowledge" for w in wrong):
        r.warn(where, "pattern が knowledge なのに、知識の誤り（kind: knowledge）の選択肢がありません")
    n = len(correct) + len(wrong)
    if not 4 <= n <= 6:
        r.err(where, f"選択肢は4〜6個にしてください（いまは {n} 個）")
    elif typ == "single" and n != 4:
        r.warn(where, f"1つ選ぶ問題の選択肢は4つが目安です（いまは {n} 個）")
    for i, c in enumerate(correct):
        w = f"{where} correct[{i}]"
        if not isinstance(c, dict):
            r.err(w, "オブジェクトにしてください")
            continue
        for k in sorted(CORRECT_KEYS ^ c.keys()):
            r.err(w, f"{k} が{'ありません' if k in CORRECT_KEYS else '余分です'}")
        if not nonempty(c.get("point")):
            r.err(w, "point が空です")
        check_basis(r, w, c.get("basis", []), sources, required=True)
    for i, x in enumerate(wrong):
        w = f"{where} wrong[{i}]"
        if not isinstance(x, dict):
            r.err(w, "オブジェクトにしてください")
            continue
        for k in sorted(WRONG_REQUIRED - x.keys()):
            r.err(w, f"{k} がありません")
        for k in sorted(x.keys() - WRONG_KEYS):
            r.err(w, f"知らない項目 {k} があります")
        for k in ("point", "why_wrong"):
            if not nonempty(x.get(k)):
                r.err(w, f"{k} が空です")
        if x.get("kind") not in KINDS:
            r.err(w, "kind は judgment か knowledge にしてください")
        if "trap" in x and x["trap"] not in TRAPS:
            r.err(w, f"trap {x['trap']!r} は作問ガイドの「5」の一覧にありません")
        check_basis(r, w, x.get("basis", []), sources, required=x.get("kind") == "knowledge")
    if "references" in it:
        check_references(r, where, it["references"], sources)
    avoid = it.get("avoid", [])
    if not isinstance(avoid, list) or not all(nonempty(a) for a in avoid):
        r.err(where, "avoid は空でない文字列の配列にしてください")


def load_plans(r: Report, plan_dir: Path, scenarios: set[str], targets: dict,
               sources: dict[str, tuple[str, str]]) -> dict[str, tuple[str, dict]]:
    """計画をすべて読み、{問題ID: (シナリオ, 計画の1問)} を返す。"""
    items: dict[str, tuple[str, dict]] = {}
    for path in sorted(plan_dir.glob("s*.json")):
        where = path.name
        plan = load_json(r, path)
        if plan is None:
            continue
        sc = path.stem
        if sc not in scenarios:
            r.err(where, f"シナリオ {sc} は試験ファイルにありません")
        if not isinstance(plan, dict) or plan.get("scenario") != sc:
            r.err(where, f"scenario は {sc!r} にしてください（ファイル名と同じ）")
            continue
        for k in sorted(plan.keys() - {"scenario", "verified", "items"}):
            r.err(where, f"知らない項目 {k} があります")
        if not isinstance(plan.get("items"), list):
            r.err(where, "items は配列にしてください")
            continue
        for i, it in enumerate(plan["items"]):
            iid = it.get("id") if isinstance(it, dict) else None
            w = f"{where} {iid or f'items[{i}]'}"
            check_item(r, w, it, sc, targets, sources)
            if isinstance(iid, str):
                if iid in items:
                    r.err(w, f"id が重複しています（{items[iid][0]}.json にもあります）")
                else:
                    items[iid] = (sc, it)
    return items


def check_counts(r: Report, items: dict[str, tuple[str, dict]], targets: dict) -> None:
    by_ts = Counter(it.get("ts") for _, it in items.values())
    for ts, info in targets["task_statements"].items():
        if by_ts[ts] > info["items"]:
            r.err("計画", f"TS {ts} の問題が目標（{info['items']}問）より多い（{by_ts[ts]}問）")
    by_pattern = Counter(it.get("pattern") for _, it in items.values())
    for pat, n in targets.get("patterns", {}).items():
        if by_pattern[pat] > n:
            r.warn("計画", f"型 {pat} の問題が目安（{n}問）より多い（{by_pattern[pat]}問）。ほかの型が足りなくなります")
    seqs = defaultdict(list)
    for iid in items:
        m = ID_RE.match(iid)
        if m:
            seqs[f"{m.group(1)}.{m.group(2)}"].append(int(m.group(3)))
    for ts, ns in seqs.items():
        if sorted(ns) != list(range(1, len(ns) + 1)):
            r.warn("計画", f"TS {ts} の連番が 001 から続いていません（{', '.join(f'{n:03d}' for n in sorted(ns))}）")


# ---------------------------------------------------------------- 問題

def check_question(r: Report, path: Path, q: dict, sc: str, it: dict, targets: dict,
                   sources: dict[str, tuple[str, str]], samples: dict) -> bool | None:
    """計画と問題を突き合わせる。1つ選ぶ問題では「正解が最も長い選択肢か」を返す。"""
    w = q.get("id", path.name)
    ts = it.get("ts")
    title = targets["task_statements"].get(ts, {}).get("title")
    for k in ("domain", "type", "select", "difficulty"):
        if q.get(k) != it.get(k):
            r.err(w, f"{k} が計画（{it.get(k)!r}）と違います（{q.get(k)!r}）")
    if q.get("scenario") != sc:
        r.err(w, f"scenario が計画（{sc}）と違います（{q.get('scenario')!r}）")
    if title and q.get("subdomain") != f"{ts} {title}":
        r.err(w, f"subdomain は {ts} {title!r} にしてください")
    if path.parent.name != it.get("domain") or path.stem != it.get("id"):
        r.err(w, f"置き場所は data/questions/{EXAM}/{it.get('domain')}/{it.get('id')}.json にしてください")
    en = q.get("en") or {}
    opts = en.get("options") or []
    n_plan = len(it.get("correct", [])) + len(it.get("wrong", []))
    if len(opts) != n_plan:
        r.err(w, f"選択肢の数が計画（{n_plan}個）と違います（{len(opts)}個）")
    if len(q.get("answer") or []) != len(it.get("correct", [])):
        r.err(w, "正解の数が計画と違います")
    for o in opts:
        if not nonempty(o.get("note")):
            r.err(w, f"選択肢 {o.get('id')} に note がありません")
    if not nonempty(en.get("explanation")):
        r.err(w, "explanation が空です")
    if q.get("references") != it.get("references"):
        r.err(w, "references は計画の references をそのまま写してください")
    src = q.get("source") or {}
    if src.get("kind") != "original":
        r.err(w, "source は { \"kind\": \"original\", \"license\": \"MIT\" } にしてください")
    if (q.get("ja") or {}).get("status") is None:
        r.err(w, "ja.status がありません")

    # 作問ガイドの目安（警告）
    stem = en.get("question", "")
    nw = len(words(stem))
    if not STEM_WORDS[0] <= nw <= STEM_WORDS[1]:
        r.warn(w, f"問題文が {nw} 語です（目安は {STEM_WORDS[0]}〜{STEM_WORDS[1]} 語）")
    lens = {o.get("id"): len(words(o.get("text", ""))) for o in opts}
    for oid, n in lens.items():
        if not OPTION_WORDS[0] <= n <= OPTION_WORDS[1]:
            r.warn(w, f"選択肢 {oid} が {n} 語です（目安は {OPTION_WORDS[0]}〜{OPTION_WORDS[1]} 語）")
    if lens and min(lens.values()) > 0 and max(lens.values()) / min(lens.values()) > OPTION_RATIO:
        r.warn(w, f"選択肢の長さの差が大きい（最長 {max(lens.values())} 語、最短 {min(lens.values())} 語）")
    sel = q.get("select")
    if q.get("type") == "multi" and NUMBER_WORDS.get(sel, "") not in stem:
        r.warn(w, f"複数選ぶ問題は、問いの中で数を大文字で示してください（{NUMBER_WORDS.get(sel, sel)}）")
    answer = set(q.get("answer") or [])
    for o in opts:
        kind = "correct" if o.get("id") in answer else "wrong"
        n = len(words(o.get("note", "")))
        if n > NOTE_WORDS[kind]:
            r.warn(w, f"選択肢 {o.get('id')} の note が {n} 語です（{'正解' if kind == 'correct' else '誤り'}は {NOTE_WORDS[kind]} 語まで）")
    n_exp = len(words(en.get("explanation", "")))
    if n_exp > EXPLANATION_WORDS:
        r.warn(w, f"explanation が {n_exp} 語です（{EXPLANATION_WORDS} 語まで）")
    total = n_exp + sum(len(words(o.get("note", ""))) for o in opts)
    limit = FEEDBACK_WORDS + FEEDBACK_PER_EXTRA_OPTION * max(0, len(opts) - 4)
    if total > limit:
        r.warn(w, f"理由と解説の合計が {total} 語です（{limit} 語まで）")
    # ガイドと現行ドキュメントの差の方針（00-exam.md の「5」）
    for field, text in [("question", stem)] + [(f"選択肢 {o.get('id')}", o.get("text", "")) for o in opts]:
        if "allowedTools" in text or "allowed_tools" in text:
            r.warn(w, f"{field} に allowedTools が出ています（G-1.3-b：この切り口は使わない）")
    seq = [stem] + [o.get("text", "") for o in opts] + [o.get("note", "") for o in opts] + [en.get("explanation", "")]
    first = next((t for t in seq if "Task tool" in t), None)
    if first is not None and not TASK_TOOL_FIRST.search(first[:first.index("Task tool") + 80]):
        r.warn(w, "Task ツールの初出に \"Task tool (named `Agent` in current versions of the Agent SDK)\" と書いていません（G-1.3-a）")
    if samples:
        mine = shingles(words(" ".join([stem] + [o.get("text", "") for o in opts])))
        if mine:
            best = max(samples, key=lambda s: len(mine & samples[s]))
            share = len(mine & samples[best]) / len(mine)
            if share > SHINGLE_SHARE:
                r.warn(w, f"公式サンプル {best} と言い回しが重なっています（{SHINGLE}語の並びの {share:.0%}）")
    if q.get("type") == "single" and lens and q.get("answer"):
        a = q["answer"][0]
        return all(lens[a] > n for oid, n in lens.items() if oid != a)
    return None


def check_questions(r: Report, qdir: Path, items: dict[str, tuple[str, dict]], targets: dict,
                    sources: dict[str, tuple[str, str]], samples: dict) -> set[str]:
    written: set[str] = set()
    longest: list[bool] = []
    for path in sorted(qdir.glob("*/*.json")):
        q = load_json(r, path)
        if not isinstance(q, dict):
            continue
        iid = q.get("id")
        if iid not in items:
            r.err(str(path.relative_to(qdir.parent)), f"問題 {iid} は出題計画にありません")
            continue
        written.add(iid)
        sc, it = items[iid]
        res = check_question(r, path, q, sc, it, targets, sources, samples)
        if res is not None:
            longest.append(res)
    if len(longest) >= 12 and sum(longest) / len(longest) > LONGEST_CORRECT_SHARE:
        r.warn("問題", f"正解が最も長い選択肢になっている問題が多い（{sum(longest)}/{len(longest)}問）")
    return written


# ---------------------------------------------------------------- 集計

def summarize(items: dict[str, tuple[str, dict]], written: set[str], targets: dict) -> str:
    lines = ["シナリオ  計画  作問済み  複数選ぶ"]
    by_sc = defaultdict(list)
    for iid, (sc, it) in items.items():
        by_sc[sc].append((iid, it))
    for sc in sorted(by_sc):
        its = by_sc[sc]
        lines.append(f"{sc:<8}  {len(its):>4}  {sum(i in written for i, _ in its):>8}  "
                     f"{sum(it.get('type') == 'multi' for _, it in its):>8}")
    lines.append(f"{'計':<8}  {len(items):>4}  {len(written):>8}  "
                 f"{sum(it.get('type') == 'multi' for _, it in items.values()):>8}   （目標 {targets['total']}問）")
    by_dom = Counter(it.get("domain") for _, it in items.values())
    lines.append("分野: " + "、".join(f"{d} {by_dom[d]}/{n}" for d, n in targets["domains"].items()))
    by_pattern = Counter(it.get("pattern") for _, it in items.values())
    lines.append("型: " + "、".join(f"{p} {by_pattern[p]}/{n}" for p, n in targets.get("patterns", {}).items()))
    by_ts = Counter(it.get("ts") for _, it in items.values())
    done = [f"{ts} {by_ts[ts]}/{info['items']}" for ts, info in targets["task_statements"].items() if by_ts[ts]]
    lines.append("計画のある TS: " + ("、".join(done) if done else "なし"))
    return "\n".join(lines)


def run(root: Path, questions_root: Path, samples_path: Path | None) -> tuple[Report, str]:
    r = Report()
    targets = load_json(r, root / "docs" / "ccar-f" / "plan" / "targets.json")
    exam = load_json(r, root / "data" / "exams" / f"{EXAM}.json")
    if targets is None or exam is None:
        return r, ""
    sources = load_sources(root / "docs" / "ccar-f" / "sources.md")
    if not sources:
        r.err("docs/ccar-f/sources.md", "資料の台帳を読めません")
    scenarios = {s["id"] for s in exam.get("scenarios", [])}
    items = load_plans(r, root / "docs" / "ccar-f" / "plan", scenarios, targets, sources)
    check_counts(r, items, targets)
    samples = load_samples(samples_path)
    if samples_path is not None and not samples:
        r.warn("公式サンプル", f"{samples_path} を読めないので、言い回しの重なりは確かめていません")
    written = check_questions(r, questions_root / EXAM, items, targets, sources, samples)
    return r, summarize(items, written, targets)


# ---------------------------------------------------------------- レビュー：正解を隠して解く

LETTERS = "ABCDEF"
SOLVER_FULL = """# Practice questions

Answer every question below. For each one:

- Read the scenario it belongs to. The exam shows the scenario before its questions.
- Choose the best answer. Choose exactly the number of options the question asks for.
- For every option, give a one-sentence reason why you chose it or did not.
- Say whether any option you did not choose could also be defended as correct, and why.
- Give your confidence in your choice from 1 (guess) to 5 (certain).

Work only from the text below. Do not read files or search for anything.

Reply with a single JSON object, with no other text:

{"Q1": {"choice": ["B"], "confidence": 4, "reasons": {"A": "...", "B": "...", "C": "...", "D": "..."}, "also_defensible": []}}
"""
SOLVER_OPTIONS_ONLY = """# Options without questions

Each block below lists only the answer options of a multiple-choice question; the question itself is hidden.
Guess which option is the correct answer (or which options, if the block says to choose more than one), using only the options themselves.
Explain briefly what made you pick it, and give your confidence from 1 (guess) to 5 (certain).

Work only from the text below. Do not read files or search for anything.

Reply with a single JSON object, with no other text:

{"Q1": {"choice": ["B"], "confidence": 2, "why": "..."}}
"""


def blind(root: Path, questions_root: Path, out_dir: Path, ids: list[str] | None, seed: str) -> list[str]:
    """正解を隠した問題用紙と、採点用の鍵を書き出す。書き出した問題IDを返す。"""
    exam = json.loads((root / "data" / "exams" / f"{EXAM}.json").read_text(encoding="utf-8"))
    scen = {s["id"]: s for s in exam.get("scenarios", [])}
    qs = []
    for path in sorted((questions_root / EXAM).glob("*/*.json")):
        q = json.loads(path.read_text(encoding="utf-8"))
        if ids is None or q.get("id") in ids:
            qs.append(q)
    if ids is not None:
        missing = sorted(set(ids) - {q.get("id") for q in qs})
        if missing:
            raise SystemExit(f"問題が見つかりません: {', '.join(missing)}")
    qs.sort(key=lambda q: (q.get("scenario", ""), q["id"]))
    full, only, key = [SOLVER_FULL], [SOLVER_OPTIONS_ONLY], {}
    current = None
    for n, q in enumerate(qs, 1):
        label = f"Q{n}"  # 問題IDは TS の番号を含み、手がかりになるので用紙には出さない
        opts = list(q["en"]["options"])
        random.Random(f"{seed}:{q['id']}").shuffle(opts)
        letters = {LETTERS[i]: o["id"] for i, o in enumerate(opts)}
        key[label] = {"id": q["id"], "letters": letters, "answer": sorted(l for l, oid in letters.items() if oid in q["answer"]),
                        "select": q["select"]}
        sc = scen.get(q.get("scenario"))
        if sc and q.get("scenario") != current:
            current = q.get("scenario")
            full.append(f"## Scenario: {sc['name']['en']}\n\n{sc['description']['en']}\n")
        lines = "\n".join(f"{LETTERS[i]}. {o['text']}" for i, o in enumerate(opts))
        full.append(f"### {label}\n\n{q['en']['question']}\n\n{lines}\n")
        how_many = "Choose one option." if q["select"] == 1 else f"Choose {q['select']} options."
        only.append(f"### {label}\n\n{how_many}\n\n{lines}\n")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "sheet.md").write_text("\n".join(full), encoding="utf-8")
    (out_dir / "options-only.md").write_text("\n".join(only), encoding="utf-8")
    (out_dir / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return [q["id"] for q in qs]


def grade(out_dir: Path) -> list[str]:
    """answers.json（{"full": {"Q1": ...}, "options_only": {"Q1": ...}}）を鍵と照らし、問題ごとの結果を行にして返す。"""
    key = json.loads((out_dir / "key.json").read_text(encoding="utf-8"))
    ans = json.loads((out_dir / "answers.json").read_text(encoding="utf-8"))
    rows = ["番号  問題ID              正解   解答   確信度  他の候補  選択肢だけ（確信度）"]
    for label, k in key.items():
        iid = k["id"]
        f = ans.get("full", {}).get(label, {})
        o = ans.get("options_only", {}).get(label, {})
        choice, ochoice = sorted(f.get("choice", [])), sorted(o.get("choice", []))
        mark = "○" if choice == k["answer"] else "×"
        omark = "当たり" if ochoice == k["answer"] else "外れ" if ochoice else "-"
        others = ",".join(f.get("also_defensible", [])) or "-"
        rows.append(f"{label:<4}  {iid:<18}  {''.join(k['answer']):<5}  {mark} {''.join(choice) or '-':<3}  "
                    f"{f.get('confidence', '-')!s:<6}  {others:<8}  {omark}（{o.get('confidence', '-')}）")
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="CCAR-F の出題計画と自作の問題を確かめる")
    ap.add_argument("--root", type=Path, default=ROOT, help="リポジトリのフォルダ（既定: このリポジトリ）")
    ap.add_argument("--questions", type=Path, default=None, help="問題フォルダ（既定: <root>/data/questions）")
    ap.add_argument("--samples", type=Path, default=None,
                    help="試験ガイドのテキスト（既定: <root>/.cache/ccar-f/sources/S01.txt）")
    ap.add_argument("-q", "--quiet", action="store_true", help="警告を表示しない")
    ap.add_argument("--blind", type=Path, metavar="DIR", help="正解を隠した問題用紙と鍵を DIR に書き出す（レビュー用）")
    ap.add_argument("--ids", help="--blind で使う問題ID（カンマ区切り。既定: すべて）")
    ap.add_argument("--seed", default="ccar-f", help="--blind で選択肢を並べ替えるときの種")
    ap.add_argument("--grade", type=Path, metavar="DIR", help="DIR の answers.json を key.json と照らして採点する")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    qroot = (args.questions or root / "data" / "questions").resolve()
    if args.blind:
        ids = [i.strip() for i in args.ids.split(",")] if args.ids else None
        done = blind(root, qroot, args.blind, ids, args.seed)
        print(f"{len(done)}問の問題用紙を {args.blind} に書き出しました（sheet.md、options-only.md、key.json）")
        return 0
    if args.grade:
        print("\n".join(grade(args.grade)))
        return 0
    samples = args.samples or root / ".cache" / "ccar-f" / "sources" / "S01.txt"
    r, summary = run(root, qroot, samples)
    for e in r.errors:
        print(f"エラー  {e}")
    if not args.quiet:
        for w in r.warnings:
            print(f"警告    {w}")
    if summary:
        print(summary)
    print(f"エラー {len(r.errors)} 件、警告 {len(r.warnings)} 件")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
