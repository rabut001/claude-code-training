#!/usr/bin/env python3
"""自作の問題のレビューの道具（plan_format 2 の試験。手順は docs/authoring/ の plan-loop.md・review.md）。

ふつうは ./dev review から使う（git の確認と、サブエージェントの記録を探すのは dev がする）:
    ./dev review plan-sheets <試験ID> <スキル> --ids <ID,…> [--round 2]   計画の確認の用紙3枚と鍵を作る
    ./dev review plan-show <試験ID> <スキル> [--round 2]                 計画の確認の返事を、指摘のある問題だけ出す
    ./dev review sheets <試験ID> <バッチ> <回> --ids <ID,…>              英文の用紙4枚と鍵を作る
    ./dev review again <試験ID> <バッチ> <回> --ids <ID,…>               現場の確認役の2回目の用紙を作る
    ./dev review save <用紙> <サブエージェントのID か 返事のファイル>      返事を確かめて、用紙のとなりに保存する
    ./dev review show <試験ID> <バッチ> <回>                             返事を集め、指摘のある問題だけ出す
    ./dev review verdict <試験ID> <バッチ> <回> pass|fix|drop <ID,…>      判定を verdicts.json に書く

問題ID は、試験の略号と出典の略号を省いて 1.1-001 と書いてもよい。
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import author_likeness as like  # noqa: E402
import check_ccar_f as cc  # noqa: E402
from exam_config import DEFAULT_READER, Exam, load_exam  # noqa: E402

ROOT = cc.ROOT
TEMPLATES = "docs/authoring/templates/review"
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.-]*$")
LABEL_RE = re.compile(r"^### (Q[0-9]+)$", re.M)
WHYS = ("principle", "shape", "guess")
IDS_HELP = "問題ID（カンマ区切り。1.1-001 と略してもよい）"
REALISM = cc.REALISM_CHECKS
DESIGN = ("simpler_fix", "numbers", "follows")
PLAN = REALISM + ("loophole",)
# 選択肢だけの用紙。なぜ選んだかを3つから選ばせる（計画の確認の用紙と同じ分け方）
OPTIONS_ONLY = """# Options without questions

Each block below lists only the answer options of a multiple-choice question; the question itself is hidden.
Guess which option is the correct answer (or which options, if the block says to choose more than one), using only the options themselves.
Some blocks list numbered rows and a list of answers instead of options. For those, guess one answer from the list for every row.

For each block, give your confidence from 1 (guess) to 5 (certain), and say in "why" what made you pick it. Use exactly one of these words:

- `principle` — it is what good practice says
- `shape` — it stands out: more specific, more complete, or the others are weak
- `guess` — neither

Then explain in "reason" in one sentence.

Work only from the text below. Do not read files or search for anything.

Reply with a single JSON object, with no other text:

{"Q1": {"choice": ["<letter>"], "confidence": 2, "why": "principle", "reason": "..."},
 "Q2": {"choice": {"1": "Yes", "2": "No", "3": "No", "4": "Yes"}, "confidence": 2, "why": "guess", "reason": "..."}}
"""


def fail(msg: str):
    raise SystemExit(msg.replace(f"{ROOT}/", ""))  # コンテナの中のパス（/work/…）を、リポジトリからの相対にする


def exam_v2(root: Path, name: str) -> Exam:
    ex = load_exam(root, name)
    if ex.plan_format != 2:
        fail(f"{name} は plan_format が 1 の試験です。用紙は tools/check_ccar_f.py の --blind と --realism で作ります（docs/{name}/）")
    return ex


def full_ids(ex: Exam, text: str) -> list[str]:
    """カンマ区切りの問題ID。1.1-001 のように、略号を省いたものも受ける。"""
    out = []
    for x in filter(None, (i.strip() for i in text.split(","))):
        iid = x if x.startswith(f"{ex.prefix}-") else f"{ex.prefix}-og-{x}"
        if not ex.id_re.match(iid):
            fail(f"問題ID の形が違います: {x}（{ex.prefix}-og-1.1-001 か 1.1-001）")
        if iid in out:
            fail(f"問題ID が2回あります: {iid}")
        out.append(iid)
    return out or fail("問題ID がありません")


def template_blocks(root: Path, name: str) -> list[str]:
    """ひな形（docs/authoring/templates/review/）の ---8<--- に挟まれた文。"""
    text = (root / TEMPLATES / name).read_text(encoding="utf-8")
    parts = re.split(r"^---8<---$", text, flags=re.M)
    return [x.strip("\n") for x in parts[1::2]]


def sheet_head(root: Path, name: str, block: int = 0, reader: str = DEFAULT_READER) -> str:
    """用紙の、最初の問題（### Q1）より前の文。<reader> には、読む役の立場（exam.json の reader）を入れる。"""
    blocks = template_blocks(root, name)
    if len(blocks) <= block or "### Q1" not in blocks[block]:
        fail(f"{TEMPLATES}/{name} に、---8<--- で挟んだ {block + 1} つ目の用紙（### Q1 のあるもの）がありません")
    return blocks[block].split("### Q1")[0].rstrip("\n").replace("<reader>", reader) + "\n"


