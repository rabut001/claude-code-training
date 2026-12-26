#!/usr/bin/env python3
"""自作の問題の出題計画と問題を確かめ、進み具合を集計する。

試験は --exam で選ぶ。試験ごとの違い（状況の軸、形式、問い方、語数の目安など）は docs/<試験ID>/exam.json から読む
（tools/exam_config.py。exam.json がない試験はエラー）。計画の状況の軸は、CCAR-F がシナリオ（scenario）、
CCDV-F 2612 と CCAR-P 2612 が現場（setting）と材料（material）。tools/validate.py が問題ファイルの形を確かめるのに対して、
こちらは「計画どおりか」「作問ガイドの目安に合うか」を確かめる。名前に ccar_f とあるのは、最初の試験で作ったなごり。

使い方（開発用コンテナ経由）:
    ./dev py tools/check_ccar_f.py --exam <試験ID>   # docs/<試験ID>/plan/ と data/questions/<試験ID>/
    ./dev py tools/check_ccar_f.py --exam <試験ID> --questions tests/fixtures/questions

量産（docs/ccar-f/batches.md）で使う機能:
    ./dev author-status <試験ID>                    # exam.json の questions_ref のブランチの問題を取り出して --status を実行する
    ./dev py tools/check_ccar_f.py --exam <試験ID> --questions <問題フォルダ> --status
        TS ごとの進み具合（計画・作問・判定）と、次にやることを表示する。
        判定は docs/ccar-f/review/verdicts.json から読み、レビューしたときの問題の sha256 と
        今の問題を比べて、直したか・合格のあとで変わったかを見分ける。sha256 は、レビューの
        対象ではない ja（和訳）と supplement（補足）を除いて計算する（review_sha256）

レビュー（docs/ccar-f/review/README.md）で使う機能:
    ./dev py tools/check_ccar_f.py --exam ccar-f --questions <問題フォルダ> --blind .cache/ccar-f/review/<バッチ> [--ids <ID>,...]
        正解を隠した問題用紙（sheet.md、options-only.md）と、採点用の鍵（key.json）を作る
    ./dev py tools/check_ccar_f.py --grade .cache/ccar-f/review/<バッチ>
        解答（answers.json）を鍵と照らして採点する
    ./dev py tools/check_ccar_f.py --exam ccar-p-2612 --questions <問題フォルダ> --realism .cache/<試験ID>/review/<名前> [--ids <ID>,...]
        現場の確認役の用紙（realism.md）と鍵（key.json）を作る（docs/ccar-p-2612/review/README.md の「4」）
    ./dev py tools/check_ccar_f.py --exam ccar-p-2612 --realism-record .cache/<試験ID>/review/<名前>
        確認役の返事（realism-answers.json）を docs/<試験ID>/review/realism.json に記録する
    ./dev py tools/check_ccar_f.py --exam ccar-p-2612 --questions <問題フォルダ> --user-check-html <出力.html> --ja <和訳.json> [--ids <ID>,...]
        作風の確認（user: pending）の問題を、英文と確認用の和訳を並べたページにする

エラーが1つでもあれば終了コード 1 を返す。標準ライブラリだけで動く。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from author_task import open_tasks  # noqa: E402
from exam_config import DROPDOWN_ASKS, TRAPS, YES_NO_ASKS, Exam, load_exam, require_exam  # noqa: E402
from validate import GAP_ID_RE, unfilled  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


AXIS_LABELS = {"scenario": "シナリオ", "setting": "現場", "material": "材料"}
TS_RE = re.compile(r"^[0-9]\.[0-9]$")
SOURCE_ROW_RE = re.compile(r"^\|\s*(S[0-9]{2,3})\s*\|\s*(.+?)\s*\|\s*(https://\S+?)\s*\|")
# 問題の型（作問ガイドの「3-1」）。配分の目安は plan/targets.json の patterns
PATTERNS = ("direct", "symptom", "tradeoff", "knowledge")
KINDS = {"judgment", "knowledge"}
ITEM_KEYS = {"id", "domain", "ts", "type", "select", "difficulty", "pattern", "ask", "situation", "tests",
             "correct", "wrong", "choices", "rows", "references", "avoid"}
ITEM_REQUIRED = ITEM_KEYS - {"avoid", "correct", "wrong", "choices", "rows"}  # 型ごとの項目は TYPE_KEYS
# plan_format 2（CCDV-P から）の計画で増える項目。show と gaps は、要る問題だけに書く
ITEM_KEYS_2 = {"keep", "withhold", "question", "show", "gaps"}
ITEM_REQUIRED_2 = {"keep", "withhold", "question", "avoid"}
CARRIED = "carried_from"  # 部分更新で、旧版から形を変えずに写した計画の印（値は旧版の問題ID。tools/author_carry.py が書く）
GAP_KEYS = {"id", "handling"}
GAP_HANDLINGS = ("compatible", "guide")  # 両立した、試験ガイドに沿った
TYPE_KEYS = {"single": {"correct", "wrong"}, "multi": {"correct", "wrong"}, "dropdown": {"choices", "rows"}}
# ドロップダウンの問題（CCAR-P 2612 の作問ガイドの「4-6」、docs/data-format.md の「2-5」）
YES_NO_CHOICES = [{"id": "yes", "text": "Yes"}, {"id": "no", "text": "No"}]
CHOICE_ID_RE = re.compile(r"^[a-z][a-z0-9-]{1,23}$")
ROW_KEYS = {"point", "answer", "why", "kind", "trap", "basis"}
ROW_REQUIRED = ROW_KEYS - {"trap"}
ROWS = (4, 6)              # 行の数
CHOICES = (3, 4)           # 選択の形の答えの数
CHOICE_WORDS = 4           # 答えの名前の語数の上限（ドロップダウンに出る）
ROW_WORDS = (8, 20)        # 行の語数の目安（警告だけ）
# 最後の指示の文に、基準や条件を入れない（条件は問題文の前半に要件の文として書く。作問ガイドの「4-6」）
INSTRUCTION_CONDITION = re.compile(r"\b(without|while|so that|in order to|to stop|to keep|to prevent|to avoid)\b", re.I)
ROW_RATIO = 2.0            # 1問の中の行の長さの差の上限（警告だけ）
ROW_NOTE_WORDS = 20        # 行の note の語数の上限
ROW_FEEDBACK = (15, 30)    # 理由と解説の合計の上限：行の数 × 15 ＋ 30（目安は 行の数 × 15 ＋ 20）
PLAN_FILE_KEYS = {"verified"}                   # 1問ずつのファイルにだけある項目（と状況の軸。check_item の前に外す）
SETTING_PER_TS = 2       # 1つの TS で同じ現場を使う問題の数の上限（CCDV-F 2612）
SETTING_SHARE = 0.15     # 計画全体で1つの現場が占める割合の上限（40問以上で確かめる）
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CORRECT_KEYS = {"point", "basis"}
WRONG_KEYS = {"point", "why_wrong", "kind", "trap", "basis"}
WRONG_REQUIRED = WRONG_KEYS - {"trap"}
NUMBER_WORDS = {2: "TWO", 3: "THREE", 4: "FOUR"}

# 作問ガイドの目安（警告だけ。問題文と選択肢の語数は試験ごと：exam.json の words）
OPTION_RATIO = 1.5
NOTE_WORDS = {"correct": 25, "wrong": 20}   # 理由（note）の語数の上限
EXPLANATION_WORDS = 30                      # 解説の語数の上限
FEEDBACK_WORDS = 110                        # 4択の問題の理由と解説の合計の上限（目安は 80〜100語）
FEEDBACK_PER_EXTRA_OPTION = 15              # 選択肢が5つ以上のとき、1つにつき足す語数
LONGEST_CORRECT_SHARE = 1 / 3  # 正解が最も長い選択肢になっている割合の上限（12問以上で確かめる）
SHINGLE = 6                      # 公式サンプルとの重なりを見る語の並びの長さ
SHINGLE_SHARE = 0.08             # 問題の語の並びのうち、サンプルと同じものの割合の上限

# plan_format 2 の試験だけの警告。過去の3試験（540問）で何件出るかを数えて決めた
# （docs/tasks/claude-005-authoring-process/stage5-2.md の「4」）
SITUATION_RATIO = 1.3            # situation の語数の上限（問題文の上限の何倍か。plan.md の「2」の6）
PLAN_OVERLAP = 3                 # 計画の文が、例や公式サンプルと同じ語の並び（SHINGLE 語）をいくつ持ったら知らせるか
SAME_OPENING = (3, 3)            # 選択肢の先頭の（語数, 同じ書き出しの選択肢の数）
REASON_RE = re.compile(r"\bbecause\b|, so\b", re.I)
SO_CAN_RE = re.compile(r", so (?!that\b)[^,.;]*\bcan\b", re.I)
ALL_NONE_RE = re.compile(r"\b(?:all|none|neither|both) of the (?:above|other)\b|\bboth [A-F] and [A-F]\b", re.I)
CODE_RE = re.compile(r"`([^`]+)`")
AVOID_WRONG_RE = re.compile(r"\bwrong (?:option|answer|row|[0-9])(?!s)", re.I)

# レビューの判定（docs/ccar-f/review/verdicts.json）
VERDICTS = {"pass", "fix", "drop"}
USER_CHECKS = {"pending", "ok", "ng"}
VERDICT_KEYS = {"verdict", "round", "sha256", "batch", "user", "note", "doc_gaps"}  # doc_gaps：見た「注意」の {差のID: sha256}
VERDICT_REQUIRED = {"verdict", "round", "batch"}
# 問題ごとの状態（--status）。表の列の順
STATES = ("planned", "unreviewed", "fixing", "rereview", "passed")
STATE_LABELS = {"planned": "未作問", "unreviewed": "未レビュー", "fixing": "直す待ち",
                "rereview": "再レビュー", "passed": "合格"}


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
    m = re.search(r"(?:^|\n)[0-9]+\. Sample Questions", text)
    if m is None:
        return {}
    text = text[m.start():].split("Answer key and rationale")[0]
    # CCAR-F のガイドは "Question 1:"、CCDV-F のガイド（v1.1）は "Sample 1 · Domain 2 — ..." で始まる
    parts = re.split(r"\n(?:Question ([0-9]+):|Sample ([0-9]+) ·)", text)[1:]
    out = {}
    for i in range(0, len(parts) - 2, 3):
        body = parts[i + 2].split("Correct Answer:")[0]
        out[f"Q{parts[i] or parts[i + 1]}"] = shingles(words(body))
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
            r.err(where, f"basis の {b} が資料の台帳（sources.md）にありません")


def check_item(r: Report, where: str, it: dict, scenario: str | None, targets: dict,
               sources: dict[str, tuple[str, str]], exam: Exam) -> None:
    if not isinstance(it, dict):
        r.err(where, "計画の1問はオブジェクトにしてください")
        return
    typ = it.get("type")
    v2 = exam.plan_format == 2
    carried = v2 and CARRIED in it  # 旧版の形のままなので、2で増えた項目はなくてよい（書いてあれば、形は確かめる）
    for k in sorted((ITEM_REQUIRED | TYPE_KEYS.get(typ, set()) | (ITEM_REQUIRED_2 if v2 and not carried else set())) - it.keys()):
        r.err(where, f"{k} がありません")
    if carried and not nonempty(it[CARRIED]):
        r.err(where, f"{CARRIED} は旧版の問題ID にしてください")
    for k in sorted(it.keys() - ITEM_KEYS - (ITEM_KEYS_2 | {CARRIED} if v2 else set())):
        r.err(where, f"知らない項目 {k} があります")
    for k in sorted((it.keys() & (ITEM_KEYS - ITEM_REQUIRED - {"avoid"})) - TYPE_KEYS.get(typ, set())):
        r.err(where, f"{k} は {typ} の問題には書きません")
    iid, ts, dom = it.get("id"), it.get("ts"), it.get("domain")
    m = exam.id_re.match(iid) if isinstance(iid, str) else None
    if not m:
        r.err(where, f"id は {exam.prefix}-og-<TS>-<3桁の連番> にしてください（例: {exam.prefix}-og-1.2-001）")
    elif f"{m.group(1)}.{m.group(2)}" != ts:
        r.err(where, f"id の TS と ts（{ts}）が違います")
    tsinfo = targets["task_statements"].get(ts) if isinstance(ts, str) else None
    if tsinfo is None:
        r.err(where, f"ts {ts!r} は試験ガイドの Task Statement ではありません（plan/targets.json）")
    else:
        if dom != f"d{ts[0]}":
            r.err(where, f"domain は d{ts[0]} にしてください（TS {ts} の分野）")
        if "scenarios" in tsinfo and scenario not in tsinfo["scenarios"]:
            r.err(where, f"TS {ts} はシナリオ {scenario} に置けません（置けるのは {', '.join(tsinfo['scenarios'])}）")
    sel = it.get("select")
    correct, wrong = it.get("correct"), it.get("wrong")
    if typ not in exam.types:
        r.err(where, f"type は {' か '.join(exam.types)} にしてください（この試験の作問ガイド）")
    if it.get("difficulty") not in (1, 2, 3):
        r.err(where, "difficulty は 1・2・3 のどれかにしてください")
    pattern = it.get("pattern")
    if pattern not in PATTERNS:
        r.err(where, f"pattern は {', '.join(PATTERNS)} のどれかにしてください")
    ask = it.get("ask")
    if ask not in exam.asks:
        r.err(where, f"ask は {', '.join(sorted(exam.asks))} のどれかにしてください")
    elif (ask == "select-n") != (typ == "multi"):
        r.err(where, "複数選ぶ問題（multi）の ask は select-n、1つ選ぶ問題では select-n 以外にしてください")
    elif (ask in DROPDOWN_ASKS) != (typ == "dropdown"):
        r.err(where, f"ドロップダウンの問題の ask は {', '.join(sorted(DROPDOWN_ASKS))} のどれか、ほかの問題ではそれ以外にしてください")
    for k in ("situation", "tests"):
        if k in it and not nonempty(it[k]):
            r.err(where, f"{k} が空です")
    if v2:
        check_item_v2(r, where, it, targets)
    if typ == "dropdown":
        check_dropdown_item(r, where, it, sources, exam)
        check_item_tail(r, where, it, sources)
        return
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
        if "trap" in x:
            check_trap(r, w, x["trap"], exam)
        check_basis(r, w, x.get("basis", []), sources, required=x.get("kind") == "knowledge")
    check_item_tail(r, where, it, sources)


def check_item_tail(r: Report, where: str, it: dict, sources: dict[str, tuple[str, str]]) -> None:
    if "references" in it:
        check_references(r, where, it["references"], sources)
    avoid = it.get("avoid", [])
    if not isinstance(avoid, list) or not all(nonempty(a) for a in avoid):
        r.err(where, "avoid は空でない文字列の配列にしてください")


def check_item_v2(r: Report, where: str, it: dict, targets: dict) -> None:
    """plan_format 2 で増えた項目（docs/tasks/claude-005-authoring-process/approval-3-2.md の「4-1」）。"""
    def texts(v) -> bool:
        return isinstance(v, list) and all(nonempty(x) for x in v)
    if "keep" in it and not (texts(it["keep"]) and it["keep"]):
        r.err(where, "keep は1つ以上の、空でない文字列の配列にしてください")
    if "withhold" in it and not texts(it["withhold"]):
        r.err(where, "withhold は空でない文字列の配列にしてください（なければ []）")
    if "question" in it and not nonempty(it["question"]):
        r.err(where, "question が空です")
    if "show" in it and not (texts(it["show"]) and it["show"]):
        r.err(where, "show は1つ以上の、空でない文字列の配列にしてください（見せる引用がなければ、項目ごと書かない）")
    if it.get("avoid") == []:
        r.err(where, "avoid は1つ以上書いてください（どの事実がどの誤りを退けるか）")
    if "gaps" not in it:
        return
    gaps = it["gaps"]
    if not isinstance(gaps, list) or not gaps:
        r.err(where, "gaps は1つ以上の要素を持つ配列にしてください（関わる差がなければ、項目ごと書かない）")
        return
    seen = set()
    for i, g in enumerate(gaps):
        w = f"{where} gaps[{i}]"
        if not isinstance(g, dict) or set(g) != GAP_KEYS:
            r.err(w, "{ \"id\", \"handling\" } にしてください")
            continue
        m = GAP_ID_RE.match(g["id"]) if isinstance(g["id"], str) else None
        if not m:
            r.err(w, f"id {g['id']!r} は G-<スキルの番号>-<英小文字1字> にしてください（例: G-2.1-a）")
        elif m.group(1) not in targets["task_statements"]:
            r.err(w, f"id {g['id']} のスキル {m.group(1)} が plan/targets.json にありません")
        elif g["id"] in seen:
            r.err(w, f"id {g['id']} が重複しています")
        else:
            seen.add(g["id"])
        if g["handling"] not in GAP_HANDLINGS:
            r.err(w, f"handling は {' か '.join(GAP_HANDLINGS)} にしてください")


def check_trap(r: Report, w: str, trap, exam: Exam) -> None:
    if trap not in TRAPS:
        r.err(w, f"trap {trap!r} は作問ガイドの「{'7' if exam.plan_format == 2 else '5'}」の一覧にありません")
    elif trap in exam.banned_traps:
        r.warn(w, f"この試験では、誤りの手口 {trap} を使いません（exam.json の banned_traps）")


def check_dropdown_item(r: Report, where: str, it: dict, sources: dict[str, tuple[str, str]], exam: Exam) -> None:
    """ドロップダウンの問題の計画（choices と rows。CCAR-P 2612 の作問ガイドの「4-6」）。"""
    ask, choices, rows = it.get("ask"), it.get("choices"), it.get("rows")
    yes_no = ask in YES_NO_ASKS
    ids: list[str] = []
    if not isinstance(choices, list) or not all(isinstance(c, dict) and set(c) == {"id", "text"} for c in choices):
        r.err(where, "choices は { \"id\", \"text\" } の配列にしてください")
    elif yes_no:
        if choices != YES_NO_CHOICES:
            r.err(where, "YES/NO の問題の choices は [{\"id\": \"yes\", \"text\": \"Yes\"}, {\"id\": \"no\", \"text\": \"No\"}] にしてください")
        ids = ["yes", "no"]
    else:
        ids = [c["id"] for c in choices]
        if not CHOICES[0] <= len(choices) <= CHOICES[1]:
            r.err(where, f"選択の形の choices は{CHOICES[0]}〜{CHOICES[1]}個にしてください（いまは {len(choices)} 個）")
        if len(set(ids)) != len(ids):
            r.err(where, "choices の id が重複しています")
        for c in choices:
            if not isinstance(c["id"], str) or not CHOICE_ID_RE.match(c["id"]) or c["id"] in ("yes", "no"):
                r.err(where, f"choices の id {c['id']!r} は、英小文字で始まる2〜24文字の名前（yes・no 以外）にしてください")
            if not nonempty(c["text"]):
                r.err(where, f"choices の {c['id']} の text が空です")
            elif len(words(c["text"])) > CHOICE_WORDS:
                r.warn(where, f"choices の {c['id']} の text が長い（{len(words(c['text']))} 語。ドロップダウンに出すので {CHOICE_WORDS} 語まで）")
    if not isinstance(rows, list) or not rows:
        r.err(where, "rows は1つ以上の要素を持つ配列にしてください")
        return
    if not ROWS[0] <= len(rows) <= ROWS[1]:
        r.err(where, f"行は{ROWS[0]}〜{ROWS[1]}個にしてください（いまは {len(rows)} 個）")
    if it.get("select") != len(rows):
        r.err(where, f"ドロップダウンの問題は select を行の数（{len(rows)}）にしてください")
    answers = []
    for i, x in enumerate(rows):
        w = f"{where} rows[{i}]"
        if not isinstance(x, dict):
            r.err(w, "オブジェクトにしてください")
            continue
        for k in sorted(ROW_REQUIRED - x.keys()):
            r.err(w, f"{k} がありません")
        for k in sorted(x.keys() - ROW_KEYS):
            r.err(w, f"知らない項目 {k} があります")
        for k in ("point", "why"):
            if not nonempty(x.get(k)):
                r.err(w, f"{k} が空です")
        if ids and x.get("answer") not in ids:
            r.err(w, f"answer {x.get('answer')!r} は choices の id（{', '.join(ids)}）ではありません")
        answers.append(x.get("answer"))
        if x.get("kind") not in KINDS:
            r.err(w, "kind は judgment か knowledge にしてください")
        if "trap" in x:
            check_trap(r, w, x["trap"], exam)
        check_basis(r, w, x.get("basis", []), sources, required=True)
    counts = Counter(answers)
    if yes_no:
        if counts["yes"] in (0, len(rows)):
            r.err(where, "YES/NO の問題を、すべて Yes・すべて No にしないでください")
    elif answers:
        if len(counts) < 2:
            r.err(where, "選択の形の問題で、すべての行が同じ答えになっています")
        top, n = counts.most_common(1)[0]
        if n > -(-len(rows) // 2):
            r.warn(where, f"答え {top} に {n} 行が集まっています（行の半分まで）")


def point_texts(it: dict, key: str) -> list[str]:
    """計画の correct・wrong・rows の point（形の崩れたものは除く）。"""
    v = it.get(key)
    return [x["point"] for x in v if isinstance(x, dict) and isinstance(x.get("point"), str)] if isinstance(v, list) else []


def warn_plan_v2(r: Report, where: str, it: dict, exam: Exam, known: dict[str, set]) -> None:
    """plan_format 2 の計画の警告。known は {題名: 語の並び}（公式サンプルと、plan-examples.md の例）。"""
    situation = it.get("situation") if isinstance(it.get("situation"), str) else ""
    guide, limit = ((exam.dropdown_stem_words, exam.dropdown_stem_max) if it.get("type") == "dropdown"
                    else (exam.stem_words, exam.stem_max))
    if guide:
        top = int((limit or guide[1]) * SITUATION_RATIO)
        n = len(words(situation))
        if n > top:
            r.warn(where, f"situation が {n} 語です（{top} 語まで。問題文の上限の約{SITUATION_RATIO}倍）。筋を簡単にしてください")
    correct, wrong = point_texts(it, "correct"), point_texts(it, "wrong")
    avoid = " ".join(a for a in it.get("avoid") or [] if isinstance(a, str)) if isinstance(it.get("avoid"), list) else ""
    noted = len(AVOID_WRONG_RE.findall(avoid))
    if noted < len(wrong):
        r.warn(where, f"avoid に、誤りごとの行（\"Wrong option (…): ruled out by …\"）が足りません（誤り {len(wrong)}、行 {noted}）")
    if any(map(REASON_RE.search, correct)) and not any(map(REASON_RE.search, wrong)):
        r.warn(where, "正解の point だけに理由（because、\", so\"）があります。理由は why_wrong か tests に書いてください")
    question = it.get("question") if isinstance(it.get("question"), str) else ""
    mine = shingles(words(" ".join([situation, question, *correct, *wrong, *point_texts(it, "rows")])))
    for name, theirs in known.items():
        if len(mine & theirs) >= PLAN_OVERLAP:
            r.warn(where, f"{name} と言い回しが重なっています（例: \"{' '.join(min(mine & theirs))}\"）")


def load_plan_examples(root: Path) -> dict[str, set]:
    """計画の例（docs/authoring/plan-examples.md）の、例ごとの語の並び。"""
    path = root / "docs" / "authoring" / "plan-examples.md"
    if not path.is_file():
        return {}
    parts = re.split(r"^## (例[0-9]+)", path.read_text(encoding="utf-8"), flags=re.M)[1:]
    return {f"計画の{parts[i]}（plan-examples.md）": shingles(words(" ".join(re.findall(r"^```json$(.*?)^```$", parts[i + 1], re.S | re.M))))
            for i in range(0, len(parts) - 1, 2)}


def load_plans(r: Report, plan_dir: Path, choices: dict[str, set[str]], targets: dict,
               sources: dict[str, tuple[str, str]], exam: Exam) -> dict[str, tuple[str, dict]]:
    """計画をすべて読み、{問題ID: (最初の軸の値, 計画の1問)} を返す。計画は plan/<分野>/<問題ID>.json に1問ずつ置く。

    choices は {軸: 使ってよい値}（CCAR-F は試験ファイルのシナリオ、CCDV-F 2612 は targets.json の settings と materials）。
    """
    items: dict[str, tuple[str, dict]] = {}
    for path in sorted(plan_dir.glob("s*.json")):
        r.err(path.name, "計画は plan/<分野>/<問題ID>.json に1問ずつ置いてください（シナリオごとのファイルは使いません）")
    for path in sorted(plan_dir.glob("*/*.json")):
        where = f"{path.parent.name}/{path.name}"
        it = load_json(r, path)
        if it is None:
            continue
        if not isinstance(it, dict):
            r.err(where, "計画の1問はオブジェクトにしてください")
            continue
        iid, sc = it.get("id"), it.get(exam.axes[0])
        if iid != path.stem:
            r.err(where, f"id はファイル名と同じ {path.stem!r} にしてください")
        if it.get("domain") != path.parent.name:
            r.err(where, f"domain はフォルダ名と同じ {path.parent.name!r} にしてください")
        if not isinstance(it.get("verified"), str) or not DATE_RE.match(it["verified"]):
            r.err(where, "verified は YYYY-MM-DD の日付にしてください")
        bad = False
        for axis in exam.axes:
            if it.get(axis) not in choices[axis]:
                where_from = "試験ファイルのシナリオ" if axis == "scenario" else f"plan/targets.json の {axis}s の値"
                r.err(where, f"{axis} {it.get(axis)!r} は{where_from}ではありません")
                bad = True
        if bad:
            continue
        drop = PLAN_FILE_KEYS | set(exam.axes)
        check_item(r, where, {k: v for k, v in it.items() if k not in drop}, sc, targets, sources, exam)
        if isinstance(iid, str):
            if iid in items:
                r.err(where, "id が重複しています（ほかの分野のフォルダにもあります）")
            else:
                items[iid] = (sc, it)
    return items


def check_allocation(r: Report, targets: dict) -> None:
    """TS ごとのシナリオへの配分（targets.json の allocation）が、置けるシナリオと問題数に合うか。"""
    for ts, info in targets["task_statements"].items():
        alloc = info.get("allocation")
        if alloc is None:
            continue
        where = f"targets.json {ts}"
        if not isinstance(alloc, dict) or not all(isinstance(n, int) and n > 0 for n in alloc.values()):
            r.err(where, "allocation は {シナリオ: 問題数（1以上）} にしてください")
            continue
        for sc in sorted(set(alloc) - set(info["scenarios"])):
            r.err(where, f"allocation の {sc} は、この TS を置けるシナリオではありません")
        if sum(alloc.values()) != info["items"]:
            r.err(where, f"allocation の合計（{sum(alloc.values())}）が問題数（{info['items']}）と違います")


def check_counts(r: Report, items: dict[str, tuple[str, dict]], targets: dict, exam: Exam,
                 dropped: set[str] = frozenset()) -> None:
    by_ts = Counter(it.get("ts") for _, it in items.values())
    by_ts_sc = Counter((it.get("ts"), sc) for sc, it in items.values())
    for ts, info in targets["task_statements"].items():
        if by_ts[ts] > info["items"]:
            r.err("計画", f"TS {ts} の問題が目標（{info['items']}問）より多い（{by_ts[ts]}問）")
        for sc, n in (info.get("allocation") or {}).items():
            if by_ts_sc[(ts, sc)] > n:
                r.err("計画", f"TS {ts} の {sc} の問題が配分（{n}問）より多い（{by_ts_sc[(ts, sc)]}問）")
    check_dropdown_counts(r, items, targets)
    by_pattern = Counter(it.get("pattern") for _, it in items.values())
    for pat, n in targets.get("patterns", {}).items():
        if by_pattern[pat] > n:
            r.warn("計画", f"型 {pat} の問題が目安（{n}問）より多い（{by_pattern[pat]}問）。ほかの型が足りなくなります")
    seqs = defaultdict(list)
    for iid in set(items) | set(dropped):  # 捨てた問題の ID は使い回さないので、連番に含める
        m = exam.id_re.match(iid)
        if m:
            seqs[f"{m.group(1)}.{m.group(2)}"].append(int(m.group(3)))
    for ts, ns in seqs.items():
        if sorted(ns) != list(range(1, len(ns) + 1)):
            r.warn("計画", f"TS {ts} の連番が 001 から続いていません（{', '.join(f'{n:03d}' for n in sorted(ns))}）")


def dropdown_form(it: dict) -> str:
    return "yes-no" if it.get("ask") in YES_NO_ASKS else str(it.get("ask"))


def check_dropdown_counts(r: Report, items: dict[str, tuple[str, dict]], targets: dict) -> None:
    """ドロップダウンの問題の数（targets.json の dropdown）と、YES/NO の Yes の数の偏り。"""
    dd = [it for _, it in items.values() if it.get("type") == "dropdown"]
    t = targets.get("dropdown")
    if not dd and not t:
        return
    if not isinstance(t, dict):
        r.err("plan/targets.json", "ドロップダウンの問題があるので、dropdown（total、six_rows_max、forms）を書いてください")
        return
    if len(dd) > t.get("total", 0):
        r.warn("計画", f"ドロップダウンの問題が目安（{t.get('total')}問）より多い（{len(dd)}問）")
    six = sum(1 for it in dd if isinstance(it.get("rows"), list) and len(it["rows"]) == 6)
    if six > t.get("six_rows_max", 0):
        r.err("計画", f"6行のドロップダウンの問題は {t.get('six_rows_max')} 問までです（いま {six} 問）")
    by_form = Counter(dropdown_form(it) for it in dd)
    for form, n in (t.get("forms") or {}).items():
        if by_form[form] > n:
            r.warn("計画", f"ドロップダウンの {form} の問題が目安（{n}問）より多い（{by_form[form]}問）")
    yes_counts = Counter(sum(1 for x in it["rows"] if isinstance(x, dict) and x.get("answer") == "yes")
                         for it in dd if dropdown_form(it) == "yes-no" and isinstance(it.get("rows"), list))
    n_yn = sum(yes_counts.values())
    if n_yn >= 4:
        k, n = yes_counts.most_common(1)[0]
        if n > n_yn / 2:
            r.warn("計画", f"YES/NO の問題の Yes の数が {k} に偏っています（{n}/{n_yn}問）")


def check_spread(r: Report, items: dict[str, tuple[str, dict]], targets: dict) -> None:
    """現場と材料が偏っていないか（CCDV-F 2612。roadmap の「3」）。"""
    by_ts: dict[str, dict[str, Counter]] = defaultdict(lambda: {"setting": Counter(), "material": Counter()})
    for _, it in items.values():
        for axis in ("setting", "material"):
            by_ts[it.get("ts")][axis][it.get(axis)] += 1
    for ts, info in targets["task_statements"].items():
        c = by_ts.get(ts)
        if c is None:
            continue
        for v, n in sorted(c["setting"].items()):
            if n > SETTING_PER_TS:
                r.warn("計画", f"TS {ts} で現場 {v} を {n} 問に使っています（{SETTING_PER_TS}問まで）")
        limit = max(2, -(-info["items"] // 3))
        for v, n in sorted(c["material"].items()):
            if n > limit:
                r.warn("計画", f"TS {ts} で材料 {v} を {n} 問に使っています（{limit}問まで）")
    total = len(items)
    if total >= 40:
        for v, n in sorted(Counter(it.get("setting") for _, it in items.values()).items()):
            if n > SETTING_SHARE * total:
                r.warn("計画", f"現場 {v} が {n}/{total} 問です（{SETTING_SHARE:.0%} まで）")


# ---------------------------------------------------------------- 問題

def check_question(r: Report, path: Path, q: dict, sc: str, it: dict, targets: dict,
                   sources: dict[str, tuple[str, str]], samples: dict, exam: Exam) -> bool | None:
    """計画と問題を突き合わせる。1つ選ぶ問題では「正解が最も長い選択肢か」を返す。"""
    w = q.get("id", path.name)
    ts = it.get("ts")
    title = targets["task_statements"].get(ts, {}).get("title")
    for k in ("domain", "type", "select", "difficulty"):
        if q.get(k) != it.get(k):
            r.err(w, f"{k} が計画（{it.get(k)!r}）と違います（{q.get(k)!r}）")
    if "scenario" in exam.axes and q.get("scenario") != sc:
        r.err(w, f"scenario が計画（{sc}）と違います（{q.get('scenario')!r}）")
    if "scenario" not in exam.axes and "scenario" in q:
        r.err(w, "この試験の問題には scenario を書きません（現場は計画の中だけで使います）")
    if title and q.get("subdomain") != f"{ts} {title}":
        r.err(w, f"subdomain は {ts} {title!r} にしてください")
    if path.parent.name != it.get("domain") or path.stem != it.get("id"):
        r.err(w, f"置き場所は data/questions/{exam.name}/{it.get('domain')}/{it.get('id')}.json にしてください")
    en = q.get("en") or {}
    opts = en.get("options") or []
    if it.get("type") == "dropdown":
        check_dropdown_question(r, w, q, it, samples, exam)
        return None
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
    unknown = [a for a in q.get("answer") or [] if a not in [o.get("id") for o in opts]]
    if unknown:
        r.err(w, f"正解 {', '.join(map(str, unknown))} が選択肢にありません")
    check_question_common(r, w, q, it)
    if exam.plan_format == 2 and CARRIED not in it:
        warn_options_v2(r, w, opts, q.get("answer") or [])

    # 作問ガイドの目安（警告）
    stem = en.get("question", "")
    nw = len(words(stem))
    check_stem_words(r, w, nw, exam.stem_words, exam.stem_max, "目安")
    lens = {o.get("id"): len(words(o.get("text", ""))) for o in opts}
    for oid, n in lens.items():
        if not exam.option_words[0] <= n <= exam.option_words[1]:
            r.warn(w, f"選択肢 {oid} が {n} 語です（目安は {exam.option_words[0]}〜{exam.option_words[1]} 語）")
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
    check_terms(r, w, en, exam)
    check_sample_overlap(r, w, [stem] + [o.get("text", "") for o in opts], samples)
    if q.get("type") == "single" and lens and q.get("answer") and not unknown:
        a = q["answer"][0]
        return all(lens[a] > n for oid, n in lens.items() if oid != a)
    return None


def warn_options_v2(r: Report, w: str, opts: list[dict], answer: list[str]) -> None:
    """選択肢だけで正解が分かる印（plan_format 2 の試験だけの警告。checks.md の ck29・ck30・ck35）。"""
    text = {o.get("id"): o.get("text", "") for o in opts}
    correct, wrong = [t for i, t in text.items() if i in answer], [t for i, t in text.items() if i not in answer]
    n, same = SAME_OPENING
    for head, k in Counter(tuple(words(t)[:n]) for t in text.values()).items():
        if k >= same and len(head) == n:
            r.warn(w, f"選択肢 {k} つの書き出しが同じです（\"{' '.join(head)} …\"）")
    names = sorted({x for t in correct for x in CODE_RE.findall(t)})
    if names and not any(CODE_RE.search(t) for t in wrong):
        r.warn(w, f"識別子（{', '.join(names)}）が正解の選択肢だけにあります")
    if any(map(SO_CAN_RE.search, wrong)) and not any(map(SO_CAN_RE.search, correct)):
        r.warn(w, "誤りの選択肢だけに \", so X can …\" が付いています")
    for i, t in text.items():
        if ALL_NONE_RE.search(t):
            r.warn(w, f"選択肢 {i} が、ほかの選択肢を指しています（All of the above など）。並びが変わるので使えません")


def check_stem_words(r: Report, w: str, n: int, guide: tuple[int, int], limit: int | None, label: str) -> None:
    """問題文の語数。目安を外れたときと、上限（exam.json の stem_max など）を超えたときで、文を分ける。"""
    lo, hi = guide
    if limit is not None and n > limit:
        r.warn(w, f"問題文が {n} 語で、上限の {limit} 語を超えています（{label}は {lo}〜{hi} 語）。"
                  "説明やつながりではなく、答えにも話の理解にも使わない事実を減らしてください")
    elif not lo <= n <= hi:
        r.warn(w, f"問題文が {n} 語です（{label}は {lo}〜{hi} 語{f'、上限は {limit} 語' if limit is not None else ''}）")


def check_terms(r: Report, w: str, en: dict, exam: Exam) -> None:
    """出さない語（banned_terms）と、初めて出す名前の書き方（first_mentions）。ガイドと今の資料の差の扱いなどを、exam.json で決める。"""
    stem = en.get("question", "")
    opts = [o for o in en.get("options") or [] if isinstance(o, dict)]
    for field, text in [("question", stem)] + [(f"選択肢 {o.get('id')}", o.get("text", "")) for o in opts]:
        for term, why in exam.banned_terms:
            # 語の途中は数えない（disallowedTools は allowedTools ではない）。後ろは見ない（複数形なども拾う）
            if re.search(rf"(?<![A-Za-z_]){re.escape(term)}", text):
                r.warn(w, f"{field} に {term} が出ています（{why}）")
    seq = [stem] + [o.get("text", "") for o in opts] + [o.get("note", "") for o in opts] + [en.get("explanation", "")]
    for term, write in exam.first_mentions:
        first = next((t for t in seq if term in t), None)
        if first is not None and not first[max(0, first.index(term) - write.index(term)):].startswith(write):
            r.warn(w, f"{term} の初出に \"{write}\" と書いていません（exam.json の first_mentions）")


def check_question_common(r: Report, w: str, q: dict, it: dict) -> None:
    if q.get("references") != it.get("references"):
        r.err(w, "references は計画の references をそのまま写してください")
    src = q.get("source") or {}
    if src.get("kind") != "original":
        r.err(w, "source は { \"kind\": \"original\", \"license\": \"MIT\" } にしてください")
    if (q.get("ja") or {}).get("status") is None:
        r.err(w, "ja.status がありません")


def check_sample_overlap(r: Report, w: str, texts: list[str], samples: dict) -> None:
    if not samples:
        return
    mine = shingles(words(" ".join(texts)))
    if mine:
        best = max(samples, key=lambda s: len(mine & samples[s]))
        share = len(mine & samples[best]) / len(mine)
        if share > SHINGLE_SHARE:
            r.warn(w, f"公式サンプル {best} と言い回しが重なっています（{SHINGLE}語の並びの {share:.0%}）")


def check_dropdown_question(r: Report, w: str, q: dict, it: dict, samples: dict, exam: Exam) -> None:
    """ドロップダウンの問題を計画と突き合わせる（CCAR-P 2612 の作問ガイドの「4-6」）。"""
    en = q.get("en") or {}
    how, cond = ("6-2", "6-2") if exam.plan_format == 2 else ("4-2", "4-6")  # 作問ガイドの節（共通のガイドと、CCAR-P 2612 のガイド）
    rows = [x for x in it.get("rows") or [] if isinstance(x, dict)]
    opts = [o for o in en.get("options") or [] if isinstance(o, dict)]
    if en.get("choices") != it.get("choices"):
        r.err(w, "en.choices は計画の choices をそのまま写してください")
    if len(opts) != len(rows):
        r.err(w, f"行の数が計画（{len(rows)}行）と違います（{len(opts)}行）")
    want = {chr(ord("a") + i): x.get("answer") for i, x in enumerate(rows)}
    if q.get("answer") != want:
        r.err(w, f"answer は計画の rows の順に {json.dumps(want)} にしてください")
    for o in opts:
        if not nonempty(o.get("note")):
            r.err(w, f"行 {o.get('id')} に note がありません")
    if not nonempty(en.get("explanation")):
        r.err(w, "explanation が空です")
    check_question_common(r, w, q, it)
    check_terms(r, w, en, exam)

    # 作問ガイドの目安（警告）
    stem = en.get("question", "")
    nw = len(words(stem))
    if exam.dropdown_stem_words:  # 型が dropdown でない試験の問題は、計画の確認でエラーになっている
        check_stem_words(r, w, nw, exam.dropdown_stem_words, exam.dropdown_stem_max, "ドロップダウンの問題の目安")
    # 最後の指示の文（作問ガイドの「4-2」の決まった短い文）
    at = stem.rfind("For each")
    instruction = stem[at:] if at >= 0 else ""
    if it.get("ask") in YES_NO_ASKS:
        if not re.search(r"\bselect Yes if\b", instruction) or not re.search(r"\bor No if\b", instruction):
            r.warn(w, f"問題文の最後に \"For each ..., select Yes if ..., or No if ...\" の形で選び方を書いてください（作問ガイドの「{how}」）")
    elif not re.search(r"^For each [^.]*, select (the|who|which)\b", instruction):
        r.warn(w, f"問題文の最後に \"For each ..., select the ... / who ... / which ... .\" の形で選び方を書いてください（作問ガイドの「{how}」）")
    m = INSTRUCTION_CONDITION.search(instruction)
    if m:
        r.warn(w, f"最後の指示の文に条件（{m.group(0)!r}）があります。条件は問題文の前半に要件の文として書いてください（作問ガイドの「{cond}」）")
    lens = {o.get("id"): len(words(o.get("text", ""))) for o in opts}
    for oid, n in lens.items():
        if not ROW_WORDS[0] <= n <= ROW_WORDS[1]:
            r.warn(w, f"行 {oid} が {n} 語です（目安は {ROW_WORDS[0]}〜{ROW_WORDS[1]} 語）")
    if lens and min(lens.values()) > 0 and max(lens.values()) / min(lens.values()) > ROW_RATIO:
        r.warn(w, f"行の長さの差が大きい（最長 {max(lens.values())} 語、最短 {min(lens.values())} 語）")
    answer = q.get("answer") if isinstance(q.get("answer"), dict) else {}
    yes = [lens[i] for i, a in answer.items() if a == "yes" and i in lens]
    no = [lens[i] for i, a in answer.items() if a == "no" and i in lens]
    if yes and no and min(yes) > max(no):
        r.warn(w, "Yes の行がどれも No の行より長い（Yes の行だけが詳しくならないように）")
    for o in opts:
        n = len(words(o.get("note", "")))
        if n > ROW_NOTE_WORDS:
            r.warn(w, f"行 {o.get('id')} の note が {n} 語です（{ROW_NOTE_WORDS} 語まで）")
    n_exp = len(words(en.get("explanation", "")))
    if n_exp > EXPLANATION_WORDS:
        r.warn(w, f"explanation が {n_exp} 語です（{EXPLANATION_WORDS} 語まで）")
    total = n_exp + sum(len(words(o.get("note", ""))) for o in opts)
    limit = ROW_FEEDBACK[0] * len(opts) + ROW_FEEDBACK[1]
    if total > limit:
        r.warn(w, f"理由と解説の合計が {total} 語です（{limit} 語まで）")
    check_sample_overlap(r, w, [stem] + [o.get("text", "") for o in opts], samples)


def check_questions(r: Report, qdir: Path, items: dict[str, tuple[str, dict]], targets: dict,
                    sources: dict[str, tuple[str, str]], samples: dict, exam: Exam) -> dict[str, str]:
    """問題を計画と突き合わせ、{作問済みの問題ID: レビューの対象の sha256} を返す。"""
    written: dict[str, str] = {}
    longest: list[bool] = []
    for path in sorted(qdir.glob("*/*.json")):
        q = load_json(r, path)
        if not isinstance(q, dict):
            continue
        iid = q.get("id")
        if iid not in items:
            r.err(str(path.relative_to(qdir.parent)), f"問題 {iid} は出題計画にありません")
            continue
        written[iid] = review_sha256(q)
        sc, it = items[iid]
        res = check_question(r, path, q, sc, it, targets, sources, samples, exam)
        if res is not None:
            longest.append(res)
    if len(longest) >= 12 and sum(longest) / len(longest) > LONGEST_CORRECT_SHARE:
        r.warn("問題", f"正解が最も長い選択肢になっている問題が多い（{sum(longest)}/{len(longest)}問）")
    return written


# ---------------------------------------------------------------- 差（「注意」）

def gap_dir(questions_root: Path, exam: str) -> Path:
    """「注意」のフォルダ。問題フォルダのとなり（data/questions なら data/doc-gaps）。"""
    return questions_root.parent / "doc-gaps" / exam


def gap_sha256(gap: dict) -> str:
    """「注意」のうち、レビューで見る所（英文と、画面に出す資料）の sha256。和訳と、確かめた日は入れない。"""
    text = json.dumps([gap.get("en"), gap.get("references")], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_doc_gaps(r: Report, questions_root: Path, items: dict[str, tuple[str, dict]],
                   sources: dict[str, tuple[str, str]], exam: Exam) -> dict[str, str]:
    """問題の doc_gaps、計画の gaps（guide）、「注意」のファイルを突き合わせ、{差のID: 英文の sha256} を返す。

    ファイルの形と、使われていないファイルは tools/validate.py が見る。ここでは、計画と資料の台帳に合うかを見る。
    """
    gaps: dict[str, dict] = {}
    for path in sorted(gap_dir(questions_root, exam.name).glob("*.json")):
        g = load_json(r, path)
        if not isinstance(g, dict):
            continue
        gaps[path.stem] = g
        w = f"doc-gaps {path.stem}"
        basis = g.get("basis")
        check_basis(r, w, basis, sources, required=True)
        check_references(r, w, g.get("references"), sources)
        urls = {u for b in basis if b in sources for u in reference_urls({b: sources[b]})} if isinstance(basis, list) else set()
        for ref in g.get("references") if isinstance(g.get("references"), list) else []:
            if isinstance(ref, dict) and urls and ref.get("url") not in urls:
                r.err(w, "references は basis のどれかの資料にしてください")
    for path in sorted((questions_root / exam.name).glob("*/*.json")):
        q = load_json(r, path)
        if not isinstance(q, dict) or q.get("id") not in items:
            continue  # 計画にない問題は check_questions がエラーにする
        plan = items[q["id"]][1].get("gaps")
        want = sorted(str(g.get("id")) for g in plan if isinstance(g, dict) and g.get("handling") == "guide") if isinstance(plan, list) else []
        have = q.get("doc_gaps", [])
        have = sorted(map(str, have)) if isinstance(have, list) else [str(have)]
        if have != want:
            r.err(q["id"], f"doc_gaps（{', '.join(have) or 'なし'}）が、計画の gaps の guide（{', '.join(want) or 'なし'}）と違います")
        for gid in want:
            if gid not in gaps:
                r.err(q["id"], f"「注意」のファイル data/doc-gaps/{exam.name}/{gid}.json がありません")
    return {gid: gap_sha256(g) for gid, g in gaps.items()}


# レビューの対象ではないキー。和訳や用語の補足を足しても、合格した問題が「再レビュー」にならないようにする
NOT_REVIEWED = ("ja", "supplement")


def review_sha256(q: dict) -> str:
    """問題から ja と supplement を除き、キーの順番と空白によらない形にした sha256（verdicts.json の sha256）。"""
    body = {k: v for k, v in q.items() if k not in NOT_REVIEWED}
    text = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- 判定

def load_verdicts(r: Report, path: Path, items: dict[str, tuple[str, dict]], exam: Exam) -> dict[str, dict]:
    """レビューの判定（{問題ID: {verdict, round, sha256, batch, user?, note?}}）を読んで確かめる。"""
    if not path.is_file():
        return {}
    data = load_json(r, path)
    where = "review/verdicts.json"
    if not isinstance(data, dict):
        if data is not None:
            r.err(where, "{問題ID: 判定} のオブジェクトにしてください")
        return {}
    out = {}
    for iid, v in data.items():
        w = f"{where} {iid}"
        if iid.startswith("_"):  # _comment など
            continue
        if not exam.id_re.match(iid) or not isinstance(v, dict):
            r.err(w, "問題ID と、判定のオブジェクトにしてください")
            continue
        for k in sorted(VERDICT_REQUIRED - v.keys()):
            r.err(w, f"{k} がありません")
        for k in sorted(v.keys() - VERDICT_KEYS):
            r.err(w, f"知らない項目 {k} があります")
        verdict = v.get("verdict")
        if verdict not in VERDICTS:
            r.err(w, f"verdict は {', '.join(sorted(VERDICTS))} のどれかにしてください")
        if not isinstance(v.get("round"), int) or v.get("round") < 1:
            r.err(w, "round は1以上の整数にしてください")
        if verdict in ("pass", "fix") and not re.fullmatch(r"[0-9a-f]{64}", str(v.get("sha256", ""))):
            r.err(w, "合格と直すには、レビューした問題の sha256（--sha で表示）を書いてください")
        seen_gaps = v.get("doc_gaps", {})
        if not isinstance(seen_gaps, dict) or not all(
                GAP_ID_RE.match(g) and re.fullmatch(r"[0-9a-f]{64}", str(s)) for g, s in seen_gaps.items()):
            r.err(w, "doc_gaps は、見た「注意」の {差のID: sha256} にしてください（./dev review verdict が書きます）")
        if "user" in v and v["user"] not in USER_CHECKS:
            r.err(w, f"user は {', '.join(sorted(USER_CHECKS))} のどれかにしてください")
        if verdict == "drop" and iid in items:
            r.err(w, "捨てた問題が計画に残っています（計画から外し、新しい連番で作り直してください）")
        if verdict in ("pass", "fix") and iid not in items:
            r.err(w, "計画にない問題の判定です")
        out[iid] = v
    return out


def question_state(iid: str, written: dict[str, str], verdicts: dict[str, dict], gaps: dict[str, str] | None = None) -> str:
    """問題の状態。gaps は、今の「注意」の {差のID: sha256}（レビューのあとで「注意」が変わったかを見る）。"""
    if iid not in written:
        return "planned"
    v = verdicts.get(iid)
    if v is None or v.get("verdict") not in ("pass", "fix"):
        return "unreviewed"
    if v.get("sha256") != written[iid]:
        return "rereview"  # 直したあと、または合格のあとで変わった
    seen = v.get("doc_gaps")
    if isinstance(seen, dict) and any((gaps or {}).get(g) != s for g, s in seen.items()):
        return "rereview"  # 「注意」の英文が変わった
    return "passed" if v["verdict"] == "pass" else "fixing"


def ts_of(iid: str, exam: Exam) -> str:
    m = exam.id_re.match(iid)
    return f"{m.group(1)}.{m.group(2)}" if m else "?"


def short(iid: str, exam: Exam) -> str:
    return iid.removeprefix(f"{exam.prefix}-og-")


def status(items: dict[str, tuple[str, dict]], written: dict[str, str], verdicts: dict[str, dict],
           targets: dict, exam: Exam, realism: dict | None = None, gaps: dict[str, str] | None = None,
           ja: dict[str, str] | None = None, handed: set[str] = frozenset()) -> str:
    """TS ごとの進み具合と、次にやることを表にする。

    ja は {問題ID: ja.status}、handed は和訳に渡していて、まだ戻っていない問題ID（どちらも plan_format 2 の試験で使う）。
    """
    states = {iid: question_state(iid, written, verdicts, gaps) for iid in items}
    dropped = {iid for iid, v in verdicts.items() if v.get("verdict") == "drop" and iid not in items}
    by_ts: dict[str, Counter] = defaultdict(Counter)
    for iid, st in states.items():
        by_ts[ts_of(iid, exam)][st] += 1
    for iid in dropped:
        by_ts[ts_of(iid, exam)]["dropped"] += 1
    head = "TS    目標  計画  " + "  ".join(STATE_LABELS[s] for s in STATES) + "  捨てた"
    lines = [head]
    tot = Counter()
    for ts, info in targets["task_statements"].items():
        c = by_ts.get(ts, Counter())
        planned = sum(c[s] for s in STATES)
        tot["target"] += info["items"]
        tot["plan"] += planned
        tot.update(c)
        if not planned and not c["dropped"]:
            continue
        cells = "  ".join(f"{c[s]:>{len(STATE_LABELS[s]) * 2}}" for s in STATES)
        lines.append(f"{ts:<4}  {info['items']:>4}  {planned:>4}  {cells}  {c['dropped']:>6}")
    cells = "  ".join(f"{tot[s]:>{len(STATE_LABELS[s]) * 2}}" for s in STATES)
    lines.append(f"{'計':<4}  {tot['target']:>4}  {tot['plan']:>4}  {cells}  {tot['dropped']:>6}")

    def ids(state: str) -> list[str]:
        return sorted(short(i, exam) for i, s in states.items() if s == state)

    def fmt(xs: list[str]) -> str:
        return f"{len(xs)}問（{', '.join(xs)}）" if xs else "なし"

    user = sorted(short(i, exam) for i, v in verdicts.items()
                  if v.get("user") == "pending" and states.get(i) == "passed")
    short_ts = [f"{ts} {sum(by_ts.get(ts, Counter())[s] for s in STATES)}/{info['items']}"
                for ts, info in targets["task_statements"].items()
                if sum(by_ts.get(ts, Counter())[s] for s in STATES) < info["items"]]
    if exam.plan_format == 2:  # 英文と直しは Claude、和訳は Codex（docs/authoring/batches.md）
        held = {short(i, exam) for i in handed}
        writing = [
            f"- Claude 英文：{fmt(ids('planned'))}",
            f"- Claude 直し：{fmt([i for i in ids('fixing') if i not in held])}",
            f"- Claude 直し（控え。和訳から戻ってから）：{fmt([i for i in ids('fixing') if i in held])}",
        ]
    else:
        writing = [f"- Codex 作問：{fmt(ids('planned'))}", f"- Codex 直し：{fmt(ids('fixing'))}"]
    lines += [
        "",
        "次にやること",
        *writing,
        f"- Claude レビュー：{fmt(ids('unreviewed'))}",
        f"- Claude 再レビュー：{fmt(ids('rereview'))}",
        f"- Claude 計画：計画が目標に足りない TS {len(short_ts)}個"
        + (f"（{'、'.join(short_ts[:6])}{' …' if len(short_ts) > 6 else ''}）" if short_ts else ""),
        f"- ユーザー 作風の確認：{fmt(user)}",
    ]
    if realism is not None:
        # 現場の確認役（docs/<試験ID>/review/README.md の「4」）。合格した問題を、今の sha256 で見たか
        def seen(i: str) -> dict | None:
            e = realism.get(i)
            return e if isinstance(e, dict) and e.get("sha256") == written.get(i) else None
        # 旧版から写しただけの問題は、旧版の判定を引き継ぐので、現場の確認をやり直さない（docs/authoring/update.md の「5」）
        todo = sorted(short(i, exam) for i, s in states.items()
                      if s == "passed" and seen(i) is None and verdicts[i].get("batch") != "carried")
        sort = sorted(short(i, exam) for i, s in states.items() if s == "passed" and (seen(i) or {}).get("triage") == "pending")
        if exam.plan_format == 2:
            # 言い方だけの直しでは、現場の確認役をもう一度動かさない（docs/authoring/review.md の「6」）。まだ一度も見ていない問題と分ける
            fixed = {short(i, exam) for i in realism}
            lines.insert(len(lines) - 1, f"- Claude 現場の確認：{fmt([i for i in todo if i not in fixed])}")
            lines.insert(len(lines) - 1, f"- （参考）現場の確認のあとで直した問題。言い方と選択肢だけの直しなら、することはない：{fmt([i for i in todo if i in fixed])}")
        else:
            lines.insert(len(lines) - 1, f"- Claude 現場の確認：{fmt(todo)}")
        lines.insert(len(lines) - 1, f"- Claude 現場の確認の仕分け：{fmt(sort)}")
    if exam.plan_format == 2:
        ja = ja or {}

        def with_ja(status: str, *, out: bool) -> list[str]:
            return sorted(short(i, exam) for i in states if ja.get(i) == status and (i in handed) == out)
        lines += [
            f"- Claude 和訳へ出す（合格、未訳）：{fmt([i for i in with_ja('todo', out=False) if i in ids('passed')])}",
            f"- Codex 和訳中：{fmt(sorted(short(i, exam) for i in handed if i in states))}",
            f"- Claude 和訳の確認（戻った draft）：{fmt(with_ja('draft', out=False))}",
        ]
    return "\n".join(lines)


# ---------------------------------------------------------------- 集計

def summarize(items: dict[str, tuple[str, dict]], written: dict[str, str], targets: dict, exam: Exam) -> str:
    alloc = Counter()
    for info in targets["task_statements"].values():
        alloc.update(info.get("allocation") or {})
    by_sc = defaultdict(list)
    for iid, (sc, it) in items.items():
        by_sc[sc].append((iid, it))
    width = max([8] + [len(str(sc)) for sc in by_sc])
    label = AXIS_LABELS[exam.axes[0]]
    other = "dropdown" if "dropdown" in exam.types else "multi"  # 表の最後の列に数える型
    lines = [f"{label}{' ' * (width - 2 * len(label))}  計画  配分  作問済み  "
             f"{'ドロップダウン' if other == 'dropdown' else '複数選ぶ'}"]
    for sc in sorted(set(by_sc) | set(alloc)):
        its = by_sc.get(sc, [])
        lines.append(f"{sc:<{width}}  {len(its):>4}  {alloc[sc] or '-':>4}  {sum(i in written for i, _ in its):>8}  "
                     f"{sum(it.get('type') == other for _, it in its):>8}")
    lines.append(f"{'計':<{width - 1}}  {len(items):>4}  {sum(alloc.values()) or '-':>4}  {len(written):>8}  "
                 f"{sum(it.get('type') == other for _, it in items.values()):>8}   （目標 {targets['total']}問）")
    by_dom = Counter(it.get("domain") for _, it in items.values())
    lines.append("分野: " + "、".join(f"{d} {by_dom[d]}/{n}" for d, n in targets["domains"].items()))
    by_pattern = Counter(it.get("pattern") for _, it in items.values())
    lines.append("型: " + "、".join(f"{p} {by_pattern[p]}/{n}" for p, n in targets.get("patterns", {}).items()))
    dd_t = targets.get("dropdown")
    if isinstance(dd_t, dict):
        dd = [it for _, it in items.values() if it.get("type") == "dropdown"]
        by_form = Counter(dropdown_form(it) for it in dd)
        six = sum(1 for it in dd if isinstance(it.get("rows"), list) and len(it["rows"]) == 6)
        lines.append(f"ドロップダウン: {len(dd)}/{dd_t.get('total')}（"
                     + "、".join(f"{f} {by_form[f]}/{n}" for f, n in (dd_t.get("forms") or {}).items())
                     + f"、6行 {six}/{dd_t.get('six_rows_max')}）")
    by_ts = Counter(it.get("ts") for _, it in items.values())
    done = [f"{ts} {by_ts[ts]}/{info['items']}" for ts, info in targets["task_statements"].items() if by_ts[ts]]
    lines.append("計画のある TS: " + ("、".join(done) if done else "なし"))
    for axis in exam.axes[1:]:
        by_axis = Counter(it.get(axis) for _, it in items.values())
        lines.append(f"{AXIS_LABELS[axis]}: " + "、".join(f"{v} {by_axis[v]}" for v in targets.get(f"{axis}s", [])))
    return "\n".join(lines)


def run(root: Path, questions_root: Path, samples_path: Path | None, *, exam: str,
        with_status: bool = False) -> tuple[Report, str]:
    ex = load_exam(root, exam)
    r = Report()
    docs = root / ex.docs
    targets = load_json(r, docs / "plan" / "targets.json")
    exam_file = load_json(r, root / "data" / "exams" / f"{ex.name}.json")
    if targets is None or exam_file is None:
        return r, ""
    left = unfilled(targets)
    if left:
        r.err("plan/targets.json", f"書きかけです。まだ <…> が残っています: {'、'.join(left)}")
        return r, ""
    sources = load_sources(docs / "sources.md")
    if not sources:
        r.err(f"{ex.docs}/sources.md", "資料の台帳を読めません")
    choices = {"scenario": {s["id"] for s in exam_file.get("scenarios", [])}}
    for axis in ex.axes[ex.axes[0] == "scenario":]:
        values = targets.get(f"{axis}s")
        if not isinstance(values, dict) or not values:
            r.err("plan/targets.json", f"{axis}s は {{ID: 説明}} のオブジェクトにしてください")
            values = {}
        choices[axis] = set(values)
    items = load_plans(r, docs / "plan", choices, targets, sources, ex)
    check_allocation(r, targets)
    verdicts = load_verdicts(r, docs / "review" / "verdicts.json", items, ex)
    dropped = {iid for iid, v in verdicts.items() if v.get("verdict") == "drop"}
    check_counts(r, items, targets, ex, dropped)
    if {"setting", "material"} <= set(ex.axes):
        check_spread(r, items, targets)
    samples = load_samples(samples_path)
    if samples_path is not None and not samples:
        r.warn("公式サンプル", f"{samples_path} を読めないので、言い回しの重なりは確かめていません")
    written = check_questions(r, questions_root / ex.name, items, targets, sources, samples, ex)
    gaps = check_doc_gaps(r, questions_root, items, sources, ex)
    if ex.plan_format == 2:
        known = {f"公式サンプル {k}": v for k, v in samples.items()} | load_plan_examples(root)
        for iid, (_, it) in items.items():
            if CARRIED not in it:
                warn_plan_v2(r, iid, it, ex, known)
    if with_status:
        rpath = docs / "review" / "realism.json"
        realism = json.loads(rpath.read_text(encoding="utf-8")) if rpath.exists() else None
        ja, handed = {}, set()
        if ex.plan_format == 2:
            for path in (questions_root / ex.name).glob("*/*.json"):
                q = load_json(r, path)
                if isinstance(q, dict) and isinstance(q.get("ja"), dict):
                    ja[q.get("id")] = q["ja"].get("status")
            handed = {Path(f).stem for _, task in open_tasks(root, ex.name) for f in task.files}
        return r, status(items, written, verdicts, targets, ex, realism, gaps, ja, handed)
    return r, summarize(items, written, targets, ex)


# ---------------------------------------------------------------- レビュー：正解を隠して解く

LETTERS = "ABCDEF"
SCENARIO_LINE = "- Read the scenario it belongs to. The exam shows the scenario before its questions.\n"
SOLVER_FULL = """# Practice questions

