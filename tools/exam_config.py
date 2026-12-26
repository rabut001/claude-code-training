"""自作の問題の試験ごとの設定（docs/<試験ID>/exam.json）を読む。check_ccar_f.py・fetch_sources.py が使う。

- 「ツールがどう確かめるか」（使ってよい値、語数、問題を読むブランチ）は exam.json、問題IDの略号は data/exams/<試験ID>.json の
  id_prefix にある。試験の名前をコードに書かないので、新しい試験は exam.json を置けば使える（./dev new-exam）。
- exam.json がない試験の名前は、ほかの試験とみなさずにエラー（ConfigError）にする。
- 形は load_exam が確かめる。間違いは1つずつではなく、まとめて知らせる。
"""
from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import EXAM_ID_RE, unfilled  # noqa: E402

# ---- ツールが知っている値。exam.json に書けるのは、この中のものだけ ----
AXES = ("scenario", "setting", "material")
TYPES = ("single", "multi", "dropdown")
PLAN_FORMATS = (1, 2)  # 1：過去の3試験の計画。2：keep・withhold・question・show・gaps のある計画（CCDV-P から）
YES_NO_ASKS = frozenset({"yes-no-effective", "yes-no-valid", "yes-no-adopt"})
DROPDOWN_ASKS = YES_NO_ASKS | {"phase", "actor"}
ASKS = frozenset({"first-step", "most-effective", "root-cause", "best-approach", "evaluate-proposal", "select-n",
                  "binding-constraint", "fails-first", "missing-element"}) | DROPDOWN_ASKS
TRAPS = frozenset({
    # 判断の誤り
    "prompt-instead-of-enforcement", "vague-instruction", "over-engineered", "solves-different-problem",
    "blames-wrong-component", "unreliable-proxy", "suppresses-signal", "shifts-burden", "overreacts-to-failure",
    "more-capacity", "over-privileged", "premature-action", "ignores-constraint", "guesses-instead-of-asking",
    "self-review", "rarer-not-removed", "control-for-other-property", "after-the-fact", "no-tradeoff-claimed",
    # 知識の誤り
    "nonexistent-feature", "wrong-scope", "wrong-mechanism", "false-limitation",
})

KEYS = {"schema", "exam", "plan_format", "questions_ref", "axes", "types", "asks", "banned_traps", "words",
        "first_mentions", "banned_terms"}
OPTIONAL = {"reader"}  # 書かなくてよい項目
DEFAULT_READER = "an engineer who builds and operates production systems on Claude"  # 用紙に入れる、読む役の立場（英語の1句）
WORD_RANGES = {"stem", "option", "dropdown_stem"}          # 目安の [下, 上]
WORD_LIMITS = {"stem_max": "stem", "dropdown_stem_max": "dropdown_stem"}  # 上限（任意）と、対になる目安
REF_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]*$")


class ConfigError(SystemExit):
    """設定の間違い。拾わなければ、メッセージを出して終了コード 1 で終わる。"""


@dataclass(frozen=True)
class Exam:
    """試験ごとの違い（exam.json の中身と、問題IDの略号）。"""
    name: str                       # 試験ID（data/exams/<name>.json、data/questions/<name>/、docs/<name>/）
    prefix: str                     # 問題IDの頭（<prefix>-og-<TS>-<連番>）
    plan_format: int                # 計画の形（PLAN_FORMATS）
    questions_ref: str              # ./dev author-status が問題を読むブランチ
    axes: tuple[str, ...]           # 計画の1問のファイルにある、状況の軸の項目（最初のものでまとめて集計する）
    types: tuple[str, ...]          # 作る問題の型
    asks: frozenset                 # 使う問い方
    banned_traps: frozenset         # この試験で使わない誤りの手口（警告）
    stem_words: tuple[int, int]     # 問題文の語数の目安（警告）
    option_words: tuple[int, int]   # 選択肢の語数の目安（警告）
    dropdown_stem_words: tuple[int, int] | None  # ドロップダウンの問題の問題文の語数の目安（警告）
    stem_max: int | None            # 問題文の語数の上限（警告。目安とは文を分ける）
    dropdown_stem_max: int | None
    first_mentions: tuple[tuple[str, str], ...]  # (名前, 初めて出すときの書き方)
    banned_terms: tuple[tuple[str, str], ...]    # (問題文と選択肢に出さない語, 理由)
    reader: str = DEFAULT_READER    # 計画と英文を確かめる役の立場（用紙に入る）

    @property
    def id_re(self) -> re.Pattern:
        return re.compile(rf"^{re.escape(self.prefix)}-og-([0-9])\.([0-9])-([0-9]{{3}})$")

    @property
    def docs(self) -> str:
        return f"docs/{self.name}"