def new_folder(path: Path) -> None:
    """用紙のフォルダ。前の回の用紙や返事に上書きしない。"""
    if path.exists() and any(path.iterdir()):
        fail(f"もう用紙があります: {path}\n前の回のものに上書きしません。直したあとの用紙は、回（round）の数を1つ増やして作ってください。"
             "作り直すときは、中身を確かめてから、フォルダを消してください")
    path.mkdir(parents=True, exist_ok=True)


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        fail(f"{path} を読めません（{e}）")


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def errors_about(root: Path, ex: Exam, ids: list[str], *, plan_only: bool = False) -> list[str]:
    """確認ツールのエラーのうち、対象の問題と、その「注意」のもの。

    plan_only では計画だけを見る。筋を替える直しでは計画を先に直すので、まだ直していない英文との違いで止めない。
    """
    folder = root / "data" / "questions"
    r, _ = cc.run(root, folder / "(計画だけを見る)" if plan_only else folder, None, exam=ex.name)
    names = list(ids)
    if not plan_only:
        for q in cc.load_questions(folder, ex.name, ids):
            names += [f"doc-gaps {g}" for g in q.get("doc_gaps") or []]
    return [e for e in r.errors if any(n in e for n in names)]


# ---------------------------------------------------------------- 用紙：計画の確認

def plan_dir(root: Path, ex: Exam, name: str, rnd: int) -> Path:
    return root / ".cache" / ex.name / "plan-check" / (name if rnd == 1 else f"{name}-r{rnd}")


def plan_key_path(out: Path) -> Path:
    return out.parent / f"{out.name}-key.json"  # 確認役が開くフォルダの外に置く


def make_plan_sheets(root: Path, ex: Exam, name: str, rnd: int, ids: list[str]) -> Path:
    plans = []
    for iid in ids:
        path = root / ex.docs / "plan" / f"d{ex.id_re.match(iid).group(1)}" / f"{iid}.json"
        if not path.is_file():
            fail(f"計画がありません: {path.relative_to(root)}")
        plans.append(read_json(path))
    old = [p["id"] for p in plans if cc.CARRIED in p]
    if old:
        fail(f"旧版の形のままの計画です: {', '.join(old)}\n計画から直す問題は、今の形（docs/authoring/plan.md の「5」）に書き直し、"
             f"{cc.CARRIED} を消してから用紙を作ってください")
    bad = errors_about(root, ex, ids, plan_only=True)
    if bad:
        fail("\n".join(["計画にエラーがあります。直してから用紙を作ってください:"] + [f"- {e}" for e in bad]))
    out = plan_dir(root, ex, name, rnd)
    new_folder(out)
    rng = random.Random(f"{ex.name}:{name}:{rnd}")
    rng.shuffle(plans)
    sheets = [[sheet_head(root, "plan-check.md", i, ex.reader)] for i in range(3)]
    key = {}
    for n, p in enumerate(plans, 1):
        label = f"### Q{n}\n\n"
        if p["type"] == "dropdown":
            names = {c["id"]: c["text"] for c in p["choices"]}
            rows = list(enumerate(p["rows"]))
            rng.shuffle(rows)
            listed = f"Answers: {' / '.join(names.values())}\n\n"
            lines = [f"{i}. {x['point']}" for i, (_, x) in enumerate(rows, 1)]
            shown = [f"{t} — intended: {names[x['answer']]}" for t, (_, x) in zip(lines, rows)]
            key[f"Q{n}"] = {"id": p["id"], "type": "dropdown", "rows": {str(i): f"rows[{k}]" for i, (k, _) in enumerate(rows, 1)},
                            "answer": {str(i): names[x["answer"]] for i, (_, x) in enumerate(rows, 1)}}
        else:
            opts = [(f"correct[{i}]", c["point"]) for i, c in enumerate(p["correct"])] + \
                   [(f"wrong[{i}]", w["point"]) for i, w in enumerate(p["wrong"])]
            rng.shuffle(opts)
            listed = "" if p["select"] == 1 else f"Choose {p['select']} options.\n\n"
            lines = [f"{cc.LETTERS[i]}. {t}" for i, (_, t) in enumerate(opts)]
            shown = [t + (" (intended answer)" if where.startswith("correct") else "") for t, (where, _) in zip(lines, opts)]
            key[f"Q{n}"] = {"id": p["id"], "letters": {cc.LETTERS[i]: where for i, (where, _) in enumerate(opts)},
                            "answer": [cc.LETTERS[i] for i, (where, _) in enumerate(opts) if where.startswith("correct")]}
        sheets[0].append(f"{label}{p['question']}\n\n{listed}" + "\n".join(lines) + "\n")
        quoted = "".join(f"\n\nThe question also shows this text:\n\n```\n{t}\n```" for t in p.get("show") or [])
        sheets[1].append(f"{label}{p['situation']}{quoted}\n\n{p['question']}\n\n{listed}" + "\n".join(shown) + "\n")
        sheets[2].append(label + "\n".join(f"- {a}" for a in p["avoid"]) + "\n")
    for file, parts in zip(("1-options.md", "2-story.md", "3-avoid.md"), sheets):
        (out / file).write_text("\n".join(parts), encoding="utf-8")
    write_json(plan_key_path(out), key)
    return out