Answer every question below. For each one:

- Read the scenario it belongs to. The exam shows the scenario before its questions.
- Choose the best answer. Choose exactly the number of options the question asks for.
- For every option, give a one-sentence reason why you chose it or did not.
- Say whether any option you did not choose could also be defended as correct, and why.
- Give your confidence in your choice from 1 (guess) to 5 (certain).
- Some questions have numbered rows and a list of answers instead of lettered options. For those, choose one answer from the list for every row (an answer can be used for more than one row), give a reason for each row, and list in "also_defensible" the rows whose answer could also be defended differently.

Work only from the text below. Do not read files or search for anything.

Reply with a single JSON object, with no other text:

{"Q1": {"choice": ["B"], "confidence": 4, "reasons": {"A": "...", "B": "...", "C": "...", "D": "..."}, "also_defensible": []},
 "Q2": {"choice": {"1": "Yes", "2": "No", "3": "No", "4": "Yes"}, "confidence": 3, "reasons": {"1": "...", "2": "...", "3": "...", "4": "..."}, "also_defensible": ["3"]}}
"""
SOLVER_OPTIONS_ONLY = """# Options without questions

Each block below lists only the answer options of a multiple-choice question; the question itself is hidden.
Guess which option is the correct answer (or which options, if the block says to choose more than one), using only the options themselves.
Explain briefly what made you pick it, and give your confidence from 1 (guess) to 5 (certain).
Some blocks list numbered rows and a list of answers instead of options. For those, guess one answer from the list for every row.