def configured_exams(root: Path) -> list[str]:
    """exam.json のある試験。"""
    return sorted(p.parent.name for p in (root / "docs").glob("*/exam.json"))


def config_path(root: Path, name: str) -> Path:
    """試験の exam.json の場所。なければエラーにする（中身は確かめない）。"""
    path = root / "docs" / name / "exam.json"
    if not EXAM_ID_RE.match(name) or not path.is_file():
        raise ConfigError(f"試験 {name!r} の設定（docs/{name}/exam.json）がありません。"
                          f"使える試験: {'、'.join(configured_exams(root)) or 'なし'}。新しい試験は ./dev new-exam で作ります")
    return path


def require_exam(root: Path, name: str | None) -> None:
    """--exam がなければエラーにする。既定の試験があると、付け忘れたときに別の試験を確かめて「エラー 0 件」になるため。"""
    if not name:
        raise ConfigError(f"--exam <試験ID> を付けてください。使える試験: {'、'.join(configured_exams(root)) or 'なし'}")


def _names(errs: list[str], conf: dict, key: str, known, *, allow_empty: bool = False) -> list[str]:
    v = conf.get(key)
    if not isinstance(v, list) or not all(isinstance(x, str) for x in v) or (not v and not allow_empty):
        errs.append(f"{key} は{'' if allow_empty else '1つ以上の'}文字列の配列にしてください")
        return []
    if len(set(v)) != len(v):
        errs.append(f"{key} に同じ値が2つあります")
    for x in v:
        if x not in known:
            errs.append(f"{key} の {x!r} は知らない値です（使えるのは {', '.join(sorted(known))}）")
    return v


def _pairs(errs: list[str], conf: dict, key: str, a: str, b: str) -> tuple[tuple[str, str], ...]:
    v = conf.get(key)
    if not isinstance(v, list) or not all(
            isinstance(x, dict) and set(x) == {a, b} and all(isinstance(s, str) and s.strip() for s in x.values()) for x in v):
        errs.append(f"{key} は {{ \"{a}\", \"{b}\" }} の配列にしてください（なければ []）")
        return ()
    return tuple((x[a], x[b]) for x in v)