# ---------------------------------------------------------------- 用紙：英文

def batch_dir(root: Path, ex: Exam, batch: str, rnd: int) -> Path:
    return root / ".cache" / ex.name / "review" / batch / f"r{rnd}"


def shuffled(root: Path, ex: Exam, ids: list[str], seed: str) -> list[tuple[str, dict, list[dict], dict | None]]:
    """用紙に並べる順の [(番号, 問題, 並べ替えた選択肢, シナリオ)]。シナリオのある試験は、同じシナリオの問題を続ける。"""
    qs = cc.load_questions(root / "data" / "questions", ex.name, ids)
    exam_file = read_json(root / "data" / "exams" / f"{ex.name}.json")
    scen = {s["id"]: s for s in exam_file.get("scenarios", [])}
    rng = random.Random(seed)
    qs.sort(key=lambda q: q["id"])
    rng.shuffle(qs)  # 番号の順から、どの問題かを推し量らせない
    order = list(dict.fromkeys(q.get("scenario") for q in qs))
    qs.sort(key=lambda q: order.index(q.get("scenario")))
    out = []
    for n, q in enumerate(qs, 1):
        opts = list(q["en"]["options"])
        random.Random(f"{seed}:{q['id']}").shuffle(opts)
        out.append((f"Q{n}", q, opts, scen.get(q.get("scenario"))))
    return out


def key_entry(q: dict, opts: list[dict]) -> dict:
    base = {"id": q["id"], "sha256": cc.review_sha256(q)}
    if q["type"] == "dropdown":
        names = {c["id"]: c["text"] for c in q["en"]["choices"]}
        rows = {str(i): o["id"] for i, o in enumerate(opts, 1)}
        return {**base, "type": "dropdown", "rows": rows, "answer": {k: names[q["answer"][oid]] for k, oid in rows.items()}}
    letters = {cc.LETTERS[i]: o["id"] for i, o in enumerate(opts)}
    return {**base, "letters": letters, "answer": [x for x, oid in letters.items() if oid in q["answer"]], "select": q["select"]}


def option_lines(q: dict, opts: list[dict], *, intended: bool) -> str:
    if q["type"] == "dropdown":
        names = {c["id"]: c["text"] for c in q["en"]["choices"]}
        rows = [f"{i}. {o['text']}" + (f" — intended: {names[q['answer'][o['id']]]}" if intended else "") for i, o in enumerate(opts, 1)]
        return f"Answers: {' / '.join(names.values())}\n\n" + "\n".join(rows)
    return "\n".join(f"{cc.LETTERS[i]}. {o['text']}" + (" (intended answer)" if intended and o["id"] in q["answer"] else "")
                     for i, o in enumerate(opts))


def intended_blocks(rows) -> list[str]:
    """設計の筋と現場の確認の用紙に並べる問題（正解の印つき）。"""
    return [f"### {label}\n\n" + (f"Scenario: {sc['description']['en']}\n\n" if sc else "")
            + f"{q['en']['question']}\n\n{option_lines(q, opts, intended=True)}\n" for label, q, opts, sc in rows]


def make_sheets(root: Path, ex: Exam, batch: str, rnd: int, ids: list[str]) -> Path:
    """①解く役 ②選択肢だけ ③設計の筋 ④現場の確認の用紙と、1つの鍵を作る。番号と選択肢の並びは4枚とも同じ。"""
    bad = errors_about(root, ex, ids)
    if bad:
        fail("\n".join(["確認ツールのエラーがあります。用紙を作らずに「直す」にしてください:"] + [f"- {e}" for e in bad]))
    rows = shuffled(root, ex, ids, f"{ex.name}:{batch}:{rnd}")
    heads = {f"realism/{n}": sheet_head(root, n, reader=ex.reader) for n in ("design.md", "realism.md")}
    solve = [cc.SOLVER_FULL if any(sc for *_, sc in rows) else cc.SOLVER_FULL.replace(cc.SCENARIO_LINE, "")]
    solve[0] = solve[0].replace('"choice": ["B"]', '"choice": ["<letter>"]')  # 返事の例の B に引きずられないようにする
    only, current = [OPTIONS_ONLY], None
    for label, q, opts, sc in rows:
        if sc and sc["id"] != current:
            current = sc["id"]
            solve.append(f"## Scenario: {sc['name']['en']}\n\n{sc['description']['en']}\n")
        lines = option_lines(q, opts, intended=False)
        solve.append(f"### {label}\n\n{q['en']['question']}\n\n{lines}\n")
        how = ("Choose one answer for every row." if q["type"] == "dropdown" else
               "Choose one option." if q["select"] == 1 else f"Choose {q['select']} options.")
        only.append(f"### {label}\n\n{how}\n\n{lines}\n")
    out = batch_dir(root, ex, batch, rnd)
    new_folder(out)
    (out / "realism").mkdir()
    for name, parts in (("sheet.md", solve), ("options-only.md", only), *((n, [h, *intended_blocks(rows)]) for n, h in heads.items())):
        (out / name).write_text("\n".join(parts), encoding="utf-8")
    write_json(out / "key.json", {label: key_entry(q, opts) for label, q, opts, _ in rows})
    return out