Work only from the text below. Do not read files or search for anything.

Reply with a single JSON object, with no other text:

{"Q1": {"choice": ["B"], "confidence": 2, "why": "..."},
 "Q2": {"choice": {"1": "Yes", "2": "No", "3": "No", "4": "Yes"}, "confidence": 2, "why": "..."}}
"""


def blind(root: Path, questions_root: Path, out_dir: Path, ids: list[str] | None, seed: str,
          exam: str) -> list[str]:
    """正解を隠した問題用紙と、採点用の鍵を書き出す。書き出した問題IDを返す。"""
    exam_file = json.loads((root / "data" / "exams" / f"{exam}.json").read_text(encoding="utf-8"))
    scen = {s["id"]: s for s in exam_file.get("scenarios", [])}
    qs = []
    for path in sorted((questions_root / exam).glob("*/*.json")):
        q = json.loads(path.read_text(encoding="utf-8"))
        if ids is None or q.get("id") in ids:
            qs.append(q)
    if ids is not None:
        missing = sorted(set(ids) - {q.get("id") for q in qs})
        if missing:
            raise SystemExit(f"問題が見つかりません: {', '.join(missing)}")
    qs.sort(key=lambda q: (q.get("scenario", ""), q["id"]))
    head = SOLVER_FULL if scen else SOLVER_FULL.replace(SCENARIO_LINE, "")
    full, only, key = [head], [SOLVER_OPTIONS_ONLY], {}
    current = None
    for n, q in enumerate(qs, 1):
        label = f"Q{n}"  # 問題IDは TS の番号を含み、手がかりになるので用紙には出さない
        opts = list(q["en"]["options"])
        random.Random(f"{seed}:{q['id']}").shuffle(opts)
        sc = scen.get(q.get("scenario"))
        if sc and q.get("scenario") != current:
            current = q.get("scenario")
            full.append(f"## Scenario: {sc['name']['en']}\n\n{sc['description']['en']}\n")
        if q.get("type") == "dropdown":
            # 行は 1, 2, … と番号を振り、答えは答えの名前（Yes、MCP server など）で書いてもらう
            names = {c["id"]: c["text"] for c in q["en"]["choices"]}
            rows = {str(i + 1): o["id"] for i, o in enumerate(opts)}
            key[label] = {"id": q["id"], "type": "dropdown", "rows": rows,
                          "answer": {k: names[q["answer"][oid]] for k, oid in rows.items()}}
            listed = "Answers: " + " / ".join(names.values())
            lines = "\n".join(f"{i + 1}. {o['text']}" for i, o in enumerate(opts))
            full.append(f"### {label}\n\n{q['en']['question']}\n\n{listed}\n\n{lines}\n")
            only.append(f"### {label}\n\nChoose one answer for every row. {listed}\n\n{lines}\n")
            continue
        letters = {LETTERS[i]: o["id"] for i, o in enumerate(opts)}
        key[label] = {"id": q["id"], "letters": letters, "answer": sorted(l for l, oid in letters.items() if oid in q["answer"]),
                        "select": q["select"]}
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
        others = ",".join(f.get("also_defensible", [])) or "-"
        if k.get("type") == "dropdown":
            # 行ごとに見て、合った行の数を出す（採点はすべての行が合ったときだけ ○）
            want = k["answer"]
            choice = f.get("choice") if isinstance(f.get("choice"), dict) else {}
            ochoice = o.get("choice") if isinstance(o.get("choice"), dict) else {}
            hit = sum(str(choice.get(i, "")).strip().lower() == a.lower() for i, a in want.items())
            ohit = sum(str(ochoice.get(i, "")).strip().lower() == a.lower() for i, a in want.items())
            mark = "○" if hit == len(want) else "×"
            omark = ("当たり" if ohit == len(want) else f"{ohit}/{len(want)}行") if ochoice else "-"
            rows.append(f"{label:<4}  {iid:<18}  {len(want)}行   {mark} {hit}/{len(want)}行  "
                        f"{f.get('confidence', '-')!s:<6}  {others:<8}  {omark}（{o.get('confidence', '-')}）")
            continue
        choice, ochoice = sorted(f.get("choice", [])), sorted(o.get("choice", []))
        mark = "○" if choice == k["answer"] else "×"
        omark = "当たり" if ochoice == k["answer"] else "外れ" if ochoice else "-"
        rows.append(f"{label:<4}  {iid:<18}  {''.join(k['answer']):<5}  {mark} {''.join(choice) or '-':<3}  "
                    f"{f.get('confidence', '-')!s:<6}  {others:<8}  {omark}（{o.get('confidence', '-')}）")
    return rows


# ---------------------------------------------------------------- レビュー：現場の確認役

REALISM_HEAD = """# Realism review of practice exam questions