def _is_count(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def _words(errs: list[str], conf: dict, types: list[str]) -> dict:
    w = conf.get("words")
    if not isinstance(w, dict):
        errs.append("words はオブジェクトにしてください")
        return {}
    for k in sorted(w.keys() - WORD_RANGES - WORD_LIMITS.keys()):
        errs.append(f"words に知らない項目 {k} があります")
    need = {"stem", "option"} | ({"dropdown_stem"} if "dropdown" in types else set())
    for k in sorted(need - w.keys()):
        errs.append(f"words.{k} がありません")
    out = {}
    for k in sorted(w.keys() & WORD_RANGES):
        v = w[k]
        if isinstance(v, list) and len(v) == 2 and all(_is_count(n) for n in v) and v[0] <= v[1]:
            out[k] = tuple(v)
        else:
            errs.append(f"words.{k} は目安の [下, 上]（1以上の整数）にしてください")
    for k in sorted(w.keys() & WORD_LIMITS.keys()):
        base = WORD_LIMITS[k]
        if not _is_count(w[k]):
            errs.append(f"words.{k} は1以上の整数にしてください（上限を決めないときは、項目ごと書かない）")
        elif base not in w:
            errs.append(f"words.{k} を書くときは words.{base} も書いてください")
        elif base in out and w[k] < out[base][1]:
            errs.append(f"words.{k}（{w[k]}）が目安の上（{out[base][1]}）より小さくなっています")
        else:
            out[k] = w[k]
    return out


def _read_json(path: Path, where: str) -> dict:
    try:
        v = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ConfigError(f"{where} を読めません（{e}）") from None
    if not isinstance(v, dict):
        raise ConfigError(f"{where} はオブジェクトにしてください")
    return v


def load_exam(root: Path, name: str) -> Exam:
    """試験の設定を読んで確かめる。間違いがあれば、すべてを並べた ConfigError にする。"""
    where = f"docs/{name}/exam.json"
    conf = _read_json(config_path(root, name), where)
    conf = {k: v for k, v in conf.items() if not k.startswith("_")}  # _comment など
    left = unfilled(conf)
    if left:
        raise ConfigError(f"{where} は書きかけです。まだ <…> が残っています: {'、'.join(left)}")
    errs: list[str] = []
    for k in sorted(KEYS - conf.keys()):
        errs.append(f"{k} がありません")
    for k in sorted(conf.keys() - KEYS - OPTIONAL):
        errs.append(f"知らない項目 {k} があります")
    if conf.get("schema") != 1:
        errs.append("schema は 1 にしてください")
    if conf.get("exam") != name:
        errs.append(f"exam はフォルダの名前と同じ {name!r} にしてください")
    if isinstance(conf.get("plan_format"), bool) or conf.get("plan_format") not in PLAN_FORMATS:
        errs.append(f"plan_format は {' か '.join(map(str, PLAN_FORMATS))} にしてください")
    if not isinstance(conf.get("questions_ref"), str) or not REF_RE.match(conf["questions_ref"]):
        errs.append("questions_ref は問題を読むブランチの名前にしてください")
    axes = _names(errs, conf, "axes", AXES)
    if "scenario" in axes[1:]:
        errs.append("axes の scenario は最初に書いてください")
    types = _names(errs, conf, "types", TYPES)
    asks = _names(errs, conf, "asks", ASKS)
    if "multi" in types and "select-n" not in asks:
        errs.append("types に multi があるので、asks に select-n を入れてください")
    if "dropdown" in types and not DROPDOWN_ASKS & set(asks):
        errs.append(f"types に dropdown があるので、asks に {', '.join(sorted(DROPDOWN_ASKS))} のどれかを入れてください")
    banned_traps = _names(errs, conf, "banned_traps", TRAPS, allow_empty=True)
    words = _words(errs, conf, types)
    first_mentions = _pairs(errs, conf, "first_mentions", "term", "write")
    for term, write in first_mentions:
        if term not in write:
            errs.append(f"first_mentions の write には、term（{term!r}）をそのまま入れてください")
    banned_terms = _pairs(errs, conf, "banned_terms", "term", "why")

    reader = conf.get("reader", DEFAULT_READER)
    if not isinstance(reader, str) or not reader.strip() or "\n" in reader:
        errs.append("reader は、確かめる役の立場を書いた英語の1句にしてください（例: an engineer who …）")

    exam_file = f"data/exams/{name}.json"
    prefix = _read_json(root / exam_file, exam_file).get("id_prefix")
    if not isinstance(prefix, str) or not prefix or unfilled(prefix):
        errs.append(f"{exam_file} の id_prefix（問題IDの略号）がまだありません")
    if errs:
        raise ConfigError("\n".join([f"{where} に間違いがあります:"] + [f"- {e}" for e in errs]))
    return Exam(name=name, prefix=prefix, plan_format=conf["plan_format"], questions_ref=conf["questions_ref"],
                axes=tuple(axes), types=tuple(types), asks=frozenset(asks), banned_traps=frozenset(banned_traps),
                stem_words=words["stem"], option_words=words["option"], dropdown_stem_words=words.get("dropdown_stem"),
                stem_max=words.get("stem_max"), dropdown_stem_max=words.get("dropdown_stem_max"),
                first_mentions=first_mentions, banned_terms=banned_terms, reader=reader)