def make_again(root: Path, ex: Exam, batch: str, rnd: int, ids: list[str]) -> Path:
    """現場の確認役の2回目の用紙。番号は振り直す（1回目の番号が残ると、指摘のあった問題だと分かるため）。"""
    base = batch_dir(root, ex, batch, rnd)
    first = {k["id"]: k for k in read_json(base / "key.json").values()}
    rows = shuffled(root, ex, ids, f"{ex.name}:{batch}:{rnd}:again")
    for _, q, _, _ in rows:
        if q["id"] not in first:
            fail(f"{q['id']} は、この回の1回目の用紙にありません")
        if cc.review_sha256(q) != first[q["id"]]["sha256"]:
            fail(f"{q['id']} は、1回目の用紙のあとで変わっています。直した問題は、次の回（r{rnd + 1}）の用紙で見せてください")
    out = base / "realism-2"
    new_folder(out)
    (out / "realism.md").write_text("\n".join([sheet_head(root, "realism.md", reader=ex.reader), *intended_blocks(rows)]), encoding="utf-8")
    write_json(out / "key.json", {label: key_entry(q, opts) for label, q, opts, _ in rows})
    return out


# ---------------------------------------------------------------- 返事を保存する

def answers_path(sheet: Path) -> Path:
    """用紙に対応する返事のファイル。並べて動かす役が同じファイルに書かないように、用紙ごとに分ける。"""
    if sheet.is_dir():
        return sheet / "answers.json"  # 計画の確認（用紙3枚で返事は1つ）
    return sheet.parent / ("crosscheck-answers.json" if sheet.name.startswith("crosscheck-") else f"{sheet.stem}-answers.json")


def sheet_labels(sheet: Path) -> list[str]:
    if sheet.is_dir():
        sheet = sheet / "1-options.md"
    if not sheet.is_file():
        fail(f"用紙がありません: {sheet}")
    text = sheet.read_text(encoding="utf-8")
    if sheet.name.startswith("crosscheck-"):
        labels = re.findall(r"^[ \t]+- `([^`]+)`", text, re.M)  # 「対象」の下の問題ID
    else:
        labels = LABEL_RE.findall(text)
    return labels or fail(f"用紙に問題がありません: {sheet}")


def transcript_texts(text: str) -> list[str]:
    """サブエージェントの記録（1行1つの JSON）から、サブエージェントが書いた文を、新しい順に取り出す。"""
    out = []
    for line in text.splitlines():
        try:
            m = json.loads(line)
        except ValueError:
            continue
        if not isinstance(m, dict) or m.get("type") != "assistant":
            continue
        content = (m.get("message") or {}).get("content")
        for c in content if isinstance(content, list) else []:
            if c.get("type") == "text":
                out.append(c.get("text", ""))
            elif c.get("type") == "tool_use" and isinstance((c.get("input") or {}).get("message"), str):
                out.append(c["input"]["message"])  # 報告を道具で渡す形（SubagentHandback）
    return out[::-1]


def find_answer(texts: list[str], labels: list[str]) -> dict | None:
    """文の中の JSON のうち、番号がいちばん多く合うもの（同じなら新しいもの）。"""
    best, hit = None, 0
    dec = json.JSONDecoder()
    for text in texts:
        at = text.find("{")
        while at >= 0:
            try:
                obj, end = dec.raw_decode(text, at)
            except ValueError:
                at = text.find("{", at + 1)
                continue
            n = len(set(obj) & set(labels)) if isinstance(obj, dict) else 0
            if n > hit:
                best, hit = obj, n
            at = text.find("{", end)
        if hit == len(labels):
            break
    return best


def save(sheet: Path, reply: str, *, transcript: bool) -> tuple[Path, list[str]]:
    """返事から JSON を取り出して保存する。(保存先, 形の崩れた所) を返す。答えていない問題があれば、保存しない。"""
    labels = sheet_labels(sheet)
    out = answers_path(sheet)
    if out.exists():
        fail(f"もう返事があります: {out}（上書きしません。見直すときは、次の回か realism-2 の用紙を使ってください）")
    ans = find_answer(transcript_texts(reply) if transcript else [reply], labels)
    if ans is None:
        fail("返事の中に、用紙の番号を使った JSON がありません。まだ終わっていなければ、完了の通知を待ってください。終わっているなら、同じ用紙で、もう一度頼んでください")
    missing = [x for x in labels if not isinstance(ans.get(x), dict)]
    if missing:
        fail(f"返事のない問題があります（{', '.join(missing)}）。保存していません。同じ用紙で、もう一度頼んでください")
    ans = {x: ans[x] for x in labels}
    write_json(out, ans)
    return out, [f"{x}: {p}" for x in labels for p in shape_problems(out.name, ans[x])]


def checks_of(answer_file: str) -> tuple[str, ...]:
    return {"design-answers.json": DESIGN, "realism-answers.json": REALISM, "answers.json": PLAN}.get(answer_file, ())


