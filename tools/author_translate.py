#!/usr/bin/env python3
"""自作の問題の和訳の、受け渡しと確認の道具（手順は docs/authoring/translation.md）。

ふつうは ./dev translate から使う（git からの取り出しは dev がする）:
    ./dev translate verify <指示書>                              取り込む前に、決めた所だけが変わっているかを確かめる
    ./dev translate check <指示書>｜<試験ID> --ids <ID,…>          和訳の中身を機械で確かめる（いまのフォルダのファイル）
    ./dev translate diff <前> <後> <指示書>｜<試験ID> --ids <ID,…>  変わった欄だけを、英文・前の訳・今の訳で出す

--ids には、問題ID（略号を省いた 1.1-001 でもよい）と、「注意」の差のID（G-2.1-a）を書ける。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from author_task import Task, load_task, without_codex_parts  # noqa: E402
from exam_config import load_exam  # noqa: E402
from validate import GAP_ID_RE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = "docs/glossary.md"


def targets(root: Path, what: str, ids: str | None) -> list[str]:
    """対象のファイル。指示書なら「渡すファイル」、試験ID なら --ids から作る。"""
    if what.endswith(".md"):
        if ids:
            raise SystemExit("--ids は、試験ID を渡すときだけ使えます")
        return list(load_task(root / what).files)
    ex = load_exam(root, what)
    out = []
    for x in filter(None, (i.strip() for i in (ids or "").split(","))):
        if GAP_ID_RE.match(x):
            out.append(f"data/doc-gaps/{what}/{x}.json")
            continue
        iid = x if x.startswith(f"{ex.prefix}-") else f"{ex.prefix}-og-{x}"
        m = ex.id_re.match(iid)
        if not m:
            raise SystemExit(f"問題ID か差のID の形が違います: {x}")
        out.append(f"data/questions/{what}/d{m.group(1)}/{iid}.json")
    if not out:
        raise SystemExit("--ids に、問題ID か差のID を書いてください")
    return out


def read(path: Path):
    """JSON を読む。なければ None、壊れていれば ValueError。"""
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def lang_fields(d: dict, lang: str) -> dict[str, str]:
    """問題か「注意」の、1つの言語の文を {欄: 文} にする。欄の名前は、直しの指示書の表と同じ。"""
    v = d.get(lang)
    if lang == "en" and isinstance(v, str):  # 「注意」
        return {"text": v}
    if not isinstance(v, dict):
        return {}
    out = {k: v[k] for k in ("question", "text") if k in v}
    out |= {f"choices.{c.get('id')}": c.get("text", "") for c in v.get("choices") or []}
    for o in v.get("options") or []:
        out |= {f"{o.get('id')}.text": o.get("text", ""), f"{o.get('id')}.note": o.get("note", "")}
    if "explanation" in v:
        out["explanation"] = v["explanation"]
    return out


def ja_status(d: dict) -> str:
    return (d.get("ja") or {}).get("status", "?") if isinstance(d.get("ja"), dict) else "?"


def changed_fields(a: dict, b: dict) -> list[str]:
    """2つの版の間で変わった欄。英文と訳は欄ごと、ほかはキーの名前。"""
    out = []
    for lang in ("en", "ja"):
        x, y = lang_fields(a, lang), lang_fields(b, lang)
        names = [k for k in {**x, **y} if x.get(k) != y.get(k)]
        if a.get(lang) != b.get(lang):
            out += [f"{lang}.{k}" for k in names]
            if lang == "ja" and ja_status(a) != ja_status(b):
                out.append(f"ja.status（{ja_status(a)} → {ja_status(b)}）")
            elif not names:
                out.append(lang)
    return out + [k for k in {**a, **b} if k not in ("en", "ja") and a.get(k) != b.get(k)]


# ---------------------------------------------------------------- 取り込む前の確認

def verify(root: Path, task_path: str, snap: Path, *, merged: bool) -> tuple[bool, list[str]]:
    """snap（dev が作る。handed・base・codex・own の写しと changed.txt）を比べる。(取り込んでよいか, 表示の行) を返す。

    handed は渡したときのコミット、base は Codex が最後に取り込んだ app/* のコミット、codex と own はそれぞれの今のコミット。
    base と比べるので、Codex が取り込んだ app/* の分は、Codex の変更に数えない。
    """
    task: Task = load_task(root / task_path)
    listed = set(task.files)
    changed = [line.split("\t", 1) for line in (snap / "changed.txt").read_text(encoding="utf-8").splitlines() if line]
    bad, untranslated, own = [], [], []
    if not merged:
        bad.append(f"Codex のブランチ {task.branch} に、渡したときのコミット（{task.commit}）が入っていません")
    if not changed:  # 取り込んだあとでは、自分の側の変更は訳そのものなので、比べない
        return False, [f"{task.branch} に、まだ取り込んでいない変更がありません（もう取り込んだか、Codex がコミットしていません）"]
    for kind, path in changed:
        if path == GLOSSARY and kind == "M":
            continue
        if path == task_path and kind == "M":
            a, b = ((snap / side / path).read_text(encoding="utf-8") for side in ("base", "codex"))
            if without_codex_parts(a) != without_codex_parts(b):
                bad.append(f"{path}: 「状態」と「作業メモ」のほかが変わっています")
            continue
        if path not in listed or kind != "M":
            bad.append(f"{path}: 渡していないファイルが変わっています（{ {'A': '追加', 'D': '削除', 'M': '変更'}.get(kind, kind)}）"
                       if path not in listed else f"{path}: ファイルが{ {'A': '追加', 'D': '削除'}.get(kind, '別の種類に変更')}されています")
            continue
        try:
            a, b = read(snap / "base" / path), read(snap / "codex" / path)
        except ValueError as e:
            bad.append(f"{path}: JSON として読めません（{e}）")
            continue
        name = Path(path).stem
        other = [f for f in changed_fields({**a, "ja": None}, {**b, "ja": None})]
        if other:
            bad.append(f"{name}: ja のほかが変わっています（{'、'.join(other)}）")
        if a.get("ja") != b.get("ja") and ja_status(b) != "draft":
            bad.append(f"{name}: ja.status が {ja_status(b)} です（Codex が付けるのは draft だけ）")
    for path in task.files:
        try:
            handed, mine, theirs = (read(snap / side / path) for side in ("handed", "own", "codex"))
        except ValueError:
            continue  # 上で知らせている
        name = Path(path).stem
        if handed is None:
            bad.append(f"{path}: 渡したときのコミットにありません")
        elif mine is None:
            own.append(f"{name}: 自分の側で消えています")
        elif mine != handed:
            own.append(f"{name}: {'、'.join(changed_fields(handed, mine))}")
        if theirs is not None and ja_status(theirs) == "todo":
            untranslated.append(name)
    task_now, task_then = snap / "own" / task_path, snap / "base" / task_path
    if task_now.is_file() and task_then.is_file() and task_now.read_text(encoding="utf-8") != task_then.read_text(encoding="utf-8"):
        own.append(f"{task_path}: Codex が取り込んだあとで、指示書が変わっています")
    out = [f"Codex の側（{task.branch}）：" + (f"エラー {len(bad)} 件。そのままは取り込まないでください（docs/authoring/translation.md の「3」）" if bad else "決めた所だけが変わっています")]
    out += [f"  - {x}" for x in bad]
    out.append(f"自分の側（{task.app}）：" + (f"渡したあとで {len(own)} 件変わっています。控えて、取り込んだあとに訳を直しに出してください"
                                        if own else "渡したファイルは変わっていません"))
    out += [f"  - {x}" for x in own]
    if untranslated:
        out.append(f"まだ訳していないもの：{len(untranslated)} 件（{', '.join(untranslated)}）")
    return not bad, out


# ---------------------------------------------------------------- 和訳の中身の確認

CODE_RE = re.compile(r"`[^`]*`")
CJK = r"[ぁ-んァ-ヶー一-龥々]"
HALF_PUNCT_RE = re.compile(rf".{{0,6}}(?:{CJK}[,.;:!?](?![A-Za-z0-9])|[,;:!?]{CJK}).{{0,6}}")
UNIT_SPACE_RE = re.compile(r"[0-9]\s+(?:件|分|秒|時間|日|週|か月|年|人|回|%|％|倍|ドル|円|ページ|個|行|つ|トークン)")
POLITE_END_RE = re.compile(r"(?:です|ます|でした|ました|ません|ください|でしょう)(?:か)?。[」）)]*$")
POLITE_RE = re.compile(r"(?:です|ます|でした|ました|ません)。?$")
QUESTION_END_RE = re.compile(r"(?:？|ください。)(?:[（(][^（）()]*[）)])?$")
# 避ける言い方（docs/translation-guide.md の「1」「2-1」「4」）
AVOID = (
    (re.compile(r"を可能に(?:する|し)"), "「〜できる状態にする」にする（2-1）"),
    (re.compile(r"(?:せずに|しなくて|なくて)済"), "英文にない評価（1）"),
    (re.compile(r"しなくてよく|しなくても?よくな"), "英文にない評価（1）"),
    (re.compile(r"ようやく"), "英文にない評価（1）"),
    (re.compile(r"リポジトリー|ディレクトリー|レイテンシー|アーキテクチャー|コンテナー|プロキシー"), "長音を付けない（4）"),
    (re.compile(r"(?:サーバ|ユーザ|パラメータ|セキュリティ|ライブラリ|フォルダ|ブラウザ)(?!ー|[ァ-ヶ])"), "長音を付ける（4）"),
)
ONLY_JA_RE = re.compile(r"(?<!どれ)(?<!これ)(?<!それ)(?<!できる)だけ(?!で(?:は)?な[くい])|しか(?!し|も|る|け|ら)|のみ(?!な)")
ONLY_EN_RE = re.compile(r"\b(?:only|just|solely|merely|alone|exclusively|sole|purely|simply|single|nothing (?:but|else|more)|no (?:\w+ ){0,3}(?:other|except|but|more)"
                        r"|except|rather than|as (?:much|many|long|little|few)|whenever|enough|limited to|restrict\w*|limit\w*|at least|by itself|by themselves|on its own|on their own)\b", re.I)
NUM_WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
                                        "sixteen seventeen eighteen nineteen".split())} | {
    w: i * 10 for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety hundred".split(), 2)} | {
    w: i for i, w in enumerate("january february march april may june july august september october november december".split(), 1)} | {
    w: n for n, names in {1: "once first weekly", 2: "twice double doubles doubled half second both pair either neither fortnight",
                          3: "third thirds triple triples tripled", 4: "fourth quarter quarters", 5: "fifth", 10: "tenth tenfold", 12: "dozen"}.items()
    for w in names.split()}
SCALE = {"thousand": 1e3, "million": 1e6, "billion": 1e9, "K": 1e3, "k": 1e3, "M": 1e6, "B": 1e9, "千": 1e3, "万": 1e4, "億": 1e8}
EN_NUM_RE = re.compile(r"(?<![A-Za-z])(\d[\d,]*(?:\.\d+)?)(?:[\s-]?(thousand|million|billion)\b|([KkMB])\b)?")
JA_PART = r"\d[\d,]*(?:\.\d+)?"
JA_NUM_RE = re.compile(rf"(?<![A-Za-z])(?:({JA_PART})億)?(?:({JA_PART})万)?(?:({JA_PART})(千|[KkMB]\b|[KkM](?={CJK}))?)?")


def prose(text: str) -> str:
    return CODE_RE.sub(" ", text)


def norm(value: float) -> str:
    return f"{value:.6f}".rstrip("0").rstrip(".")


def numbers_en(text: str) -> tuple[set[str], set[str], set[str]]:
    """英文の (数字で書いた数, 訳にあってもよい数, 単位を後ろの数と共にする数の候補)。

    2つ目は、単語で書いた数（two、twice、March など）。3つ目は、"from 2.0 to 2.3 billion" の 2.0 のように、
    訳では20億と書かれうるもの（{2: 20億} の対応を "2=2000000000" の形で持つ）。
    """
    text = prose(text)
    digits, shared = set(), set()
    found = EN_NUM_RE.findall(text)
    scales = {SCALE[a or b] for _, a, b in found if a or b}
    for n, a, b in found:
        value = float(n.replace(",", ""))
        digits.add(norm(value * SCALE.get(a or b, 1)))
        if not (a or b):
            shared |= {f"{norm(value)}={norm(value * s)}" for s in scales}
    spelled, tokens = set(), re.findall(r"[a-z]+", text.lower())
    for w, after in zip(tokens, [*tokens[1:], ""]):
        if w in NUM_WORDS:
            spelled.add(norm(NUM_WORDS[w]))
            if w.endswith("ty") and 0 < NUM_WORDS.get(after, 0) < 10:
                spelled.add(norm(NUM_WORDS[w] + NUM_WORDS[after]))  # twenty-six
    return digits, spelled, shared


def numbers_ja(text: str) -> set[str]:
    """訳の数。1億5,000万 のように単位をまたぐものは、1つの数として読む。"""
    out = set()
    for parts in JA_NUM_RE.findall(prose(text)):
        oku, man, rest, unit = parts
        if oku or man or rest:
            num = lambda v: float(v.replace(",", "")) if v else 0.0  # noqa: E731
            out.add(norm(num(oku) * 1e8 + num(man) * 1e4 + num(rest) * SCALE.get(unit, 1)))
    return out


def length(text: str) -> int:
    """訳の長さの比べ方。バッククォートの記号を除いた文字数（英語も日本語も。コードの中身は数える）。"""
    return len(text.replace("`", ""))


def check_field(name: str, en: str, ja: str) -> list[tuple[str, str]]:
    """1つの欄の [(種類, 中身)]。"""
    if not ja.strip():
        return [("空の欄", "英文はあるのに訳が空")] if en.strip() else []
    out = []
    a, b = Counter(CODE_RE.findall(en)), Counter(CODE_RE.findall(ja))
    if a != b:
        diff = [f"{c} が英文 {a[c]}、訳 {b[c]}" for c in {**a, **b} if a[c] != b[c]]
        out.append(("バッククォート", "、".join(diff)))
    digits, spelled, shared = numbers_en(en)
    got = numbers_ja(ja)
    same = [x.split("=") for x in shared if x.split("=")[1] in got]
    lost = digits - got - {a for a, _ in same}
    if lost:
        out.append(("数値", f"英文の {', '.join(sorted(lost))} が訳にない"))
    extra = got - digits - spelled - {b for _, b in same} - {"1"}  # 1 は「1日あたり」「1つ」など、英文に数がなくても出る
    if extra:
        out.append(("数値", f"訳の {', '.join(sorted(extra))} が英文にない"))
    text = prose(ja)
    out += [("半角の句読点", f"「{m.strip()}」") for m in HALF_PUNCT_RE.findall(text)]
    out += [("数字と単位の空白", f"「{m}」") for m in UNIT_SPACE_RE.findall(text)]
    for pat, why in AVOID:
        out += [("避ける言い方", f"「{m.group(0)}」：{why}") for m in pat.finditer(text)]
    m = ONLY_JA_RE.search(text)
    if m and not ONLY_EN_RE.search(en):
        out.append(("英文にない「だけ」「しか」", f"「{text[max(0, m.start() - 12):m.end() + 6].strip()}」"))
    tail = ja.strip()
    if name.endswith(".text"):
        if tail.endswith("。"):
            out.append(("文末", "選択肢が「。」で終わっている"))
        if POLITE_RE.search(tail):
            out.append(("文末", f"選択肢が敬体（「{tail[-10:]}」）"))
    elif (name.endswith(".note") or name in ("explanation", "text")) and not POLITE_END_RE.search(tail):
        out.append(("文末", f"です・ます調と「。」で終わっていない（「{tail[-10:]}」）"))
    return out


def check_item(d: dict) -> list[tuple[str, str, str]]:
    """1つの問題か「注意」の [(欄, 種類, 中身)]。"""
    en, ja = lang_fields(d, "en"), lang_fields(d, "ja")
    out = []
    for name, text in en.items():
        out += [(name, kind, msg) for kind, msg in check_field(name, text, ja.get(name, ""))]
    if d.get("type") in ("single", "multi") and not QUESTION_END_RE.search(ja.get("question", "").strip()):
        out.append(("question", "文末", f"問いが「？」か「ください。」で終わっていない（「{ja.get('question', '')[-10:]}」）"))
    if "choices.yes" in en:
        if (ja.get("choices.yes"), ja.get("choices.no")) != ("Yes", "No"):
            out.append(("choices", "Yes・No", "答えの名前は Yes・No のままにする"))
        out += [(name, "Yes・No", "「はい」「いいえ」でなく Yes・No と書く") for name, text in ja.items() if re.search(r"「?(?:はい|いいえ)」", text)]
    return out


def balance(items: list[dict]) -> list[str]:
    """1つ選ぶ問題の、選択肢の長さの比と、正解がいちばん長い割合（translation.md の「7」の5）。"""
    ratio, longest, n = defaultdict(list), Counter(), 0
    for q in items:
        if q.get("type") != "single":
            continue
        en = {o["id"]: length(o["text"]) for o in q["en"]["options"]}
        ja = {o["id"]: length(o["text"]) for o in q["ja"].get("options") or []}
        if en.keys() != ja.keys() or not all(en.values()):
            continue
        n += 1
        a = q["answer"][0]
        for i in en:
            ratio[i == a].append(ja[i] / en[i])
        for lang, size in (("ja", ja), ("en", en)):
            longest[lang] += all(size[a] > size[i] for i in size if i != a)
    if not n:
        return ["選択肢の長さ：訳した1つ選ぶ問題がありません"]
    right, wrong = (sum(ratio[k]) / len(ratio[k]) for k in (True, False))
    gap, more = (right / wrong - 1) * 100, (longest["ja"] - longest["en"]) / n * 100
    small = "（10問より少ないので参考）" if n < 10 else ""
    return [f"選択肢の長さ（1つ選ぶ問題 {n} 問の累計。バッククォートを除いた文字数）{small}",
            f"  日本語÷英語の平均：正解 {right:.3f}、誤り {wrong:.3f}（差 {gap:+.1f}%。目安は±6%）" + ("  ← 目安の外" if abs(gap) > 6 else ""),
            f"  正解がいちばん長い：日本語 {longest['ja']}／{n}、英語 {longest['en']}／{n}（{more:+.0f}ポイント。目安は+15まで）"
            + ("  ← 目安の外" if more > 15 else "")]


def check(root: Path, files: list[str]) -> list[str]:
    out, items, todo, count = [], [], [], Counter()
    for f in files:
        d = read(root / f)
        name = Path(f).stem
        if d is None:
            raise SystemExit(f"ファイルがありません: {f}")
        if ja_status(d) == "todo":
            todo.append(name)
            continue
        items.append(d)
        for field, kind, msg in check_item(d):
            count[kind] += 1
            out.append(f"{name}  {field}  {kind}：{msg}")
    head = f"訳した {len(items)} 件を見ました。" + (f"見つかった所 {sum(count.values())}（" + "、".join(f"{k} {n}" for k, n in count.most_common()) + "）"
                                        if count else "見つかった所はありません")
    return [*out, "", head, *([f"まだ訳していないもの：{', '.join(todo)}"] if todo else []), *balance(items)]


# ---------------------------------------------------------------- 変わった欄

def diff(snap: Path) -> list[str]:
    out, n = [], 0
    for f in (snap / "files.txt").read_text(encoding="utf-8").split():
        a, b = read(snap / "before" / f), read(snap / "after" / f)
        name = Path(f).stem
        if a is None or b is None:
            out += [f"## {name}", "", f"{'前' if a is None else '後'}のコミットにありません", ""]
            continue
        fields = changed_fields(a, b)
        if not fields:
            continue
        n += 1
        out += [f"## {name}（{'、'.join(fields)}）", ""]
        en_a, en_b, ja_a, ja_b = lang_fields(a, "en"), lang_fields(b, "en"), lang_fields(a, "ja"), lang_fields(b, "ja")
        for k in {**en_a, **en_b, **ja_a, **ja_b}:
            if en_a.get(k) == en_b.get(k) and ja_a.get(k) == ja_b.get(k):
                continue
            out.append(f"### {k}")
            if en_a.get(k) != en_b.get(k):
                out += [f"- 前の英文：{en_a.get(k, '（なし）')}", f"- 今の英文：{en_b.get(k, '（なし）')}"]
            else:
                out.append(f"- 英文：{en_b.get(k, '（なし）')}")
            if ja_a.get(k) == ja_b.get(k):
                out.append(f"- 訳（変わっていない）：{ja_b.get(k, '（なし）')}")
            else:
                out += [f"- 前の訳：{ja_a.get(k, '（なし）')}", f"- 今の訳：{ja_b.get(k, '（なし）')}"]
            out.append("")
        sup_a, sup_b = a.get("supplement") or {}, b.get("supplement") or {}
        if sup_a != sup_b:
            out += [f"### supplement（{k}）\n- 前：{sup_a.get(k, '（なし）')}\n- 今：{sup_b.get(k, '（なし）')}\n" for k in ("ja", "en")
                    if sup_a.get(k) != sup_b.get(k)]
    return [*out, f"変わったのは {n} 件です"]


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(prog="./dev translate", description="自作の問題の和訳の受け渡しと確認")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("info", help="指示書の試験ID・ブランチ・取り込むブランチ・コミットを1行ずつ出す（dev が使う）").add_argument("task")
    for name in ("files", "check"):
        p = sub.add_parser(name)
        p.add_argument("what", help="指示書か、試験ID")
        p.add_argument("--ids")
    p = sub.add_parser("verify")
    p.add_argument("task")
    p.add_argument("snapshot", type=Path)
    p.add_argument("--not-merged", action="store_true")
    sub.add_parser("diff").add_argument("snapshot", type=Path)
    args = ap.parse_args(argv)
    if args.cmd == "info":
        t = load_task(root / args.task)
        print("\n".join((t.exam, t.branch, t.app, t.commit)))
    elif args.cmd == "files":
        print("\n".join(targets(root, args.what, args.ids)))
    elif args.cmd == "check":
        print("\n".join(check(root, targets(root, args.what, args.ids))))
    elif args.cmd == "diff":
        print("\n".join(diff(root / args.snapshot)))
    else:
        ok, lines = verify(root, args.task, root / args.snapshot, merged=not args.not_merged)
        print("\n".join(lines))
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
