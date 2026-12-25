#!/usr/bin/env python3
"""問題データを検証する（仕様: docs/data-format.md）。

使い方（開発用コンテナ経由。AGENTS.md「5. 開発環境とコマンド」）:
    ./dev validate                                             # data/ を検証
    ./dev validate --questions tests/fixtures/questions
    ./dev validate --exam ccdv-f --strict-counts               # 問題数が出典どおりかも確認

エラーが1つでもあれば終了コード 1 を返す。標準ライブラリだけで動くので、
docker が使えない環境では python3 tools/validate.py で直接実行してもよい。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_VERSION = 1
JA_STATUSES = ("todo", "draft", "checked", "reviewed")
# アプリに和訳を出す状態（docs/data-format.md「2-2」）。draft は確認前なので出さない
JA_PUBLISHED = ("checked", "reviewed")
OPTION_IDS = "abcdef"
ID_RE = re.compile(r"^([a-z][a-z0-9]*)-([a-z]{2})-[a-z0-9][a-z0-9.-]*$")
EXAM_ID_RE = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
ID_PREFIX_RE = re.compile(r"^[a-z][a-z0-9]*$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
DOMAIN_RE = re.compile(r"^d[0-9]+$")
SCENARIO_RE = re.compile(r"^s[0-9]+$")
ORIGINAL_ID_RE = re.compile(r"^[a-z][a-z0-9]*-[a-z]{2}-([0-9]+)\.[0-9]+-[0-9]{3}$")  # 自作の問題: <TS>-<3桁の連番>
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")

QUESTION_KEYS = {"schema", "id", "exam", "domain", "scenario", "subdomain", "type", "select", "difficulty",
                 "tags", "answer", "en", "ja", "supplement", "doc_gaps", "references", "source"}
QUESTION_REQUIRED = QUESTION_KEYS - {"supplement", "doc_gaps", "scenario"}  # scenario はシナリオを持つ試験でだけ必須
SUPPLEMENT_KEYS = {"ja", "en"}
OPTION_REF_RE = re.compile(r"\{([a-z])\}")  # 補足の中で選択肢を指す目印（{a} など）
EN_KEYS = {"question", "choices", "options", "explanation"}
JA_KEYS = {"status", "question", "choices", "options", "explanation"}
OPTION_KEYS = {"id", "text", "note"}
CHOICE_KEYS = {"id", "text"}
CHOICE_ID_RE = re.compile(r"^[a-z][a-z0-9-]{1,23}$")  # dropdown の答えの id（1文字は行の id と紛らわしいので使わない）
YES_NO = [("yes", "Yes", "Yes"), ("no", "No", "No")]  # (id, en の text, ja の text)。YES/NO は訳さない
QUESTION_TYPES = ("single", "multi", "dropdown")
DROPDOWN_ROWS = (3, 6)      # dropdown の行の数
DROPDOWN_CHOICES = (3, 4)   # dropdown の選択の形の答えの数（YES/NO は2つ）
SOURCE_KEYS = {"repo", "commit", "path", "orig_id", "license"}
ORIGINAL_SOURCE_KEYS = {"kind", "license"}
REFERENCE_KEYS = {"title", "url"}
EXAM_KEYS = {"schema", "id", "code", "name", "edition", "id_prefix", "exam", "domains", "scenarios", "sources"}
EXAM_REQUIRED = EXAM_KEYS - {"scenarios"}
EDITION_KEYS = {"from", "until"}
EXAM_INFO_KEYS = {"questions", "minutes", "pass_scaled", "scale_min", "scale_max", "pass_raw_estimate"}
DOMAIN_KEYS = {"id", "name", "weight", "mock_items"}
EXAM_SOURCE_KEYS = {"abbr", "repo", "commit", "license", "questions"}
EXAM_ORIGINAL_SOURCE_KEYS = {"abbr", "kind", "license", "questions"}
SCENARIO_KEYS = {"id", "name", "description", "domains"}
EDITIONS_KEYS = {"schema", "checked", "exams"}
# 「注意」（試験ガイドと今の資料の違い。docs/data-format.md「2-6」）
GAP_ID_RE = re.compile(r"^G-([0-9]\.[0-9])-[a-z]$")
GAP_KEYS = {"schema", "id", "exam", "checked", "basis", "references", "en", "ja"}
GAP_JA_KEYS = {"status", "text"}
BASIS_RE = re.compile(r"^S[0-9]{2,3}$")
GAP_EN_WORDS = 35   # 英文の長さの目安（警告）
GAP_JA_CHARS = 100  # 和訳の長さの目安（警告）


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


@dataclass
class Dataset:
    exams: dict[str, dict]
    questions: list[tuple[Path, dict]]
    editions: dict | None = None  # data/editions.json（版を確かめた日）
    doc_gaps: dict[str, dict[str, dict]] = field(default_factory=dict)  # {試験ID: {差のID: 「注意」}}


def rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def nonempty_str(v) -> bool:
    return isinstance(v, str) and v.strip() != ""


def check_keys(r: Report, where: str, obj, allowed: set[str], required: set[str] | None = None) -> bool:
    if not isinstance(obj, dict):
        r.error(where, "オブジェクトではありません")
        return False
    required = allowed if required is None else required
    for k in sorted(required - obj.keys()):
        r.error(where, f"必須フィールド '{k}' がありません")
    for k in sorted(obj.keys() - allowed):
        r.error(where, f"仕様にないフィールド '{k}' があります")
    return True


def check_text(r: Report, where: str, v, *, allow_empty: bool = False) -> None:
    if not isinstance(v, str):
        r.error(where, "文字列ではありません")
        return
    if not allow_empty and v.strip() == "":
        r.error(where, "空です")
    if "\n" in v or "\r" in v:
        r.error(where, "改行が含まれています（半角スペースに置き換えてください）")
    if v != v.strip():
        r.warn(where, "前後に空白があります")


PLACEHOLDER_RE = re.compile(r"<[^<>\n]+>")


def unfilled(v, at: str = "") -> list[str]:
    """ひな形から作ったままの <…> が残っている所（JSON の値の中）を「場所: 印」の一覧で返す。

    中に日本語などの ASCII 以外の文字があるものと、値の全体が <…> のものだけを数える（問題文に出る <example> のような
    タグを、書きかけとみなさないため）。"""
    if isinstance(v, dict):
        return [x for k, w in v.items() for x in unfilled(w, f"{at}.{k}" if at else str(k))]
    if isinstance(v, list):
        return [x for i, w in enumerate(v) for x in unfilled(w, f"{at}[{i}]")]
    if not isinstance(v, str):
        return []
    found = [m for m in PLACEHOLDER_RE.findall(v) if not m.isascii() or m == v.strip()]
    return [f"{at}: {m}" if at else m for m in found]


def load_json(r: Report, path: Path):
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        r.error(rel(path), "UTF-8 として読めません")
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        r.error(rel(path), f"JSON の構文エラー（{e.lineno}行 {e.colno}列）: {e.msg}")
        return None
    if not text.endswith("\n"):
        r.warn(rel(path), "末尾に改行がありません")
    return data


# ---------------------------------------------------------------- 試験ファイル

def check_i18n(r: Report, where: str, v) -> None:
    if check_keys(r, where, v, {"en", "ja"}):
        for lang in ("en", "ja"):
            if lang in v:
                check_text(r, f"{where}.{lang}", v[lang])


def check_date(r: Report, where: str, v) -> bool:
    """YYYY-MM-DD の実在する日付か。null は呼び出し側で扱う。"""
    if isinstance(v, str) and DATE_RE.match(v):
        try:
            date.fromisoformat(v)
            return True
        except ValueError:
            pass
    r.error(where, f"YYYY-MM-DD の日付か null にしてください: {v!r}")
    return False


def check_edition(r: Report, where: str, ed) -> None:
    """その試験ガイドで受験できる期間。from・until は両端を含む。決まっていない側は null。"""
    if not check_keys(r, where, ed, EDITION_KEYS):
        return
    ok = {k: ed.get(k) is None or check_date(r, f"{where}.{k}", ed.get(k)) for k in ("from", "until")}
    if ok["from"] and ok["until"] and ed.get("from") and ed.get("until") and ed["from"] > ed["until"]:
        r.error(where, "from が until より後になっています")


def check_scenarios(r: Report, where: str, scenarios, domains: list) -> None:
    """試験ガイドのシナリオ。domains はそのシナリオの「主な分野」（試験ガイドの Primary domains）。"""
    if not isinstance(scenarios, list) or not scenarios:
        r.error(where, "1つ以上のシナリオが必要です（シナリオのない試験では scenarios を書かない）")
        return
    domain_ids = [d.get("id") for d in domains if isinstance(d, dict)]
    ids, covered = [], set()
    for i, sc in enumerate(scenarios):
        sw = f"{where}[{i}]"
        if not check_keys(r, sw, sc, SCENARIO_KEYS):
            continue
        ids.append(sc.get("id"))
        if not isinstance(sc.get("id"), str) or not SCENARIO_RE.match(sc["id"]):
            r.error(f"{sw}.id", f"s1, s2, … の形にしてください: {sc.get('id')!r}")
        for k in ("name", "description"):
            if k in sc:
                check_i18n(r, f"{sw}.{k}", sc[k])
        ds = sc.get("domains")
        if not isinstance(ds, list) or not ds:
            r.error(f"{sw}.domains", "1つ以上の分野ID の配列にしてください")
            continue
        if len(set(map(str, ds))) != len(ds):
            r.error(f"{sw}.domains", "分野ID が重複しています")
        for d in ds:
            if d not in domain_ids:
                r.error(f"{sw}.domains", f"domains にない分野です: {d!r}")
            covered.add(d)
    for dup, n in Counter(ids).items():
        if n > 1:
            r.error(where, f"シナリオID '{dup}' が重複しています")
    for d in domain_ids:
        if d not in covered:
            r.warn(where, f"分野 {d} を主な分野にするシナリオがありません")


def exam_source(exam: dict | None, abbr: str | None) -> dict | None:
    if exam is None:
        return None
    return next((s for s in exam.get("sources", []) if isinstance(s, dict) and s.get("abbr") == abbr), None)


def check_exam(r: Report, path: Path, ex: dict) -> None:
    w = rel(path)
    if not check_keys(r, w, ex, EXAM_KEYS, EXAM_REQUIRED):
        return
    if ex.get("schema") != SCHEMA_VERSION:
        r.error(w, f"schema は {SCHEMA_VERSION} にしてください")
    if not isinstance(ex.get("id"), str) or not EXAM_ID_RE.match(ex["id"]):
        r.error(w, f"id が不正です: {ex.get('id')!r}（英小文字・数字をハイフンでつないだもの）")
    elif path.stem != ex["id"]:
        r.error(w, f"ファイル名と id が一致しません（{ex['id']}.json にしてください）")
    if not nonempty_str(ex.get("code")):
        r.error(f"{w}.code", "空です")
    if "name" in ex:
        check_i18n(r, f"{w}.name", ex["name"])
    if "id_prefix" in ex and (not isinstance(ex["id_prefix"], str) or not ID_PREFIX_RE.match(ex["id_prefix"])):
        r.error(f"{w}.id_prefix", f"英小文字で始まる英小文字・数字にしてください: {ex['id_prefix']!r}")
    if "edition" in ex:
        check_edition(r, f"{w}.edition", ex["edition"])

    info = ex.get("exam")
    if check_keys(r, f"{w}.exam", info, EXAM_INFO_KEYS):
        for k in EXAM_INFO_KEYS - {"pass_raw_estimate"}:
            if k in info and not is_int(info[k]):
                r.error(f"{w}.exam.{k}", "整数ではありません")
        p = info.get("pass_raw_estimate")
        if not isinstance(p, (int, float)) or isinstance(p, bool) or not 0 < p <= 1:
            r.error(f"{w}.exam.pass_raw_estimate", "0より大きく1以下の数にしてください")

    domains = ex.get("domains")
    if not isinstance(domains, list) or not domains:
        r.error(f"{w}.domains", "1つ以上の分野が必要です")
    else:
        ids = []
        for i, d in enumerate(domains):
            dw = f"{w}.domains[{i}]"
            if not check_keys(r, dw, d, DOMAIN_KEYS):
                continue
            if not isinstance(d.get("id"), str) or not DOMAIN_RE.match(d["id"]):
                r.error(f"{dw}.id", f"d1, d2, … の形にしてください: {d.get('id')!r}")
            ids.append(d.get("id"))
            if "name" in d:
                check_i18n(r, f"{dw}.name", d["name"])
            if not isinstance(d.get("weight"), (int, float)) or isinstance(d.get("weight"), bool) or d["weight"] <= 0:
                r.error(f"{dw}.weight", "正の数にしてください")
            if not is_int(d.get("mock_items")) or d["mock_items"] < 0:
                r.error(f"{dw}.mock_items", "0以上の整数にしてください")
        for dup, n in Counter(ids).items():
            if n > 1:
                r.error(f"{w}.domains", f"分野ID '{dup}' が重複しています")
        if isinstance(info, dict) and is_int(info.get("questions")):
            total = sum(d.get("mock_items", 0) for d in domains if isinstance(d, dict) and is_int(d.get("mock_items")))
            if total != info["questions"]:
                r.error(f"{w}.domains", f"mock_items の合計（{total}）が exam.questions（{info['questions']}）と一致しません")
        weight = sum(d.get("weight", 0) for d in domains if isinstance(d, dict) and isinstance(d.get("weight"), (int, float)))
        if abs(weight - 100) > 0.5:
            r.warn(f"{w}.domains", f"weight の合計が {weight:g} です（100 になる想定）")

    if "scenarios" in ex:
        check_scenarios(r, f"{w}.scenarios", ex["scenarios"], domains if isinstance(domains, list) else [])

    sources = ex.get("sources")
    if not isinstance(sources, list) or not sources:
        r.error(f"{w}.sources", "1つ以上の出典が必要です")
    else:
        abbrs = []
        for i, s in enumerate(sources):
            sw = f"{w}.sources[{i}]"
            original = isinstance(s, dict) and "kind" in s
            if not check_keys(r, sw, s, EXAM_ORIGINAL_SOURCE_KEYS if original else EXAM_SOURCE_KEYS):
                continue
            abbrs.append(s.get("abbr"))
            if not isinstance(s.get("abbr"), str) or not re.fullmatch(r"[a-z]{2}", s["abbr"]):
                r.error(f"{sw}.abbr", "英小文字2文字にしてください")
            if original:
                if s.get("kind") != "original":
                    r.error(f"{sw}.kind", "original にしてください（取り込んだ出典には kind を書かない）")
            elif not isinstance(s.get("commit"), str) or not COMMIT_RE.match(s["commit"]):
                r.error(f"{sw}.commit", "40桁の commit ハッシュにしてください")
            if s.get("license") != "MIT":
                r.error(f"{sw}.license", "MIT 以外の出典は使えません（AGENTS.md）")
            if not is_int(s.get("questions")) or s["questions"] < 0:
                r.error(f"{sw}.questions", "0以上の整数にしてください")
        for dup, n in Counter(abbrs).items():
            if n > 1:
                r.error(f"{w}.sources", f"abbr '{dup}' が重複しています")


# ---------------------------------------------------------------- 問題ファイル

def check_options(r: Report, where: str, opts, *, expect_ids: list[str] | None = None,
                  rows: bool = False) -> list[str]:
    if not isinstance(opts, list):
        r.error(where, "配列ではありません")
        return []
    if rows and not DROPDOWN_ROWS[0] <= len(opts) <= DROPDOWN_ROWS[1]:
        r.error(where, f"dropdown の行は{DROPDOWN_ROWS[0]}〜{DROPDOWN_ROWS[1]}個にしてください（いま {len(opts)} 個）")
    elif not 2 <= len(opts) <= len(OPTION_IDS):
        r.error(where, f"選択肢は2〜{len(OPTION_IDS)}個にしてください（いま {len(opts)} 個）")
    ids = []
    for i, o in enumerate(opts):
        ow = f"{where}[{i}]"
        if not check_keys(r, ow, o, OPTION_KEYS):
            continue
        ids.append(o.get("id"))
        if i < len(OPTION_IDS) and o.get("id") != OPTION_IDS[i]:
            r.error(f"{ow}.id", f"'{OPTION_IDS[i]}' にしてください（a, b, c, … の順）")
        if "text" in o:
            check_text(r, f"{ow}.text", o["text"])
        if "note" in o:
            check_text(r, f"{ow}.note", o["note"], allow_empty=True)
    if expect_ids is not None and ids != expect_ids:
        r.error(where, f"選択肢の id が en と一致しません（en: {expect_ids}、ja: {ids}）")
    return ids


def check_choices(r: Report, where: str, choices, *, lang: str, expect_ids: list[str] | None = None) -> list[str]:
    """dropdown の答えの一覧（docs/data-format.md の「2-5」）。"""
    if not isinstance(choices, list):
        r.error(where, "配列ではありません")
        return []
    ids = []
    for i, c in enumerate(choices):
        cw = f"{where}[{i}]"
        if not check_keys(r, cw, c, CHOICE_KEYS):
            continue
        ids.append(c.get("id"))
        if not isinstance(c.get("id"), str) or not CHOICE_ID_RE.match(c["id"]):
            r.error(f"{cw}.id", "英小文字で始まり、英小文字・数字・ハイフンだけの2〜24文字にしてください")
        if "text" in c:
            check_text(r, f"{cw}.text", c["text"])
    if len(set(ids)) != len(ids):
        r.error(where, "id が重複しています")
    if expect_ids is not None:
        if ids != expect_ids:
            r.error(where, f"答えの id が en と一致しません（en: {expect_ids}、ja: {ids}）")
    elif "yes" in ids or "no" in ids:
        if ids != ["yes", "no"]:
            r.error(where, "YES/NO の問題の答えは yes・no の2つを、この順番で書いてください")
    elif not DROPDOWN_CHOICES[0] <= len(choices) <= DROPDOWN_CHOICES[1]:
        r.error(where, f"答えは YES/NO（yes・no）か、{DROPDOWN_CHOICES[0]}〜{DROPDOWN_CHOICES[1]}個にしてください（いま {len(choices)} 個）")
    if ids == ["yes", "no"]:
        idx = 1 if lang == "en" else 2
        for i, (c, want) in enumerate(zip(choices, YES_NO)):
            if isinstance(c, dict) and c.get("text") != want[idx]:
                r.error(f"{where}[{i}].text", f"'{want[idx]}' にしてください")
    return ids


def check_question(r: Report, path: Path, q: dict, exams: dict[str, dict], questions_root: Path) -> None:
    w = rel(path)
    if not check_keys(r, w, q, QUESTION_KEYS, QUESTION_REQUIRED):
        return

    if q.get("schema") != SCHEMA_VERSION:
        r.error(f"{w}.schema", f"{SCHEMA_VERSION} にしてください")

    qid, exam_id, domain = q.get("id"), q.get("exam"), q.get("domain")
    exam = exams.get(exam_id) if isinstance(exam_id, str) else None
    if exam is None:
        r.error(f"{w}.exam", f"data/exams/ にない試験です: {exam_id!r}")

    m = ID_RE.match(qid) if isinstance(qid, str) else None
    if not m:
        r.error(f"{w}.id", f"ID の形式が不正です: {qid!r}（docs/data-format.md の「3. ID の決め方」）")
    else:
        if path.name != f"{qid}.json":
            r.error(w, f"ファイル名を {qid}.json にしてください")
        prefix = exam.get("id_prefix") if exam is not None else None
        if isinstance(prefix, str) and m.group(1) != prefix:
            r.error(f"{w}.id", f"{exam_id} の問題は '{prefix}-' で始めてください")

    if exam is not None:
        domain_ids = [d.get("id") for d in exam.get("domains", []) if isinstance(d, dict)]
        if domain not in domain_ids:
            r.error(f"{w}.domain", f"{exam_id} にない分野です: {domain!r}（{', '.join(map(str, domain_ids))}）")
        try:
            parts = path.resolve().relative_to(questions_root.resolve()).parts
        except ValueError:
            parts = ()
        if len(parts) != 3 or parts[0] != exam_id or parts[1] != domain:
            r.error(w, f"置き場所を {exam_id}/{domain}/{path.name} にしてください")

    scenarios = exam.get("scenarios") if exam is not None else None
    if isinstance(scenarios, list):
        sc = next((s for s in scenarios if isinstance(s, dict) and s.get("id") == q.get("scenario")), None)
        if "scenario" not in q:
            r.error(w, f"必須フィールド 'scenario' がありません（{exam_id} はシナリオを持つ試験です）")
        elif sc is None:
            ids = [s.get("id") for s in scenarios if isinstance(s, dict)]
            r.error(f"{w}.scenario", f"{exam_id} にないシナリオです: {q.get('scenario')!r}（{', '.join(map(str, ids))}）")
        elif isinstance(sc.get("domains"), list) and domain not in sc["domains"]:
            r.error(f"{w}.domain", f"シナリオ {sc['id']} の主な分野（{', '.join(sc['domains'])}）にない分野です: {domain!r}")
    elif "scenario" in q and exam is not None:
        r.error(f"{w}.scenario", f"{exam_id} はシナリオを持たない試験です（scenario を書かない）")

    if q.get("subdomain") is not None:
        check_text(r, f"{w}.subdomain", q["subdomain"])
    if q.get("difficulty") not in (1, 2, 3, None) or isinstance(q.get("difficulty"), bool):
        r.error(f"{w}.difficulty", "1・2・3・null のどれかにしてください")
    tags = q.get("tags")
    if not isinstance(tags, list) or not all(nonempty_str(t) for t in tags):
        r.error(f"{w}.tags", "空でない文字列の配列にしてください")

    # en
    en = q.get("en")
    qtype = q.get("type")
    dropdown = qtype == "dropdown"
    en_ids: list[str] = []
    choice_ids: list[str] = []
    if check_keys(r, f"{w}.en", en, EN_KEYS, EN_KEYS if dropdown else EN_KEYS - {"choices"}):
        if "question" in en:
            check_text(r, f"{w}.en.question", en["question"])
        if "explanation" in en:
            check_text(r, f"{w}.en.explanation", en["explanation"], allow_empty=True)
        if dropdown:
            choice_ids = check_choices(r, f"{w}.en.choices", en.get("choices"), lang="en")
        elif "choices" in en:
            r.error(f"{w}.en.choices", "choices は dropdown の問題だけに書きます")
        en_ids = check_options(r, f"{w}.en.options", en.get("options"), rows=dropdown)

    # answer / type / select
    answer, select = q.get("answer"), q.get("select")
    if qtype not in QUESTION_TYPES:
        r.error(f"{w}.type", f"{' / '.join(QUESTION_TYPES)} のどれかにしてください")
    if dropdown:
        if not isinstance(answer, dict) or not all(isinstance(v, str) for v in answer.values()):
            r.error(f"{w}.answer", "dropdown の answer は、行の id から答えの id へのオブジェクトにしてください")
        else:
            if en_ids and sorted(answer) != sorted(en_ids):
                r.error(f"{w}.answer", f"すべての行（{', '.join(en_ids)}）の答えを1つずつ書いてください（いま {', '.join(sorted(answer))}）")
            for row, a in answer.items():
                if choice_ids and a not in choice_ids:
                    r.error(f"{w}.answer", f"行 {row} の答え {a!r} は en.choices にありません")
        answer = sorted(answer) if isinstance(answer, dict) else []  # 下の note の確認では、すべての行を正解として扱う
        if not is_int(select):
            r.error(f"{w}.select", "整数にしてください")
        elif en_ids and select != len(en_ids):
            r.error(w, f"dropdown の問題は select を行の数（{len(en_ids)}）にしてください")
    elif not isinstance(answer, list) or not answer or not all(isinstance(a, str) for a in answer):
        r.error(f"{w}.answer", "選択肢 id の配列にしてください")
        answer = []
    else:
        if len(set(answer)) != len(answer):
            r.error(f"{w}.answer", "id が重複しています")
        for a in answer:
            if en_ids and a not in en_ids:
                r.error(f"{w}.answer", f"en.options にない id です: {a!r}")
    if not dropdown and not is_int(select):
        r.error(f"{w}.select", "整数にしてください")
    elif qtype == "single" and (select != 1 or len(answer) != 1):
        r.error(w, "single の問題は select が 1、answer が1つです")
    elif qtype == "multi":
        if select < 2 or len(answer) != select:
            r.error(w, f"multi の問題は select が2以上で、answer の数（{len(answer)}）と同じです")
        if en_ids and select >= len(en_ids):
            r.error(w, "multi の問題は、選択肢の数が select より多い必要があります")

    if isinstance(en, dict) and en.get("explanation", "") == "" and isinstance(en.get("options"), list):
        notes = {o.get("id"): o.get("note", "") for o in en["options"] if isinstance(o, dict)}
        if any(not nonempty_str(notes.get(a, "")) for a in answer):
            r.error(f"{w}.en", "explanation が空の場合は、正解の選択肢（dropdown ではすべての行）に note が必要です")

    # ja
    ja = q.get("ja")
    if isinstance(ja, dict):
        status = ja.get("status")
        if status not in JA_STATUSES:
            r.error(f"{w}.ja.status", f"{' / '.join(JA_STATUSES)} のどれかにしてください")
        elif status == "todo":
            check_keys(r, f"{w}.ja", ja, JA_KEYS, {"status"})
            if ja.keys() - {"status"}:
                r.warn(f"{w}.ja", "status が todo なのに訳が入っています（訳し終えたら draft にしてください）")
        else:
            if check_keys(r, f"{w}.ja", ja, JA_KEYS, JA_KEYS if dropdown else JA_KEYS - {"choices"}):
                if "question" in ja:
                    check_text(r, f"{w}.ja.question", ja["question"])
                if dropdown:
                    check_choices(r, f"{w}.ja.choices", ja.get("choices"), lang="ja", expect_ids=choice_ids or None)
                elif "choices" in ja:
                    r.error(f"{w}.ja.choices", "choices は dropdown の問題だけに書きます")
                check_options(r, f"{w}.ja.options", ja.get("options"), expect_ids=en_ids or None, rows=dropdown)
                if "explanation" in ja:
                    check_text(r, f"{w}.ja.explanation", ja["explanation"], allow_empty=True)
                if isinstance(en, dict):
                    if nonempty_str(en.get("explanation", "")) and not nonempty_str(ja.get("explanation", "")):
                        r.error(f"{w}.ja.explanation", "en に解説があるので、訳も空にしないでください")
                    en_opts = {o.get("id"): o for o in en.get("options", []) if isinstance(o, dict)}
                    for i, o in enumerate(ja.get("options") or []):
                        if not isinstance(o, dict):
                            continue
                        eo = en_opts.get(o.get("id"), {})
                        if nonempty_str(eo.get("note", "")) and not nonempty_str(o.get("note", "")):
                            r.error(f"{w}.ja.options[{i}].note", "en に note があるので、訳も空にしないでください")
                        if not nonempty_str(eo.get("note", "")) and nonempty_str(o.get("note", "")):
                            r.warn(f"{w}.ja.options[{i}].note", "en に note がないのに訳に note があります")
    else:
        r.error(f"{w}.ja", "オブジェクトではありません（未訳なら {\"status\": \"todo\"}）")

    # supplement（任意。このアプリの作成者による補足）
    if "supplement" in q:
        sup = q["supplement"]
        if check_keys(r, f"{w}.supplement", sup, SUPPLEMENT_KEYS):
            for lang in ("ja", "en"):
                if lang not in sup:
                    continue
                check_text(r, f"{w}.supplement.{lang}", sup[lang])
                if isinstance(sup[lang], str):
                    for ref in OPTION_REF_RE.findall(sup[lang]):
                        if en_ids and ref not in en_ids:
                            r.error(f"{w}.supplement.{lang}", f"{{{ref}}} は en.options にない選択肢です")
            refs_ja = sorted(set(OPTION_REF_RE.findall(sup.get("ja", "") if isinstance(sup.get("ja"), str) else "")))
            refs_en = sorted(set(OPTION_REF_RE.findall(sup.get("en", "") if isinstance(sup.get("en"), str) else "")))
            if refs_ja != refs_en:
                r.warn(f"{w}.supplement", f"ja と en で指している選択肢が違います（ja: {refs_ja}、en: {refs_en}）")

    # doc_gaps（任意。差の ID。ファイルとの対応は check_gap_links）
    if "doc_gaps" in q:
        gaps = q["doc_gaps"]
        if not isinstance(gaps, list) or not gaps or not all(isinstance(g, str) and GAP_ID_RE.match(g) for g in gaps):
            r.error(f"{w}.doc_gaps", "差の ID（G-2.1-a など）を1つ以上持つ配列にしてください（なければ、項目ごと書かない）")
        elif len(set(gaps)) != len(gaps):
            r.error(f"{w}.doc_gaps", "同じ ID が2つあります")

    check_reference_list(r, f"{w}.references", q.get("references"))

    # source
    src = q.get("source")
    s = exam_source(exam, m.group(2)) if m else None
    if exam is not None and m and s is None:
        r.error(f"{w}.id", f"出典の略号 '{m.group(2)}' が data/exams/{exam_id}.json の sources にありません")
    if s is not None and s.get("kind") == "original":
        check_original(r, w, q, src, domain, en)
    elif check_keys(r, f"{w}.source", src, SOURCE_KEYS):
        for k in ("repo", "path", "orig_id"):
            if not nonempty_str(src.get(k)):
                r.error(f"{w}.source.{k}", "空です")
        if src.get("license") != "MIT":
            r.error(f"{w}.source.license", "MIT 以外の出典は使えません")
        if not isinstance(src.get("commit"), str) or not COMMIT_RE.match(src["commit"]):
            r.error(f"{w}.source.commit", "40桁の commit ハッシュにしてください")
        if s is not None:
            if src.get("repo") != s.get("repo"):
                r.error(f"{w}.source.repo", f"'{s.get('repo')}' にしてください（略号 {m.group(2)}）")
            if src.get("commit") != s.get("commit"):
                r.error(f"{w}.source.commit", f"data/exams/{exam_id}.json の commit と一致しません")


def check_reference_list(r: Report, where: str, refs) -> None:
    if not isinstance(refs, list):
        r.error(where, "配列にしてください")
        return
    for i, ref in enumerate(refs):
        rw = f"{where}[{i}]"
        if check_keys(r, rw, ref, REFERENCE_KEYS):
            if "title" in ref:
                check_text(r, f"{rw}.title", ref["title"])
            if not isinstance(ref.get("url"), str) or not ref["url"].startswith("https://"):
                r.error(f"{rw}.url", "https:// で始まる URL にしてください")


def check_doc_gap(r: Report, path: Path, g: dict, exam_id: str) -> None:
    """「注意」のファイル1つ（docs/data-format.md「2-6」）。basis が資料の台帳にあるかは tools/check_ccar_f.py が見る。"""
    w = rel(path)
    if not check_keys(r, w, g, GAP_KEYS):
        return
    if g.get("schema") != SCHEMA_VERSION:
        r.error(f"{w}.schema", f"{SCHEMA_VERSION} にしてください")
    if not isinstance(g.get("id"), str) or not GAP_ID_RE.match(g["id"]):
        r.error(f"{w}.id", f"G-<スキルの番号>-<英小文字1字> にしてください: {g.get('id')!r}")
    elif g["id"] != path.stem:
        r.error(w, f"ファイル名を {g['id']}.json にしてください")
    if g.get("exam") != exam_id:
        r.error(f"{w}.exam", f"フォルダの名前と同じ {exam_id!r} にしてください")
    if g.get("checked") is None or not check_date(r, f"{w}.checked", g["checked"]):
        if g.get("checked") is None:
            r.error(f"{w}.checked", "今の資料で確かめた日（YYYY-MM-DD）を書いてください")
    basis = g.get("basis")
    if not isinstance(basis, list) or not basis or not all(isinstance(b, str) and BASIS_RE.match(b) for b in basis):
        r.error(f"{w}.basis", "資料の番号（S12 など）を1つ以上持つ配列にしてください")
    elif len(set(basis)) != len(basis):
        r.error(f"{w}.basis", "同じ番号が2つあります")
    check_reference_list(r, f"{w}.references", g.get("references"))
    if isinstance(g.get("references"), list) and len(g["references"]) != 1:
        r.error(f"{w}.references", f"1件にしてください（いま {len(g['references'])} 件）")
    if "en" in g:
        check_text(r, f"{w}.en", g["en"])
        n = len(g["en"].split()) if isinstance(g["en"], str) else 0
        if n > GAP_EN_WORDS:
            r.warn(f"{w}.en", f"{n} 語です（約{GAP_EN_WORDS}語まで）")
    ja = g.get("ja")
    status = ja.get("status") if isinstance(ja, dict) else None
    if not check_keys(r, f"{w}.ja", ja, GAP_JA_KEYS, {"status"} if status == "todo" else GAP_JA_KEYS):
        return
    if status not in JA_STATUSES:
        r.error(f"{w}.ja.status", f"{' / '.join(JA_STATUSES)} のどれかにしてください")
    elif status == "todo":
        if "text" in ja:
            r.error(f"{w}.ja", "status が todo のときは text を書かないでください")
    elif "text" in ja:
        check_text(r, f"{w}.ja.text", ja["text"])
        if isinstance(ja["text"], str) and len(ja["text"]) > GAP_JA_CHARS:
            r.warn(f"{w}.ja.text", f"{len(ja['text'])} 字です（約{GAP_JA_CHARS}字まで）")


def check_gap_links(r: Report, ds: Dataset, gaps_dir: Path) -> None:
    """問題の doc_gaps のファイルがあるか、どの問題も使わないファイルが残っていないか。"""
    used: dict[str, set[str]] = {}
    for path, q in ds.questions:
        ids = q.get("doc_gaps") if isinstance(q, dict) else None
        if not isinstance(ids, list) or not isinstance(q.get("exam"), str):
            continue
        for g in ids:
            if not isinstance(g, str):
                continue
            used.setdefault(q["exam"], set()).add(g)
            if g not in ds.doc_gaps.get(q["exam"], {}):
                r.error(f"{rel(path)}.doc_gaps", f"「注意」のファイル {rel(gaps_dir / q['exam'] / (g + '.json'))} がありません")
    for exam_id, gaps in ds.doc_gaps.items():
        for g in sorted(gaps.keys() - used.get(exam_id, set())):
            r.error(rel(gaps_dir / exam_id / f"{g}.json"), "どの問題の doc_gaps にもありません（使わない「注意」は消してください）")


def check_original(r: Report, w: str, q: dict, src, domain, en) -> None:
    """このアプリの作成者が書いた問題（docs/data-format.md の「2-3」）。"""
    if check_keys(r, f"{w}.source", src, ORIGINAL_SOURCE_KEYS):
        if src.get("kind") != "original":
            r.error(f"{w}.source.kind", "original にしてください")
        if src.get("license") != "MIT":
            r.error(f"{w}.source.license", "MIT にしてください")
    m = ORIGINAL_ID_RE.match(q.get("id", ""))
    if not m:
        r.error(f"{w}.id", "自作の問題の ID は <試験の略号>-<出典の略号>-<TS>-<3桁の連番> にしてください（例: ccarf-og-1.2-001）")
    elif domain != f"d{m.group(1)}":
        r.error(f"{w}.id", f"ID の TS（{m.group(1)}.x）と分野（{domain}）が一致しません")
    if isinstance(en, dict) and isinstance(en.get("options"), list):
        for i, o in enumerate(en["options"]):
            if isinstance(o, dict) and not nonempty_str(o.get("note", "")):
                r.error(f"{w}.en.options[{i}].note", "自作の問題では、すべての選択肢に note が必要です")


# ---------------------------------------------------------------- 全体

def load_dataset(r: Report, data_dir: Path, questions_dir: Path, only_exam: str | None = None) -> Dataset:
    exams: dict[str, dict] = {}
    exam_dir = data_dir / "exams"
    if not exam_dir.is_dir():
        r.error(rel(exam_dir), "フォルダがありません")
    else:
        for path in sorted(exam_dir.glob("*.json")):
            ex = load_json(r, path)
            if ex is None:
                continue
            left = unfilled(ex)
            if left:
                # ./dev new-exam で作ったばかりの試験。1つずつのエラー（日付、配分など）は埋めるまで意味がないので、まとめて1件にする
                r.error(rel(path), f"書きかけの試験です。まだ <…> が {len(left)} か所残っています（{'、'.join(left[:3])}"
                                   f"{' …' if len(left) > 3 else ''}）。すべて埋めるまで、検証とビルドは通りません")
                continue
            check_exam(r, path, ex)
            if isinstance(ex, dict) and isinstance(ex.get("id"), str):
                exams[ex["id"]] = ex
        prefixes = Counter(ex.get("id_prefix") for ex in exams.values() if isinstance(ex.get("id_prefix"), str))
        for dup, n in prefixes.items():
            if n > 1:
                r.error(rel(exam_dir), f"id_prefix '{dup}' が複数の試験で使われています")

    questions: list[tuple[Path, dict]] = []
    if questions_dir.is_dir():
        for path in sorted(questions_dir.rglob("*")):
            if path.is_dir():
                continue
            if path.suffix != ".json":
                if path.name not in (".gitkeep",):
                    r.warn(rel(path), "JSON 以外のファイルがあります")
                continue
            if only_exam and path.relative_to(questions_dir).parts[0] != only_exam:
                continue
            q = load_json(r, path)
            if q is not None:
                questions.append((path, q))
    doc_gaps = load_doc_gaps(r, questions_dir.parent / "doc-gaps", exams, only_exam)
    editions = None
    editions_path = data_dir / "editions.json"
    if not editions_path.is_file():
        r.error(rel(editions_path), "ファイルがありません（版を確かめた日。docs/data-format.md「4-3」）")
    else:
        editions = load_json(r, editions_path)
        if editions is not None:
            check_editions(r, editions_path, editions, exams)
    return Dataset(exams, questions, editions, doc_gaps)


def load_doc_gaps(r: Report, gaps_dir: Path, exams: dict[str, dict], only_exam: str | None) -> dict[str, dict[str, dict]]:
    """「注意」のファイルを読んで確かめる。置き場所は、問題フォルダのとなりの doc-gaps/<試験ID>/<差のID>.json。"""
    out: dict[str, dict[str, dict]] = {}
    for path in sorted(p for p in gaps_dir.rglob("*") if p.is_file() and p.name != ".gitkeep"):
        parts = path.relative_to(gaps_dir).parts
        if only_exam and parts[0] != only_exam:
            continue
        if len(parts) != 2 or path.suffix != ".json" or parts[0] not in exams:
            r.error(rel(path), "「注意」は doc-gaps/<試験ID>/<差のID>.json に置いてください")
            continue
        g = load_json(r, path)
        if g is None:
            continue
        check_doc_gap(r, path, g, parts[0])
        if isinstance(g, dict):
            out.setdefault(parts[0], {})[path.stem] = g
    return out


def check_editions(r: Report, path: Path, ed, exams: dict[str, dict]) -> None:
    """版を確かめた日（data/editions.json。docs/data-format.md「4-3」）。
    checked の時点で旧版でない試験は、すべて exams に載っていなければならない（確かめるときに漏らさないため）。"""
    w = rel(path)
    if not check_keys(r, w, ed, EDITIONS_KEYS):
        return
    if ed.get("schema") != 1:
        r.error(f"{w}.schema", f"1 にしてください: {ed.get('schema')!r}")
    checked = ed.get("checked")
    if checked is None or not check_date(r, f"{w}.checked", checked):
        if checked is None:
            r.error(f"{w}.checked", "版を確かめた日（YYYY-MM-DD）を書いてください")
        return
    listed = ed.get("exams")
    if not isinstance(listed, dict) or not listed:
        r.error(f"{w}.exams", "確かめる試験を1つ以上書いてください（試験ID: 試験ガイドの URL）")
        return
    for exam_id, url in listed.items():
        if not (isinstance(url, str) and url.startswith("https://")):
            r.error(f"{w}.exams.{exam_id}", f"試験ガイドの URL（https://）を書いてください: {url!r}")
        if exam_id not in exams:
            r.error(f"{w}.exams.{exam_id}", "data/exams/ にない試験です")
    for exam_id, ex in sorted(exams.items()):
        until = (ex.get("edition") or {}).get("until") if isinstance(ex.get("edition"), dict) else None
        outdated = isinstance(until, str) and until < checked
        if outdated and exam_id in listed:
            r.error(f"{w}.exams.{exam_id}", f"{checked} の時点で旧版（{until} まで）なので、入れないでください")
        if not outdated and exam_id not in listed:
            r.error(f"{w}.exams", f"試験 '{exam_id}' がありません（旧版でない試験は、すべて確かめる対象にします）")


def question_abbr(q: dict) -> str | None:
    m = ID_RE.match(q.get("id")) if isinstance(q.get("id"), str) else None
    return m.group(2) if m else None


def validate(data_dir: Path, questions_dir: Path, *, only_exam: str | None = None,
             strict_counts: bool = False) -> tuple[Report, Dataset]:
    r = Report()
    ds = load_dataset(r, data_dir, questions_dir, only_exam)
    if only_exam and only_exam not in ds.exams:
        r.error(rel(data_dir / "exams"), f"試験 '{only_exam}' がありません（{', '.join(sorted(ds.exams))}）")
    seen: dict[str, Path] = {}
    origin: dict[tuple, Path] = {}
    for path, q in ds.questions:
        check_question(r, path, q, ds.exams, questions_dir)
        if isinstance(q, dict):
            qid = q.get("id")
            if isinstance(qid, str):
                if qid in seen:
                    r.error(rel(path), f"ID '{qid}' が {rel(seen[qid])} と重複しています")
                seen.setdefault(qid, path)
            src = q.get("source")
            if isinstance(src, dict) and "repo" in src:
                # 試験ガイドの版ごとに試験を分けるので、同じ元問題を別の試験に入れるのはよい
                key = (q.get("exam"), src.get("repo"), src.get("orig_id"))
                if key in origin:
                    r.error(rel(path), f"同じ元問題（{key[1]} {key[2]}）が {rel(origin[key])} にもあります")
                origin.setdefault(key, path)

    check_gap_links(r, ds, questions_dir.parent / "doc-gaps")

    for exam_id, ex in ds.exams.items():
        if only_exam and exam_id != only_exam:
            continue
        for s in ex.get("sources", []):
            if not isinstance(s, dict):
                continue
            n = sum(1 for _, q in ds.questions if isinstance(q, dict) and q.get("exam") == exam_id
                    and question_abbr(q) == s.get("abbr"))
            if n != s.get("questions"):
                name = s.get("repo") or f"自作の問題（{s.get('abbr')}）"
                msg = f"{name} の問題数が {n} です（予定は {s.get('questions')}）"
                (r.error if strict_counts else r.warn)(f"data/exams/{exam_id}.json", msg)
    return r, ds


def summarize(ds: Dataset) -> str:
    lines = []
    for exam_id in sorted(ds.exams):
        qs = [q for _, q in ds.questions if isinstance(q, dict) and q.get("exam") == exam_id]
        st = Counter((q.get("ja") or {}).get("status", "?") for q in qs if isinstance(q.get("ja"), dict))
        lines.append(f"  {exam_id}: {len(qs)}問（未訳 {st['todo']}・確認前 {st['draft']}・AI確認済み {st['checked']}"
                     f"・人が確認済み {st['reviewed']}）")
        gaps = ds.doc_gaps.get(exam_id)
        if gaps:
            st = Counter((g.get("ja") or {}).get("status", "?") for g in gaps.values() if isinstance(g.get("ja"), dict))
            lines.append(f"    「注意」 {len(gaps)}件（未訳 {st['todo']}・確認前 {st['draft']}・AI確認済み {st['checked']}"
                         f"・人が確認済み {st['reviewed']}）")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="問題データを検証する")
    ap.add_argument("--data", type=Path, default=ROOT / "data", help="data フォルダ（既定: data）")
    ap.add_argument("--questions", type=Path, default=None, help="問題フォルダ（既定: <data>/questions）")
    ap.add_argument("--exam", help="この試験だけを検証する（試験ID。例: ccdv-f）")
    ap.add_argument("--strict-counts", action="store_true", help="問題数が出典の予定数と違えばエラーにする")
    ap.add_argument("-q", "--quiet", action="store_true", help="警告を表示しない")
    ap.add_argument("--errors-only", action="store_true",
                    help="エラーがなければ何も表示しない（./dev check が、データの間違いをテストの失敗より先に知らせるため）")
    args = ap.parse_args(argv)
    questions_dir = args.questions or args.data / "questions"

    r, ds = validate(args.data, questions_dir, only_exam=args.exam, strict_counts=args.strict_counts)
    if args.errors_only and not r.errors:
        return 0
    if r.warnings and not args.quiet and not args.errors_only:
        print(f"警告 {len(r.warnings)} 件:")
        for m in r.warnings:
            print(f"  ⚠ {m}")
    if r.errors:
        print(f"エラー {len(r.errors)} 件:")
        for m in r.errors:
            print(f"  ✗ {m}")
    print(summarize(ds))
    print("NG" if r.errors else "OK")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