def shape_problems(answer_file: str, a: dict) -> list[str]:
    """返事1問の、形の崩れ。黙って「指摘なし」とみなさないために使う。"""
    out = [f"{c} に ok（true か false）がありません" for c in checks_of(answer_file)
           if not (isinstance(a.get(c), dict) and isinstance(a[c].get("ok"), bool))]
    if answer_file in ("sheet-answers.json", "options-only-answers.json") and not isinstance(a.get("choice"), (list, dict)):
        out.append("choice がありません")
    if answer_file == "sheet-answers.json" and not isinstance(a.get("also_defensible"), list):
        out.append("also_defensible がありません")
    if answer_file in ("options-only-answers.json", "answers.json") and a.get("why") not in WHYS:
        out.append(f"why が {'・'.join(WHYS)} のどれでもありません（{a.get('why')!r}）")
    if answer_file == "likeness-answers.json":
        out += like.shape_problems(a)
    if answer_file == "crosscheck-answers.json":
        out += [f"{k} が配列ではありません" for k in ("plan", "sources", "gaps") if not isinstance(a.get(k), list)]
        if isinstance(a.get("sources"), list) and not any(isinstance(s, dict) and s.get("why_checked") == "correct" for s in a["sources"]):
            out.append("正解の主張（why_checked: correct）を確かめていません")
    return out


# ---------------------------------------------------------------- 返事を見る

def picked(k: dict, choice) -> tuple[bool, str]:
    """選んだ答えが合ったかと、表示の文。"""
    if k.get("type") == "dropdown":
        choice = choice if isinstance(choice, dict) else {}
        hit = [i for i, a in k["answer"].items() if str(choice.get(i, "")).strip().lower() == a.lower()]
        return len(hit) == len(k["answer"]), f"{len(hit)}/{len(k['answer'])}行"
    got = sorted(letters_of(choice))
    return got == sorted(k["answer"]), ",".join(got) or "-"


def letters_of(choice) -> set[str]:
    """選んだ記号。配列のほか、"A" と "A, C" も受ける。"""
    return {m for x in (choice if isinstance(choice, list) else [choice]) if x for m in re.split(r"[^A-Z0-9]+", str(x).upper()) if m}


def choice_problems(k: dict, choice) -> list[str]:
    """選んだ答えの、形の崩れ。黙って「外れ」と数えないために使う。"""
    if k.get("type") != "dropdown":
        return [] if letters_of(choice) else ["選んだ答えがありません"]
    short = [i for i in k["answer"] if not (isinstance(choice, dict) and choice.get(i))]
    return [f"行ごとの答えがありません（{'、'.join(short)}）"] if short else []


def source_ids(k: dict, marks) -> str:
    """用紙の記号を、問題の選択肢の id と並べる（B → B（問題の c））。"""
    names = k.get("rows") or k.get("letters") or {}
    return "、".join(f"{m}（問題の {names[str(m)]}）" if str(m) in names else str(m) for m in marks)


def disputed(k: dict, choice) -> set[str]:
    """正解と、選んだ答えの記号。ドロップダウンでは、合わなかった行の番号。"""
    if k.get("type") == "dropdown":
        choice = choice if isinstance(choice, dict) else {}
        return {i for i, a in k["answer"].items() if str(choice.get(i, "")).strip().lower() != a.lower()}
    return set(k["answer"]) | letters_of(choice)


def missed(k: dict, choice, got: str) -> str:
    if k.get("type") == "dropdown":
        choice = choice if isinstance(choice, dict) else {}
        return "合わなかった行：" + "、".join(f"{i}（問題の {k['rows'][i]}）を {choice.get(i, '-')} とした（正解は {k['answer'][i]}）"
                                    for i in k["answer"] if i in disputed(k, choice))
    return f"{got} を選んだ（正解は {source_ids(k, k['answer'])}）"


def note_lines(a: dict, checks: tuple[str, ...], *, notes: bool) -> list[str]:
    """不合格の確認と、（notes なら）合格のままの注意。"""
    out = []
    for c in checks:
        v = a.get(c) if isinstance(a.get(c), dict) else {}
        note = str(v.get("note") or "").strip()
        if v.get("ok") is False:
            out.append(f"× {c}：{note or '（説明なし）'}")
        elif notes and note:
            out.append(f"注意 {c}：{note}")
    return sorted(out, key=lambda x: not x.startswith("×"))  # 不合格を先に


def flags(a: dict, checks: tuple[str, ...]) -> list[str]:
    return [c for c in checks if isinstance(a.get(c), dict) and a[c].get("ok") is False]


def optional(path: Path) -> dict | None:
    return read_json(path) if path.is_file() else None


def guess_counts(rows: list[tuple[bool, str]]) -> str:
    c = Counter(w for ok, w in rows if ok)
    return (f"選択肢だけで当たった数：{sum(ok for ok, _ in rows)}／{len(rows)}（"
            + "、".join(f"{w} {c[w]}" for w in WHYS) + "）")


def record_once(folder: Path, record: Path, key: dict) -> bool:
    """realism-answers.json を realism.json に記録する。同じ返事を2回数えない。"""
    mark, sha = folder / "recorded.txt", file_sha(folder / "realism-answers.json")
    if mark.is_file() and mark.read_text(encoding="utf-8").strip() == sha:
        return False
    cc.record_realism(folder, record, datetime.date.today().isoformat(), key)
    mark.write_text(sha + "\n", encoding="utf-8")
    return True