These are draft scenario questions for a professional certification exam about architecting systems with Claude (Anthropic's model). Each shows the scenario, the options, and the intended answer. Do **not** re-solve them. Read each as an experienced practitioner in the scenario's industry who also deploys AI agents in production, and judge whether the scenario is believable as a real workplace situation.

For each question, answer four checks:

1. **cause** — Does each event or problem in the scenario actually have a plausible cause, given what each person, system, and agent is said to know or use? (Example of a failure: refund errors are blamed on a discount rule that, per the scenario, the refund agent is never given.)
2. **obvious_check** — Does the story rely on people skipping a check they would obviously make in real work? (Example of a failure: a pharmacist hands over medicine without ever looking at the prescription's patient name.)
3. **better_fix** — Would a practitioner first reach for a simpler or more effective fix that is **not** among the options and not ruled out by the scenario (an input form with required fields, a fixed program or rule in code, an ordinary operating procedure, an approval step), so that the intended answer looks unrealistic or the question looks contrived? Also flag facts in the stem that play no part in choosing the answer but steer the reader toward a design decision.
4. **wording** — Can every term, role, and party be read only one way without outside explanation (for example, an unexplained industry or country-specific term, a party that was never introduced, a label that could mean two different measures)? Many test takers are non-native English speakers outside the United States, so flag terms that only readers from one country's industry would understand.

Before the four checks, write a short **walkthrough** for each question: (a) the key event or problem in the scenario (the failure, the outlier, the request that needs approval), (b) who or what produces it and from what information they are said to have, and (c) whether a practitioner who had to meet the same requirements would actually choose the intended answer, or a less disruptive design (one that changes fewer teams, owners, or systems). Base the four checks on this walkthrough.

Be strict but fair: flag only problems a practitioner would actually raise, not stylistic preferences or the simplification normal in exam questions. Exam questions are short; missing detail is fine unless it makes the situation implausible or ambiguous. Put minor remarks in the note and keep "ok": true.

Work only from the text below. Do not read files or search for anything.

Reply with a single JSON object, with no other text:

{"Q1": {"walkthrough": "...", "cause": {"ok": true, "note": ""}, "obvious_check": {"ok": false, "note": "..."}, "better_fix": {"ok": true, "note": ""}, "wording": {"ok": true, "note": ""}, "most_serious": "one sentence, or empty if all ok"}}
"""
REALISM_CHECKS = ("cause", "obvious_check", "better_fix", "wording")


def load_questions(questions_root: Path, exam: str, ids: list[str] | None) -> list[dict]:
    qs = []
    for path in sorted((questions_root / exam).glob("*/*.json")):
        q = json.loads(path.read_text(encoding="utf-8"))
        if ids is None or q.get("id") in ids:
            qs.append(q)
    if ids is not None:
        missing = sorted(set(ids) - {q.get("id") for q in qs})
        if missing:
            raise SystemExit(f"問題が見つかりません: {', '.join(missing)}")
    return qs


def realism(root: Path, questions_root: Path, out_dir: Path, ids: list[str] | None, seed: str,
            exam: str) -> list[str]:
    """現場の確認役の用紙（意図した答えを見せる）と鍵を書き出す。書き出した問題IDを返す。"""
    exam_file = json.loads((root / "data" / "exams" / f"{exam}.json").read_text(encoding="utf-8"))
    scen = {s["id"]: s for s in exam_file.get("scenarios", [])}
    qs = load_questions(questions_root, exam, ids)
    qs.sort(key=lambda q: q["id"])
    random.Random(seed).shuffle(qs)  # どれが指摘済みかなどを順番から推し量らせない
    parts, key = [REALISM_HEAD], {}
    for n, q in enumerate(qs, 1):
        label = f"Q{n}"
        en = q["en"]
        key[label] = {"id": q["id"], "sha256": review_sha256(q)}
        sc = scen.get(q.get("scenario"))
        scene = f"Scenario: {sc['description']['en']}\n\n" if sc else ""
        if q.get("type") == "dropdown":
            names = {c["id"]: c["text"] for c in en["choices"]}
            lines = "\n".join(f"{i + 1}. {o['text']} — intended: {names[q['answer'][o['id']]]}"
                              for i, o in enumerate(en["options"]))
            parts.append(f"### {label}\n\n{scene}{en['question']}\n\nAnswers: {' / '.join(names.values())}\n\n{lines}\n")
        else:
            lines = "\n".join(f"{LETTERS[i]}. {o['text']}" + (" (intended answer)" if o["id"] in q["answer"] else "")
                              for i, o in enumerate(en["options"]))
            parts.append(f"### {label}\n\n{scene}{en['question']}\n\n{lines}\n")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "realism.md").write_text("\n".join(parts), encoding="utf-8")
    (out_dir / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return [q["id"] for q in qs]


def record_realism(out_dir: Path, record_path: Path, today: str, key: dict | None = None) -> list[str]:
    """realism-answers.json を鍵と照らし、問題ごとの結果を realism.json に書く。結果の行を返す。

    同じ sha256 の問題をもう一度見たときは、2回とも出た確認を confirmed に残す（1回だけの指摘は揺れがあるため）。
    triage（Claude の仕分け：ok・none・wording・story）は、指摘がなければ ok、あれば pending にする。
    key を渡さなければ、同じフォルダの key.json を使う。
    """
    key = key or json.loads((out_dir / "key.json").read_text(encoding="utf-8"))
    ans = json.loads((out_dir / "realism-answers.json").read_text(encoding="utf-8"))
    rec = json.loads(record_path.read_text(encoding="utf-8")) if record_path.exists() else {
        "_comment": "Realism reviewer results (docs/authoring/review.md section 3). sha256 is of the checked question "
                    "(tools/check_ccar_f.py --sha). flags: checks flagged in the latest run; confirmed: flagged in every run "
                    "on this sha256; triage: ok (nothing flagged), pending (Claude has not sorted it), none (not a real "
                    "problem), wording, story; note: Claude's reason."}
    rows = []
    for label, k in key.items():
        a = ans.get(label)
        if not isinstance(a, dict):
            rows.append(f"{label}  {k['id']}  返事なし")
            continue
        flags = [c for c in REALISM_CHECKS if isinstance(a.get(c), dict) and a[c].get("ok") is False]
        old = rec.get(k["id"]) if isinstance(rec.get(k["id"]), dict) else None
        same = old is not None and old.get("sha256") == k["sha256"]
        runs = old.get("runs", 1) + 1 if same else 1
        confirmed = sorted(set(flags) & set(old.get("confirmed", old.get("flags", [])))) if same else flags
        entry = {"sha256": k["sha256"], "date": today, "runs": runs, "flags": flags, "confirmed": confirmed,
                 "notes": {c: a[c].get("note", "") for c in flags},
                 "most_serious": a.get("most_serious", "")}
        if same and old.get("triage") not in (None, "ok", "pending"):
            entry["triage"], entry["note"] = old["triage"], old.get("note", "")
        else:
            entry["triage"] = "pending" if confirmed else "ok"
        rec[k["id"]] = entry
        rows.append(f"{label:<4}  {k['id']:<22}  {','.join(flags) or '-':<36}  {entry['triage']}")
    record_path.parent.mkdir(parents=True, exist_ok=True)
    record_path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return rows


# ---------------------------------------------------------------- 作風の確認のページ

def _esc(s: str | None) -> str:
    import html
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(s or ""))


def _review_section(docs: Path, batch: str, qid: str) -> str:
    p = docs / "review" / f"{batch}.md"
    if not p.exists():
        return ""
    m = re.search(rf"^## {re.escape(qid)}.*?$(.*?)(?=^## |\Z)", p.read_text(encoding="utf-8"), re.S | re.M)
    return m.group(0).strip() if m else ""


@dataclass
class PageStyle:
    """問題の ja から作る確認用のページ（tools/author_page.py）で、前のページと変える所。"""
    title: str
    lead: str                                                   # 先頭の説明（HTML）
    want: list[str]                                             # 出す問題ID（この順）
    ja: dict[str, dict]                                         # {問題ID: 訳（--ja のファイルと同じ形）}
    reveal: dict[str, str] = field(default_factory=dict)        # {問題ID: 解説の下に出す HTML（正解を開くまで見えない）}
    tail: str = ""                                              # 問題のあとに足すカード（「注意」）
    toc: list[tuple[str, str]] = field(default_factory=list)    # 足したカードの (ID, 目次の名前)


def user_check_html(root: Path, questions_root: Path, exam: str, ja_path: Path | None, out: Path,
                    ids: list[str] | None, style: PageStyle | None = None) -> int:
    """作風の確認（verdicts.json の user が pending）の問題を、英文と確認用の和訳を並べた HTML にする。問題数を返す。"""
    import html
    ex = load_exam(root, exam)
    docs = root / ex.docs
    vpath = docs / "review" / "verdicts.json"
    verdicts = json.loads(vpath.read_text(encoding="utf-8")) if style is None or vpath.exists() else {}
    ja_all = style.ja if style else json.loads(ja_path.read_text(encoding="utf-8")) if ja_path else {}
    pending = [k for k, v in verdicts.items() if isinstance(v, dict) and v.get("user") == "pending"]
    want = style.want if style else [i for i in pending if ids is None or i in ids]
    qs = {q["id"]: q for q in load_questions(questions_root, exam, want)}
    nwords = lambda t: len(re.findall(r"\S+", t or ""))  # noqa: E731
    cards = []
    for n, qid in enumerate(want, 1):
        q, v, ja = qs[qid], verdicts.get(qid, {}) if style else verdicts[qid], ja_all.get(qid, {})
        en, ans, is_dd = q["en"], q["answer"], q["type"] == "dropdown"
        en_choices = {c["id"]: c["text"] for c in en.get("choices", [])}
        ja_choices = ja.get("choices", {})
        rows = []
        for o in en["options"]:
            oid, jo = o["id"], ja.get("options", {}).get(o["id"], {})
            if is_dd:
                mark, cls = f'<span class="ans">{_esc(en_choices[ans[oid]])}／{_esc(ja_choices.get(ans[oid], ""))}</span>', "dd"
            else:
                ok = oid in ans
                mark = '<span class="ans ok">正解</span>' if ok else '<span class="ans ng">誤り</span>'
                cls = "correct" if ok else ""
            rows.append(f"""
      <div class="opt {cls}">
        <div class="oid">{oid}</div>
        <div class="obody">
          <div class="pair"><div class="en">{_esc(o['text'])} <span class="wc">{nwords(o['text'])}語</span></div><div class="ja">{_esc(jo.get('text'))}</div></div>
          <div class="reveal">{mark}
            <div class="pair note"><div class="en">{_esc(o.get('note'))}</div><div class="ja">{_esc(jo.get('note'))}</div></div>
          </div>
        </div>
      </div>""")
        choice_line = ('<div class="choices">答えの一覧：' + "、".join(
            f"{_esc(t)}（{_esc(ja_choices.get(c, ''))}）" for c, t in en_choices.items()) + "</div>") if is_dd else ""
        refs = "".join(f'<li><a href="{html.escape(r["url"])}" target="_blank">{_esc(r["title"])}</a></li>'
                       for r in q.get("references", []))
        rev = _review_section(docs, v.get("batch", ""), qid)
        qtype = (f"ドロップダウン（{len(en['options'])}行）" if is_dd
                 else f"{q['select']}つ選ぶ" if q["type"] == "multi" else "1つ選ぶ")
        cards.append(f"""
  <section class="card" id="{qid}" data-id="{qid}">
    <header>
      <span class="num">{n}/{len(want)}</span>
      <h2>{qid}</h2>
      <span class="meta">{_esc(q['subdomain'])}・{qtype}・バッチ {_esc(v.get('batch'))}・問題文 {nwords(en['question'])}語</span>
    </header>
    <div class="pair q"><div class="en">{_esc(en['question'])}</div><div class="ja">{_esc(ja.get('question'))}</div></div>
    {choice_line}
    <div class="opts">{''.join(rows)}</div>
    <div class="reveal">
      <div class="expl"><b>解説</b><div class="pair"><div class="en">{_esc(en['explanation'])}</div><div class="ja">{_esc(ja.get('explanation'))}</div></div></div>{style.reveal.get(qid, '') if style else ''}
      <details><summary>参考資料</summary><ul>{refs}</ul></details>
      <details><summary>レビューの記録（{_esc(v.get('batch'))}.md）</summary><pre>{html.escape(rev)}</pre></details>
    </div>
    <button class="show" type="button">正解と解説を見る</button>
    <div class="fb">
      <label><input type="radio" name="r-{qid}" value="ok"> 問題なし</label>
      <label><input type="radio" name="r-{qid}" value="ng"> 指摘あり</label>
      <textarea placeholder="指摘（任意）"></textarea>
    </div>
  </section>""")
    prefix = f"{ex.prefix}-og-"
    toc = "".join(f'<a href="#{i}" data-toc="{i}">{i.replace(prefix, "")}</a>' for i in want)
    title = f"{exam.upper().replace('-2612', ' 2612')} 作風の確認"
    template = USER_CHECK_TEMPLATE
    if style:
        title = style.title
        toc += "".join(f'<a href="#{i}" data-toc="{i}">{name}</a>' for i, name in style.toc)
        cards.append(style.tail)
        # 印と指摘はブラウザに残る。中身の変わったページに前の印が出ないように、保存の名前に中身の sha256 を足す
        digest = hashlib.sha256("".join(cards).encode("utf-8")).hexdigest()[:12]
        template = (template.replace("'usercheck-'+document.title", f"'usercheck-{exam}-{digest}'")
                    .replace("'作風の確認の結果\\n'", json.dumps(f"{title}の結果\n", ensure_ascii=False)))
    page = (template.replace("{{LEAD}}", style.lead if style else USER_CHECK_LEAD).replace("{{TITLE}}", title).replace("{{TOC}}", toc)
            .replace("{{CARDS}}", "".join(cards)).replace("{{COUNT}}", str(len(want))))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return len(want)


USER_CHECK_LEAD = """和訳は確認のための仮の訳です（問題データの <code>ja</code> にはまだ入っていません）。正解の選択肢は、アプリでは並べ替えて表示されます。「正解と解説を見る」を押すまで、正解と選択肢ごとの解説は隠れています。チェックの状態はこのブラウザに保存されます。レビューの記録の中の選択肢の記号（a〜d）は、計画のときの記号で、この画面の記号とは違うことがあります。"""
USER_CHECK_TEMPLATE = r"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{TITLE}}（{{COUNT}}問）</title>
<style>
:root{--bg:#fafaf7;--fg:#222;--mut:#777;--line:#ddd;--card:#fff;--ok:#1a7f37;--ng:#b42318;--hl:#eaf6ec;--code:#f1f1ee}
@media (prefers-color-scheme:dark){:root{--bg:#1b1b1a;--fg:#e8e8e3;--mut:#999;--line:#3a3a38;--card:#242423;--ok:#4ac26b;--ng:#f47067;--hl:#1f3324;--code:#2f2f2d}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.7 system-ui,"Hiragino Sans","Noto Sans JP",sans-serif}
.top{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:8px 16px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.top h1{font-size:16px;margin:0 12px 0 0}.toc{display:flex;flex-wrap:wrap;gap:4px}
.toc a{font-size:12px;padding:1px 6px;border:1px solid var(--line);border-radius:4px;color:var(--fg);text-decoration:none}
.toc a.ok{background:var(--hl);border-color:var(--ok)}.toc a.ng{border-color:var(--ng);color:var(--ng)}
.ctrl{margin-left:auto;display:flex;gap:8px;align-items:center;font-size:13px}
button{font:inherit;font-size:13px;padding:4px 10px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg);cursor:pointer}
main{max-width:1200px;margin:0 auto;padding:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:0 0 20px;scroll-margin-top:70px}
.card header{display:flex;flex-wrap:wrap;gap:10px;align-items:baseline;margin-bottom:10px}
.card h2{font-size:15px;margin:0}.num,.meta,.wc{color:var(--mut);font-size:12px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}.lang-en .pair{grid-template-columns:1fr}.lang-en .ja{display:none}
.lang-ja .pair{grid-template-columns:1fr}.lang-ja .en{display:none}
@media (max-width:800px){.pair{grid-template-columns:1fr;gap:4px}.ja{border-top:1px dashed var(--line);padding-top:4px}}
.q{margin-bottom:12px}.choices{font-size:13px;margin:0 0 8px;color:var(--mut)}
.opt{display:flex;gap:10px;border-top:1px solid var(--line);padding:8px 0}.oid{font-weight:700;width:1.2em}.obody{flex:1}
.opt.correct.revealed{background:var(--hl);margin:0 -8px;padding:8px}
.ans{display:inline-block;font-size:12px;font-weight:700;margin:4px 0}.ans.ok{color:var(--ok)}.ans.ng{color:var(--ng)}
.note{font-size:13px;color:var(--mut)}
.reveal{display:none}.revealed .reveal,.card.revealed .reveal{display:block}
.expl{margin-top:10px;border-top:2px solid var(--line);padding-top:8px}
details{margin-top:8px;font-size:13px}pre{white-space:pre-wrap;font-size:12px;background:var(--code);padding:8px;border-radius:6px}
code{background:var(--code);padding:0 3px;border-radius:3px;font-size:.92em}
.show{margin-top:10px}.card.revealed .show{display:none}
.fb{margin-top:12px;border-top:1px solid var(--line);padding-top:8px;display:flex;flex-wrap:wrap;gap:12px;align-items:flex-start}
.fb textarea{flex:1 1 100%;min-height:52px;font:inherit;font-size:14px;padding:6px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--fg)}
#out{position:fixed;inset:auto 16px 16px 16px;max-height:40vh;display:none}
</style></head>
<body class="lang-both">
<div class="top">
  <h1>{{TITLE}}</h1>
  <div class="toc">{{TOC}}</div>
  <div class="ctrl">
    <select id="lang"><option value="both">英日を並べる</option><option value="en">英語だけ</option><option value="ja">日本語だけ</option></select>
    <button id="all" type="button">全部の正解を見る</button>
    <button id="copy" type="button">結果をコピー</button>
  </div>
</div>
<main>
<p style="font-size:13px;color:var(--mut)">{{LEAD}}</p>
{{CARDS}}
</main>
<textarea id="out" readonly></textarea>
<script>
const KEY='usercheck-'+document.title;
const st=JSON.parse(localStorage.getItem(KEY)||'{}');
const save=()=>localStorage.setItem(KEY,JSON.stringify(st));
const mark=id=>{const a=document.querySelector(`[data-toc="${id}"]`);a.classList.remove('ok','ng');if(st[id]?.r)a.classList.add(st[id].r)};
document.querySelectorAll('.card').forEach(c=>{
  const id=c.dataset.id,s=st[id]||{};
  c.querySelector('.show').onclick=()=>{c.classList.add('revealed');c.querySelectorAll('.opt').forEach(o=>o.classList.add('revealed'))};
  c.querySelectorAll('input[type=radio]').forEach(r=>{if(s.r===r.value)r.checked=true;r.onchange=()=>{st[id]={...st[id],r:r.value};save();mark(id)}});
  const t=c.querySelector('textarea');t.value=s.t||'';t.oninput=()=>{st[id]={...st[id],t:t.value};if(t.value&&!st[id].r){st[id].r='ng';c.querySelector('input[value=ng]').checked=true}save();mark(id)};
  mark(id);
});
document.getElementById('all').onclick=()=>document.querySelectorAll('.show').forEach(b=>b.click());
document.getElementById('lang').onchange=e=>document.body.className='lang-'+e.target.value;
document.getElementById('copy').onclick=async()=>{
  const lines=[...document.querySelectorAll('.card')].map(c=>{const id=c.dataset.id,s=st[id]||{};
    const r=s.r==='ok'?'問題なし':s.r==='ng'?'指摘あり':'未確認';return `- ${id}：${r}${s.t?'\n  '+s.t.replace(/\n/g,'\n  '):''}`});
  const txt='作風の確認の結果\n'+lines.join('\n');
  try{await navigator.clipboard.writeText(txt);alert('コピーしました。チャットに貼り付けてください。')}
  catch(e){const o=document.getElementById('out');o.value=txt;o.style.display='block';o.select()}
};
</script>
</body></html>
"""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="自作の問題の出題計画と問題を確かめる")
    ap.add_argument("--exam", help="試験ID（docs/<試験ID>/exam.json のある試験）。--grade のほかは必須")
    ap.add_argument("--root", type=Path, default=ROOT, help="リポジトリのフォルダ（既定: このリポジトリ）")
    ap.add_argument("--questions", type=Path, default=None, help="問題フォルダ（既定: <root>/data/questions）")
    ap.add_argument("--samples", type=Path, default=None,
                    help="試験ガイドのテキスト（既定: <root>/.cache/<試験ID>/sources/S01.txt）")
    ap.add_argument("-q", "--quiet", action="store_true", help="警告を表示しない")
    ap.add_argument("--blind", type=Path, metavar="DIR", help="正解を隠した問題用紙と鍵を DIR に書き出す（レビュー用）")
    ap.add_argument("--ids", help="--blind で使う問題ID（カンマ区切り。既定: すべて）")
    ap.add_argument("--seed", default=None, help="--blind で選択肢を並べ替えるときの種（既定: 試験ID）")
    ap.add_argument("--grade", type=Path, metavar="DIR", help="DIR の answers.json を key.json と照らして採点する")
    ap.add_argument("--realism", type=Path, metavar="DIR", help="現場の確認役の用紙と鍵を DIR に書き出す（レビュー用。--ids で絞れる）")
    ap.add_argument("--realism-record", type=Path, metavar="DIR",
                    help="DIR の realism-answers.json を docs/<試験ID>/review/realism.json に記録する")
    ap.add_argument("--user-check-html", type=Path, metavar="OUT", help="作風の確認の問題のページを OUT に書き出す（--ja、--ids）")
    ap.add_argument("--ja", type=Path, default=None, help="--user-check-html で使う確認用の和訳（{問題ID: {question, options, …}}）")
    ap.add_argument("--status", action="store_true", help="TS ごとの進み具合と次にやることを表示する（警告は件数だけ）")
    ap.add_argument("--sha", metavar="ID", help="問題フォルダにある問題 ID の、レビューの対象の sha256 を表示する（判定の記録用。ja と supplement は除く）")
    ap.add_argument("--questions-ref", action="store_true", help="問題を読むブランチ（exam.json の questions_ref）を表示する（./dev author-status 用）")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    if args.grade:  # 鍵と解答だけを使うので、試験は選ばない
        print("\n".join(grade(args.grade)))
        return 0
    require_exam(root, args.exam)
    ex = load_exam(root, args.exam)
    if args.questions_ref:
        print(ex.questions_ref)
        return 0
    qroot = (args.questions or root / "data" / "questions").resolve()
    if args.questions and not qroot.is_dir():
        # コンテナからはリポジトリの中しか見えない。外のフォルダを渡すと0問として黙って通ってしまうので止める
        raise SystemExit(f"問題フォルダがありません: {args.questions}（./dev から使うときは、リポジトリの中のフォルダを渡してください）")
    if args.blind:
        ids = [i.strip() for i in args.ids.split(",")] if args.ids else None
        done = blind(root, qroot, args.blind, ids, args.seed or args.exam, args.exam)
        print(f"{len(done)}問の問題用紙を {args.blind} に書き出しました（sheet.md、options-only.md、key.json）")
        return 0
    if args.realism:
        ids = [i.strip() for i in args.ids.split(",")] if args.ids else None
        done = realism(root, qroot, args.realism, ids, args.seed or args.exam, args.exam)
        print(f"{len(done)}問の確認役の用紙を {args.realism} に書き出しました（realism.md、key.json）")
        return 0
    if args.realism_record:
        import datetime
        path = root / ex.docs / "review" / "realism.json"
        print("\n".join(record_realism(args.realism_record, path, datetime.date.today().isoformat())))
        print(f"{path.relative_to(root)} に記録しました")
        return 0
    if args.user_check_html:
        ids = [i.strip() for i in args.ids.split(",")] if args.ids else None
        n = user_check_html(root, qroot, args.exam, args.ja, args.user_check_html, ids)
        print(f"{args.user_check_html}（{n}問）")
        return 0
    if args.sha:
        found = []
        for i in [x.strip() for x in args.sha.split(",")]:
            paths = sorted((qroot / args.exam).glob(f"*/{i}.json"))
            if not paths:
                raise SystemExit(f"問題が見つかりません: {i}")
            found.append(f"{i}  {review_sha256(json.loads(paths[0].read_text(encoding='utf-8')))}")
        print("\n".join(found))
        return 0
    samples = args.samples or root / ".cache" / args.exam / "sources" / "S01.txt"
    r, summary = run(root, qroot, samples, with_status=args.status, exam=args.exam)
    for e in r.errors:
        print(f"エラー  {e}")
    if not args.quiet and not args.status:
        for w in r.warnings:
            print(f"警告    {w}")
    if summary:
        print(summary)
    print(f"エラー {len(r.errors)} 件、警告 {len(r.warnings)} 件")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