def show(root: Path, ex: Exam, batch: str, rnd: int) -> str:
    """返事を集めて、問題ごとに1行（review/<バッチ>.md の表の形）と、指摘のある問題の中身だけを返す。"""
    base = batch_dir(root, ex, batch, rnd)
    key = read_json(base / "key.json")
    files = {"解く役": base / "sheet-answers.json", "選択肢だけ": base / "options-only-answers.json",
             "設計": base / "realism" / "design-answers.json", "現場": base / "realism" / "realism-answers.json",
             "突き合わせ": base / "crosscheck-answers.json"}
    ans = {role: optional(p) for role, p in files.items()}
    record = root / ex.docs / "review" / "realism.json"
    out = []
    if ans["現場"] is not None and record_once(base / "realism", record, key):
        out.append(f"現場の確認を {record.relative_to(root)} に記録しました")
    second: dict[str, dict] = {}
    if (base / "realism-2" / "realism-answers.json").is_file():
        key2 = read_json(base / "realism-2" / "key.json")
        if record_once(base / "realism-2", record, key2):
            out.append(f"現場の確認の2回目を {record.relative_to(root)} に記録しました")
        a2 = read_json(base / "realism-2" / "realism-answers.json")
        second = {k["id"]: a2.get(label, {}) for label, k in key2.items()}
    waiting = [role for role, a in ans.items() if a is None]
    if waiting:
        out.append(f"まだ返事がない役：{'、'.join(waiting)}")
    out += ["", "| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 直すこと（1行） |", "|---|---|---|---|---|---|---|---|---|"]
    details, guesses, clean = [], [], []
    for label, k in key.items():
        iid, cells, lines = k["id"], {}, []
        for role, a in ans.items():
            v = None if a is None else a.get(iid if role == "突き合わせ" else label)
            if v is None:
                cells[role] = "—" if a is None else "返事なし"
                if a is not None:
                    lines.append(f"{role}：返事がありません")
                continue
            broken = shape_problems(files[role].name, v)
            if role in ("解く役", "選択肢だけ") and isinstance(v.get("choice"), (list, dict)):
                broken += choice_problems(k, v["choice"])
            lines += [f"{role}：返事の形が違います（{p}）" for p in broken]
            if role == "解く役":
                ok, got = picked(k, v.get("choice"))
                also = v.get("also_defensible") if isinstance(v.get("also_defensible"), list) else []
                cells[role] = f"{'○' if ok else '×'}（{v.get('confidence', '-')}）" + (" 他の候補" if also else "")
                if not ok or also:
                    lines.append(f"解く役：{'正解' if ok else missed(k, v.get('choice'), got)}"
                                 + (f"。ほかに守れる答え：{source_ids(k, also)}" if also else ""))
                    reasons = v.get("reasons") if isinstance(v.get("reasons"), dict) else {}
                    lines += [f"  {m}：{t}" for m, t in reasons.items() if str(m) in disputed(k, v.get("choice")) | set(map(str, also))]
            elif role == "選択肢だけ":
                ok, got = picked(k, v.get("choice"))
                why = v.get("why") if v.get("why") in WHYS else "?"
                guesses.append((ok, why))
                cells[role] = f"{'当' if ok else '外'}（{why}）"
                if ok and why not in ("principle", "guess"):
                    lines.append(f"選択肢だけ：当たり（{why}）。{v.get('reason', '')}")
            elif role == "突き合わせ":
                issues = [f"{x.get('issue')}（{x.get('where')}）：{x.get('detail')}" for x in v.get("plan") or [] if isinstance(x, dict)]
                issues += [f"{x.get('result')}（{x.get('why_checked')}）：{x.get('claim')} ／ {x.get('source')} {x.get('chunk')}「{x.get('quote')}」"
                           for x in v.get("sources") or [] if isinstance(x, dict) and x.get("result") != "supported"]
                issues += [f"差 {x.get('id')}：{x.get('detail')}" for x in v.get("gaps") or [] if isinstance(x, dict)]
                cells[role] = f"指摘 {len(issues)}" if issues else "OK"
                lines += [f"突き合わせ：{x}" for x in issues]
            else:
                checks = checks_of(files[role].name)
                bad = flags(v, checks)
                cells[role] = "、".join(bad) or "OK"
                if role == "現場" and iid in second:
                    again = flags(second[iid], checks)
                    both = [c for c in bad if c in again]
                    cells[role] = f"2回とも {'、'.join(both)}" if both else "OK（1回だけ）" if bad else "OK"
                    lines += [f"現場（2回目）：{x}" for x in note_lines(second[iid], checks, notes=True)]
                    lines += [f"現場（2回目）：返事の形が違います（{p}）" for p in shape_problems(files[role].name, second[iid])]
                lines += [f"{role}：{x}" for x in note_lines(v, checks, notes=role == "現場")]
            if broken:
                cells[role] = f"{cells[role]}？"
        out.append(f"| {iid} |  | {rnd} | " + " | ".join(cells[r] for r in ("解く役", "選択肢だけ", "現場", "設計", "突き合わせ")) + " |  |")
        if lines:
            details += ["", f"## {iid}（{label}）", ""] + [x if x.startswith("  ") else f"- {x}" for x in lines]
        else:
            clean.append(iid)
    if guesses:
        out += ["", guess_counts(guesses)]
    out += details
    if clean:
        out += ["", f"指摘のない問題：{', '.join(clean)}"]
    return "\n".join(out)


def plan_show(root: Path, ex: Exam, name: str, rnd: int) -> str:
    """計画の確認の返事のうち、指摘のある問題だけと、選択肢だけの当否を返す。"""
    folder = plan_dir(root, ex, name, rnd)
    key, ans = read_json(plan_key_path(folder)), read_json(folder / "answers.json")
    out, guesses, clean = [], [], []
    for label, k in key.items():
        a = ans.get(label) if isinstance(ans.get(label), dict) else {}
        ok, got = picked(k, a.get("pick"))
        why = a.get("why") if a.get("why") in WHYS else "?"
        guesses.append((ok, why))
        lines = [f"返事の形が違います（{p}）" for p in shape_problems("answers.json", a) + choice_problems(k, a.get("pick"))]
        lines += note_lines(a, PLAN, notes=True)
        if ok and why == "shape":
            lines.append("選択肢だけで正解を選んだ（shape）。選択肢を直す")
        if flags(a, PLAN):
            lines += [f"{t}：{a[f]}" for f, t in (("simplest", "いちばん簡単な手"), ("most_serious", "いちばん重い指摘")) if a.get(f)]
        head = f"{k['id']}：選択肢だけ {'当' if ok else '外'}（{why}）"
        if lines:
            out += [f"## {head}", ""] + [f"- {x}" for x in lines] + [""]
        else:
            clean.append(head)
    return "\n".join([guess_counts(guesses), ""] + out + (["指摘のない問題："] + [f"- {c}" for c in clean] if clean else []))


# ---------------------------------------------------------------- 判定

def write_verdicts(root: Path, ex: Exam, batch: str, rnd: int, verdict: str, ids: list[str],
                   user: str | None, note: str | None) -> list[str]:
    """判定を verdicts.json に書く。sha256 は、レビューの用紙（その回の key.json）に出した問題のもの。"""
    path = root / ex.docs / "review" / "verdicts.json"
    data = read_json(path) if path.is_file() else {
        "_comment": "Review verdicts, written by ./dev review verdict (docs/authoring/review.md, section 5). sha256: the reviewed "
                    "question without ja and supplement; doc_gaps: the reviewed notes (en and references); user: pending, ok or ng."}
    key_file = batch_dir(root, ex, batch, rnd) / "key.json"
    seen = {k["id"]: k["sha256"] for k in read_json(key_file).values()} if key_file.is_file() else {}
    questions = {} if verdict == "drop" else {q["id"]: q for q in cc.load_questions(root / "data" / "questions", ex.name, ids)}
    gaps_at = cc.gap_dir(root / "data" / "questions", ex.name)
    entries, out = {}, []
    for iid in ids:
        old = data.get(iid) if isinstance(data.get(iid), dict) else {}
        if old.get("round", 0) > rnd:
            fail(f"{iid} には、もう {old['round']} 回目の判定があります（いま書こうとしたのは {rnd} 回目）")
        entry = {"verdict": verdict, "round": rnd}
        remarks = []
        if verdict != "drop":
            q = questions[iid]
            sha = cc.review_sha256(q)
            if iid in seen and seen[iid] != sha:
                fail(f"{iid} は、{rnd} 回目の用紙を作ったあとで変わっています。見ていない版に判定を付けられません。"
                     f"直したあとの判定なら、回を {rnd + 1} にしてください")
            if iid not in seen:
                remarks.append("この回の用紙にない問題なので、今の問題を見たものとして記録")
            entry["sha256"] = sha
        entry["batch"] = batch
        if verdict != "drop" and questions[iid].get("doc_gaps"):
            entry["doc_gaps"] = {}
            for gid in questions[iid]["doc_gaps"]:
                gap = gaps_at / f"{gid}.json"
                if not gap.is_file():
                    fail(f"{iid} の「注意」がありません: {gap.relative_to(root)}")
                entry["doc_gaps"][gid] = cc.gap_sha256(read_json(gap))
        said = user or old.get("user")
        if user is None and said == "ng" and verdict == "pass":
            said = "pending"  # 指摘を受けて直した問題は、もう一度見せる（review.md の「8」）
            remarks.append("ユーザーの指摘を直した問題なので、user を pending にした")
        if said and verdict != "drop":
            entry["user"] = said
        if note:
            entry["note"] = note
        entries[iid] = entry
        out.append(f"{iid}  {verdict}  {rnd}回目" + (f"  user: {entry['user']}" if "user" in entry else "")
                   + (f"  「注意」 {', '.join(entry['doc_gaps'])}" if "doc_gaps" in entry else "")
                   + (f"  （{'。'.join(remarks)}）" if remarks else ""))
        if verdict == "drop":
            left = [p.relative_to(root).as_posix() for p in (
                root / ex.docs / "plan" / f"d{ex.id_re.match(iid).group(1)}" / f"{iid}.json",
                root / "data" / "questions" / ex.name / f"d{ex.id_re.match(iid).group(1)}" / f"{iid}.json") if p.is_file()]
            out += [f"  消すファイル: {p}" for p in left]
    write_json(path, {**data, **entries})
    return out


def positive(v: str) -> int:
    v = v.removeprefix("r")
    if not v.isdigit() or int(v) < 1:
        raise argparse.ArgumentTypeError("回は1以上の数にしてください")
    return int(v)


def name_arg(v: str) -> str:
    if not NAME_RE.match(v):
        raise argparse.ArgumentTypeError("バッチとスキルの名前は、英数字と . - だけにしてください")
    return v


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(prog="./dev review", description="自作の問題のレビュー（plan_format 2 の試験）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name: str, text: str, *, batch: bool) -> argparse.ArgumentParser:
        p = sub.add_parser(name, help=text, description=text)
        p.add_argument("exam", help="試験ID")
        if batch:
            p.add_argument("batch", type=name_arg, help="バッチ（pilot、b01 など）")
            p.add_argument("round", type=positive, help="何回目のレビューか")
        else:
            p.add_argument("name", type=name_arg, help="スキル（1.1 など）")
            p.add_argument("--round", type=positive, default=1, help="何回目の確認か（2回目からは別のフォルダ）")
        return p
    add("plan-sheets", "計画の確認の用紙3枚と鍵を作る", batch=False).add_argument("--ids", required=True, help=IDS_HELP)
    add("plan-show", "計画の確認の返事のうち、指摘のある問題だけを出す", batch=False)
    add("sheets", "英文の用紙4枚と鍵を作る", batch=True).add_argument("--ids", required=True, help=IDS_HELP)
    add("again", "現場の確認役の2回目の用紙を、その回の realism-2/ に作る", batch=True).add_argument("--ids", required=True, help=IDS_HELP)
    add("show", "返事を集め（realism-2/ も）、指摘のある問題だけを出す。現場の確認を realism.json に記録する", batch=True)
    p = add("verdict", "判定を verdicts.json に書く", batch=True)
    p.add_argument("verdict", choices=("pass", "fix", "drop"))
    p.add_argument("ids", help=IDS_HELP)
    p.add_argument("--user", choices=sorted(cc.USER_CHECKS), help="ユーザーの確認（関門②③）。省くと、前の印を残す")
    p.add_argument("--note", help="判定に残す短い理由（任意）")
    p = sub.add_parser("likeness", help="見本か試作を、公式サンプルと比べる用紙を作る")
    p.add_argument("exam", help="試験ID")
    p.add_argument("name", type=name_arg, help="名前（samples、pilot など）")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--ids", help=IDS_HELP)
    g.add_argument("--drafts", type=Path, help="見本のファイル（JSON。docs/authoring/character.md の「4」）")
    p = sub.add_parser("likeness-show", help="公式サンプルに似ている問題の割合と、違う所を出す")
    p.add_argument("exam", help="試験ID")
    p.add_argument("name", type=name_arg, help="名前")
    p = sub.add_parser("save", help="返事を確かめて、用紙のとなりに保存する")
    p.add_argument("sheet", type=Path, help="用紙の .md（計画の確認だけは、用紙3枚のフォルダ）")
    p.add_argument("reply", help="サブエージェントのID か、返事のファイル")
    p.add_argument("--transcript", action="store_true", help=argparse.SUPPRESS)  # サブエージェントの記録（.jsonl）。dev が付ける
    args = ap.parse_args(argv)

    if args.cmd == "save":
        text = sys.stdin.read() if args.reply == "-" else Path(args.reply).read_text(encoding="utf-8")
        out, problems = save(args.sheet, text, transcript=args.transcript)
        print(f"保存しました: {out}")
        for p_ in problems:
            print(f"返事の形が違います  {p_}")
        return 0
    if args.cmd == "likeness-show":
        print(like.show(root, args.exam, args.name, read_json=read_json, fail=fail))
        return 0
    if args.cmd == "likeness":  # 見本は exam.json を埋める前に比べるので、設定を読むのは --ids のときだけ
        items = (like.draft_items(root / args.drafts, read_json, fail) if args.drafts else
                 like.as_items(cc.load_questions(root / "data" / "questions", args.exam, full_ids(exam_v2(root, args.exam), args.ids)), fail))
        out = like.make(root, args.exam, args.name, items, head=sheet_head(root, "likeness.md"),
                        new_folder=new_folder, write_json=write_json, read_json=read_json, fail=fail)
        print(f"{len(items)}問を比べる用紙を作りました: {(out / 'likeness.md').relative_to(root)}")
        return 0
    ex = exam_v2(root, args.exam)
    if args.cmd == "show":
        print(show(root, ex, args.batch, args.round))
    elif args.cmd == "plan-show":
        print(plan_show(root, ex, args.name, args.round))
    else:
        ids = full_ids(ex, args.ids)
        if args.cmd == "verdict":
            print("\n".join(write_verdicts(root, ex, args.batch, args.round, args.verdict, ids, args.user, args.note)))
        else:
            out = (make_plan_sheets(root, ex, args.name, args.round, ids) if args.cmd == "plan-sheets"
                   else (make_sheets if args.cmd == "sheets" else make_again)(root, ex, args.batch, args.round, ids))
            print(f"{len(ids)}問の用紙を作りました:")
            for f in sorted(out.rglob("*.md")):
                print(f"  {f.relative_to(root)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
