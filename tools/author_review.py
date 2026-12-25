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
import check_ccar_f as cc  # noqa: E402
from exam_config import Exam, load_exam  # noqa: E402

ROOT = cc.ROOT
TEMPLATES = "docs/authoring/templates/review"
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.-]*$")
LABEL_RE = re.compile(r"^### (Q[0-9]+)$", re.M)
WHYS = ("principle", "shape", "guess")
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

{"Q1": {"choice": ["B"], "confidence": 2, "why": "principle", "reason": "..."},
 "Q2": {"choice": {"1": "Yes", "2": "No", "3": "No", "4": "Yes"}, "confidence": 2, "why": "guess", "reason": "..."}}
"""


def fail(msg: str):
    .aise SystemExit(msg.replace(f"{ROOT}/", ""))  # コンテナの中のパス（/work/…）を、リポジトリからの相対にする


def exam_v2(root: Path, name: str) -> Exam:
    .x = load_exam(root, name)
    .f ex.plan_format != 2:
    .   fail(f"{name} は plan_format が 1 の試験です。用紙は tools/check_ccar_f.py の --blind と --realism で作ります（docs/{name}/）")
    .eturn ex


def full_ids(ex: Exam, text: str) -> list[str]:
    .""カンマ区切りの問題ID。1.1-001 のように、略号を省いたものも受ける。"""
    .ut = []
    .or x in filter(None, (i.strip() for i in text.split(","))):
    .   iid = x if x.startswith(f"{ex.prefix}-") else f"{ex.prefix}-og-{x}"
    .   if not ex.id_re.match(iid):
    .       fail(f"問題ID の形が違います: {x}（{ex.prefix}-og-1.1-001 か 1.1-001）")
    .   if iid in out:
    .       fail(f"問題ID が2回あります: {iid}")
    .   out.append(iid)
    .eturn out or fail("問題ID がありません")


def template_blocks(root: Path, name: str) -> list[str]:
    .""ひな形（docs/authoring/templates/review/）の ---8<--- に挟まれた文。"""
    .ext = (root / TEMPLATES / name).read_text(encoding="utf-8")
    .arts = re.split(r"^---8<---$", text, flags=re.M)
    .eturn [x.strip("\n") for x in parts[1::2]]


def sheet_head(root: Path, name: str, block: int = 0) -> str:
    .""用紙の、最初の問題（### Q1）より前の文。"""
    .locks = template_blocks(root, name)
    .f len(blocks) <= block or "### Q1" not in blocks[block]:
    .   fail(f"{TEMPLATES}/{name} に、---8<--- で挟んだ {block + 1} つ目の用紙（### Q1 のあるもの）がありません")
    .eturn blocks[block].split("### Q1")[0].rstrip("\n") + "\n"


def new_folder(path: Path) -> None:
    .""用紙のフォルダ。前の回の用紙や返事に上書きしない。"""
    .f path.exists() and any(path.iterdir()):
    .   fail(f"もう用紙があります: {path}\n前の回のものに上書きしません。直したあとの用紙は、回（round）の数を1つ増やして作ってください。"
    .        "作り直すときは、中身を確かめてから、フォルダを消してください")
    .ath.mkdir(parents=True, exist_ok=True)


def write_json(path: Path, data) -> None:
    .ath.parent.mkdir(parents=True, exist_ok=True)
    .ath.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_json(path: Path):
    .ry:
    .   return json.loads(path.read_text(encoding="utf-8"))
    .xcept (OSError, ValueError) as e:
    .   fail(f"{path} を読めません（{e}）")


def file_sha(path: Path) -> str:
    .eturn hashlib.sha256(path.read_bytes()).hexdigest()


def errors_about(root: Path, ex: Exam, ids: list[str]) -> list[str]:
    .""確認ツールのエラーのうち、対象の問題のもの。"""
    ., _ = cc.run(root, root / "data" / "questions", None, exam=ex.name)
    .eturn [e for e in r.errors if any(i in e for i in ids)]


# ---------------------------------------------------------------- 用紙：計画の確認

def plan_dir(root: Path, ex: Exam, name: str, rnd: int) -> Path:
    .eturn root / ".cache" / ex.name / "plan-check" / (name if rnd == 1 else f"{name}-r{rnd}")


def plan_key_path(out: Path) -> Path:
    .eturn out.parent / f"{out.name}-key.json"  # 確認役が開くフォルダの外に置く


def make_plan_sheets(root: Path, ex: Exam, name: str, rnd: int, ids: list[str]) -> Path:
    .lans = []
    .or iid in ids:
    .   path = root / ex.docs / "plan" / f"d{ex.id_re.match(iid).group(1)}" / f"{iid}.json"
    .   if not path.is_file():
    .       fail(f"計画がありません: {path.relative_to(root)}")
    .   plans.append(read_json(path))
    .ad = errors_about(root, ex, ids)
    .f bad:
    .   fail("\n".join(["計画にエラーがあります。直してから用紙を作ってください:"] + [f"- {e}" for e in bad]))
    .ut = plan_dir(root, ex, name, rnd)
    .ew_folder(out)
    .ng = random.Random(f"{ex.name}:{name}:{rnd}")
    .ng.shuffle(plans)
    .heets = [[sheet_head(root, "plan-check.md", i)] for i in range(3)]
    .ey = {}
    .or n, p in enumerate(plans, 1):
    .   label = f"### Q{n}\n\n"
    .   if p["type"] == "dropdown":
    .       names = {c["id"]: c["text"] for c in p["choices"]}
    .       rows = list(enumerate(p["rows"]))
    .       rng.shuffle(rows)
    .       listed = f"Answers: {' / '.join(names.values())}\n\n"
    .       lines = [f"{i}. {x['point']}" for i, (_, x) in enumerate(rows, 1)]
    .       shown = [f"{t} — intended: {names[x['answer']]}" for t, (_, x) in zip(lines, rows)]
    .       key[f"Q{n}"] = {"id": p["id"], "type": "dropdown", "rows": {str(i): f"rows[{k}]" for i, (k, _) in enumerate(rows, 1)},
    .                       "answer": {str(i): names[x["answer"]] for i, (_, x) in enumerate(rows, 1)}}
    .   else:
    .       opts = [(f"correct[{i}]", c["point"]) for i, c in enumerate(p["correct"])] + \
    .              [(f"wrong[{i}]", w["point"]) for i, w in enumerate(p["wrong"])]
    .       rng.shuffle(opts)
    .       listed = "" if p["select"] == 1 else f"Choose {p['select']} options.\n\n"
    .       lines = [f"{cc.LETTERS[i]}. {t}" for i, (_, t) in enumerate(opts)]
    .       shown = [t + (" (intended answer)" if where.startswith("correct") else "") for t, (where, _) in zip(lines, opts)]
    .       key[f"Q{n}"] = {"id": p["id"], "letters": {cc.LETTERS[i]: where for i, (where, _) in enumerate(opts)},
    .                       "answer": [cc.LETTERS[i] for i, (where, _) in enumerate(opts) if where.startswith("correct")]}
    .   sheets[0].append(f"{label}{p['question']}\n\n{listed}" + "\n".join(lines) + "\n")
    .   sheets[1].append(f"{label}{p['situation']}\n\n{p['question']}\n\n{listed}" + "\n".join(shown) + "\n")
    .   sheets[2].append(label + "\n".join(f"- {a}" for a in p["avoid"]) + "\n")
    .or file, parts in zip(("1-options.md", "2-story.md", "3-avoid.md"), sheets):
    .   (out / file).write_text("\n".join(parts), encoding="utf-8")
    .rite_json(plan_key_path(out), key)
    .eturn out


# ---------------------------------------------------------------- 用紙：英文

def batch_dir(root: Path, ex: Exam, batch: str, rnd: int) -> Path:
    .eturn root / ".cache" / ex.name / "review" / batch / f"r{rnd}"


def shuffled(root: Path, ex: Exam, ids: list[str], seed: str) -> list[tuple[str, dict, list[dict], dict | None]]:
    .""用紙に並べる順の [(番号, 問題, 並べ替えた選択肢, シナリオ)]。シナリオのある試験は、同じシナリオの問題を続ける。"""
    .s = cc.load_questions(root / "data" / "questions", ex.name, ids)
    .xam_file = read_json(root / "data" / "exams" / f"{ex.name}.json")
    .cen = {s["id"]: s for s in exam_file.get("scenarios", [])}
    .ng = random.Random(seed)
    .s.sort(key=lambda q: q["id"])
    .ng.shuffle(qs)  # 番号の順から、どの問題かを推し量らせない
    .rder = list(dict.fromkeys(q.get("scenario") for q in qs))
    .s.sort(key=lambda q: order.index(q.get("scenario")))
    .ut = []
    .or n, q in enumerate(qs, 1):
    .   opts = list(q["en"]["options"])
    .   random.Random(f"{seed}:{q['id']}").shuffle(opts)
    .   out.append((f"Q{n}", q, opts, scen.get(q.get("scenario"))))
    .eturn out


def key_entry(q: dict, opts: list[dict]) -> dict:
    .ase = {"id": q["id"], "sha256": cc.review_sha256(q)}
    .f q["type"] == "dropdown":
    .   names = {c["id"]: c["text"] for c in q["en"]["choices"]}
    .   rows = {str(i): o["id"] for i, o in enumerate(opts, 1)}
    .   return {**base, "type": "dropdown", "rows": rows, "answer": {k: names[q["answer"][oid]] for k, oid in rows.items()}}
    .etters = {cc.LETTERS[i]: o["id"] for i, o in enumerate(opts)}
    .eturn {**base, "letters": letters, "answer": [x for x, oid in letters.items() if oid in q["answer"]], "select": q["select"]}


def option_lines(q: dict, opts: list[dict], *, intended: bool) -> str:
    .f q["type"] == "dropdown":
    .   names = {c["id"]: c["text"] for c in q["en"]["choices"]}
    .   rows = [f"{i}. {o['text']}" + (f" — intended: {names[q['answer'][o['id']]]}" if intended else "") for i, o in enumerate(opts, 1)]
    .   return f"Answers: {' / '.join(names.values())}\n\n" + "\n".join(rows)
    .eturn "\n".join(f"{cc.LETTERS[i]}. {o['text']}" + (" (intended answer)" if intended and o["id"] in q["answer"] else "")
    .                for i, o in enumerate(opts))


def intended_blocks(rows) -> list[str]:
    .""設計の筋と現場の確認の用紙に並べる問題（正解の印つき）。"""
    .eturn [f"### {label}\n\n" + (f"Scenario: {sc['description']['en']}\n\n" if sc else "")
    .       + f"{q['en']['question']}\n\n{option_lines(q, opts, intended=True)}\n" for label, q, opts, sc in rows]


def make_sheets(root: Path, ex: Exam, batch: str, rnd: int, ids: list[str]) -> Path:
    .""①解く役 ②選択肢だけ ③設計の筋 ④現場の確認の用紙と、1つの鍵を作る。番号と選択肢の並びは4枚とも同じ。"""
    .ad = errors_about(root, ex, ids)
    .f bad:
    .   fail("\n".join(["確認ツールのエラーがあります。用紙を作らずに「直す」にしてください:"] + [f"- {e}" for e in bad]))
    .ows = shuffled(root, ex, ids, f"{ex.name}:{batch}:{rnd}")
    .eads = {"realism/design.md": sheet_head(root, "design.md"), "realism/realism.md": sheet_head(root, "realism.md")}
    .olve = [cc.SOLVER_FULL if any(sc for *_, sc in rows) else cc.SOLVER_FULL.replace(cc.SCENARIO_LINE, "")]
    .nly, current = [OPTIONS_ONLY], None
    .or label, q, opts, sc in rows:
    .   if sc and sc["id"] != current:
    .       current = sc["id"]
    .       solve.append(f"## Scenario: {sc['name']['en']}\n\n{sc['description']['en']}\n")
    .   lines = option_lines(q, opts, intended=False)
    .   solve.append(f"### {label}\n\n{q['en']['question']}\n\n{lines}\n")
    .   how = ("Choose one answer for every row." if q["type"] == "dropdown" else
    .          "Choose one option." if q["select"] == 1 else f"Choose {q['select']} options.")
    .   only.append(f"### {label}\n\n{how}\n\n{lines}\n")
    .ut = batch_dir(root, ex, batch, rnd)
    .ew_folder(out)
    .out / "realism").mkdir()
    .or name, parts in (("sheet.md", solve), ("options-only.md", only), *((n, [h, *intended_blocks(rows)]) for n, h in heads.items())):
    .   (out / name).write_text("\n".join(parts), encoding="utf-8")
    .rite_json(out / "key.json", {label: key_entry(q, opts) for label, q, opts, _ in rows})
    .eturn out


def make_again(root: Path, ex: Exam, batch: str, rnd: int, ids: list[str]) -> Path:
    .""現場の確認役の2回目の用紙。番号は振り直す（1回目の番号が残ると、指摘のあった問題だと分かるため）。"""
    .ase = batch_dir(root, ex, batch, rnd)
    .irst = {k["id"]: k for k in read_json(base / "key.json").values()}
    .ows = shuffled(root, ex, ids, f"{ex.name}:{batch}:{rnd}:again")
    .or _, q, _, _ in rows:
    .   if q["id"] not in first:
    .       fail(f"{q['id']} は、この回の1回目の用紙にありません")
    .   if cc.review_sha256(q) != first[q["id"]]["sha256"]:
    .       fail(f"{q['id']} は、1回目の用紙のあとで変わっています。直した問題は、次の回（r{rnd + 1}）の用紙で見せてください")
    .ut = base / "realism-2"
    .ew_folder(out)
    .out / "realism.md").write_text("\n".join([sheet_head(root, "realism.md"), *intended_blocks(rows)]), encoding="utf-8")
    .rite_json(out / "key.json", {label: key_entry(q, opts) for label, q, opts, _ in rows})
    .eturn out


# ---------------------------------------------------------------- 返事を保存する

def answers_path(sheet: Path) -> Path:
    .""用紙に対応する返事のファイル。並べて動かす役が同じファイルに書かないように、用紙ごとに分ける。"""
    .f sheet.is_dir():
    .   return sheet / "answers.json"  # 計画の確認（用紙3枚で返事は1つ）
    .eturn sheet.parent / ("crosscheck-answers.json" if sheet.name.startswith("crosscheck-") else f"{sheet.stem}-answers.json")


def sheet_labels(sheet: Path) -> list[str]:
    .f sheet.is_dir():
    .   sheet = sheet / "1-options.md"
    .f not sheet.is_file():
    .   fail(f"用紙がありません: {sheet}")
    .ext = sheet.read_text(encoding="utf-8")
    .f sheet.name.startswith("crosscheck-"):
    .   labels = re.findall(r"^[ \t]+- `([^`]+)`", text, re.M)  # 「対象」の下の問題ID
    .lse:
    .   labels = LABEL_RE.findall(text)
    .eturn labels or fail(f"用紙に問題がありません: {sheet}")


def transcript_texts(text: str) -> list[str]:
    .""サブエージェントの記録（1行1つの JSON）から、サブエージェントが書いた文を、新しい順に取り出す。"""
    .ut = []
    .or line in text.splitlines():
    .   try:
    .       m = json.loads(line)
    .   except ValueError:
    .       continue
    .   if not isinstance(m, dict) or m.get("type") != "assistant":
    .       continue
    .   content = (m.get("message") or {}).get("content")
    .   for c in content if isinstance(content, list) else []:
    .       if c.get("type") == "text":
    .           out.append(c.get("text", ""))
    .       elif c.get("type") == "tool_use" and isinstance((c.get("input") or {}).get("message"), str):
    .           out.append(c["input"]["message"])  # 報告を道具で渡す形（SubagentHandback）
    .eturn out[::-1]


def find_answer(texts: list[str], labels: list[str]) -> dict | None:
    .""文の中の JSON のうち、番号がいちばん多く合うもの（同じなら新しいもの）。"""
    .est, hit = None, 0
    .ec = json.JSONDecoder()
    .or text in texts:
    .   at = text.find("{")
    .   while at >= 0:
    .       try:
    .           obj, end = dec.raw_decode(text, at)
    .       except ValueError:
    .           at = text.find("{", at + 1)
    .           continue
    .       n = len(set(obj) & set(labels)) if isinstance(obj, dict) else 0
    .       if n > hit:
    .           best, hit = obj, n
    .       at = text.find("{", end)
    .   if hit == len(labels):
    .       break
    .eturn best


def save(sheet: Path, reply: str, *, transcript: bool) -> tuple[Path, list[str]]:
    .""返事から JSON を取り出して保存する。(保存先, 形の崩れた所) を返す。答えていない問題があれば、保存しない。"""
    .abels = sheet_labels(sheet)
    .ut = answers_path(sheet)
    .f out.exists():
    .   fail(f"もう返事があります: {out}（上書きしません。見直すときは、次の回か realism-2 の用紙を使ってください）")
    .ns = find_answer(transcript_texts(reply) if transcript else [reply], labels)
    .f ans is None:
    .   fail("返事の中に、用紙の番号を使った JSON がありません。同じ用紙で、もう一度頼んでください")
    .issing = [x for x in labels if not isinstance(ans.get(x), dict)]
    .f missing:
    .   fail(f"返事のない問題があります（{', '.join(missing)}）。保存していません。同じ用紙で、もう一度頼んでください")
    .ns = {x: ans[x] for x in labels}
    .rite_json(out, ans)
    .eturn out, [f"{x}: {p}" for x in labels for p in shape_problems(out.name, ans[x])]


def checks_of(answer_file: str) -> tuple[str, ...]:
    .eturn {"design-answers.json": DESIGN, "realism-answers.json": REALISM, "answers.json": PLAN}.get(answer_file, ())


def shape_problems(answer_file: str, a: dict) -> list[str]:
    .""返事1問の、形の崩れ。黙って「指摘なし」とみなさないために使う。"""
    .ut = [f"{c} に ok（true か false）がありません" for c in checks_of(answer_file)
    .      if not (isinstance(a.get(c), dict) and isinstance(a[c].get("ok"), bool))]
    .f answer_file in ("sheet-answers.json", "options-only-answers.json") and not isinstance(a.get("choice"), (list, dict)):
    .   out.append("choice がありません")
    .f answer_file == "sheet-answers.json" and not isinstance(a.get("also_defensible"), list):
    .   out.append("also_defensible がありません")
    .f answer_file in ("options-only-answers.json", "answers.json") and a.get("why") not in WHYS:
    .   out.append(f"why が {'・'.join(WHYS)} のどれでもありません（{a.get('why')!r}）")
    .f answer_file == "crosscheck-answers.json":
    .   out += [f"{k} が配列ではありません" for k in ("plan", "sources", "gaps") if not isinstance(a.get(k), list)]
    .   if isinstance(a.get("sources"), list) and not any(isinstance(s, dict) and s.get("why_checked") == "correct" for s in a["sources"]):
    .       out.append("正解の主張（why_checked: correct）を確かめていません")
    .eturn out


# ---------------------------------------------------------------- 返事を見る

def picked(k: dict, choice) -> tuple[bool, str]:
    .""選んだ答えが合ったかと、表示の文。"""
    .f k.get("type") == "dropdown":
    .   choice = choice if isinstance(choice, dict) else {}
    .   hit = [i for i, a in k["answer"].items() if str(choice.get(i, "")).strip().lower() == a.lower()]
    .   return len(hit) == len(k["answer"]), f"{len(hit)}/{len(k['answer'])}行"
    .ot = sorted({str(x).strip().upper() for x in (choice if isinstance(choice, list) else [choice]) if x})
    .eturn got == sorted(k["answer"]), ",".join(got) or "-"


def source_ids(k: dict, marks) -> str:
    .""用紙の記号を、問題の選択肢の id と並べる（B → B（問題の c））。"""
    .ames = k.get("rows") or k.get("letters") or {}
    .eturn "、".join(f"{m}（問題の {names[str(m)]}）" if str(m) in names else str(m) for m in marks)


def disputed(k: dict, choice) -> set[str]:
    .""正解と、選んだ答えの記号。ドロップダウンでは、合わなかった行の番号。"""
    .f k.get("type") == "dropdown":
    .   choice = choice if isinstance(choice, dict) else {}
    .   return {i for i, a in k["answer"].items() if str(choice.get(i, "")).strip().lower() != a.lower()}
    .eturn set(k["answer"]) | {str(x).strip().upper() for x in (choice if isinstance(choice, list) else [choice]) if x}


def missed(k: dict, choice, got: str) -> str:
    .f k.get("type") == "dropdown":
    .   choice = choice if isinstance(choice, dict) else {}
    .   return "合わなかった行：" + "、".join(f"{i}（問題の {k['rows'][i]}）を {choice.get(i, '-')} とした（正解は {k['answer'][i]}）"
    .                               for i in k["answer"] if i in disputed(k, choice))
    .eturn f"{got} を選んだ（正解は {source_ids(k, k['answer'])}）"


def note_lines(a: dict, checks: tuple[str, ...], *, notes: bool) -> list[str]:
    .""不合格の確認と、（notes なら）合格のままの注意。"""
    .ut = []
    .or c in checks:
    .   v = a.get(c) if isinstance(a.get(c), dict) else {}
    .   note = str(v.get("note") or "").strip()
    .   if v.get("ok") is False:
    .       out.append(f"× {c}：{note or '（説明なし）'}")
    .   elif notes and note:
    .       out.append(f"注意 {c}：{note}")
    .eturn sorted(out, key=lambda x: not x.startswith("×"))  # 不合格を先に


def flags(a: dict, checks: tuple[str, ...]) -> list[str]:
    .eturn [c for c in checks if isinstance(a.get(c), dict) and a[c].get("ok") is False]


def optional(path: Path) -> dict | None:
    .eturn read_json(path) if path.is_file() else None


def guess_counts(rows: list[tuple[bool, str]]) -> str:
    . = Counter(w for ok, w in rows if ok)
    .eturn (f"選択肢だけで当たった数：{sum(ok for ok, _ in rows)}／{len(rows)}（"
    .       + "、".join(f"{w} {c[w]}" for w in WHYS) + "）")


def record_once(folder: Path, record: Path, key: dict) -> bool:
    .""realism-answers.json を realism.json に記録する。同じ返事を2回数えない。"""
    .ark, sha = folder / "recorded.txt", file_sha(folder / "realism-answers.json")
    .f mark.is_file() and mark.read_text(encoding="utf-8").strip() == sha:
    .   return False
    .c.record_realism(folder, record, datetime.date.today().isoformat(), key)
    .ark.write_text(sha + "\n", encoding="utf-8")
    .eturn True


def show(root: Path, ex: Exam, batch: str, rnd: int) -> str:
    .""返事を集めて、問題ごとに1行（review/<バッチ>.md の表の形）と、指摘のある問題の中身だけを返す。"""
    .ase = batch_dir(root, ex, batch, rnd)
    .ey = read_json(base / "key.json")
    .iles = {"解く役": base / "sheet-answers.json", "選択肢だけ": base / "options-only-answers.json",
    .        "設計": base / "realism" / "design-answers.json", "現場": base / "realism" / "realism-answers.json",
    .        "突き合わせ": base / "crosscheck-answers.json"}
    .ns = {role: optional(p) for role, p in files.items()}
    .ecord = root / ex.docs / "review" / "realism.json"
    .ut = []
    .f ans["現場"] is not None and record_once(base / "realism", record, key):
    .   out.append(f"現場の確認を {record.relative_to(root)} に記録しました")
    .econd: dict[str, dict] = {}
    .f (base / "realism-2" / "realism-answers.json").is_file():
    .   key2 = read_json(base / "realism-2" / "key.json")
    .   if record_once(base / "realism-2", record, key2):
    .       out.append(f"現場の確認の2回目を {record.relative_to(root)} に記録しました")
    .   a2 = read_json(base / "realism-2" / "realism-answers.json")
    .   second = {k["id"]: a2.get(label, {}) for label, k in key2.items()}
    .aiting = [role for role, a in ans.items() if a is None]
    .f waiting:
    .   out.append(f"まだ返事がない役：{'、'.join(waiting)}")
    .ut += ["", "| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 直すこと（1行） |", "|---|---|---|---|---|---|---|---|---|"]
    .etails, guesses, clean = [], [], []
    .or label, k in key.items():
    .   iid, cells, lines = k["id"], {}, []
    .   for role, a in ans.items():
    .       v = None if a is None else a.get(iid if role == "突き合わせ" else label)
    .       if v is None:
    .           cells[role] = "—" if a is None else "返事なし"
    .           if a is not None:
    .               lines.append(f"{role}：返事がありません")
    .           continue
    .       broken = shape_problems(files[role].name, v)
    .       lines += [f"{role}：返事の形が違います（{p}）" for p in broken]
    .       if role == "解く役":
    .           ok, got = picked(k, v.get("choice"))
    .           also = v.get("also_defensible") if isinstance(v.get("also_defensible"), list) else []
    .           cells[role] = f"{'○' if ok else '×'}（{v.get('confidence', '-')}）" + (" 他の候補" if also else "")
    .           if not ok or also:
    .               lines.append(f"解く役：{'正解' if ok else missed(k, v.get('choice'), got)}"
    .                            + (f"。ほかに守れる答え：{source_ids(k, also)}" if also else ""))
    .               reasons = v.get("reasons") if isinstance(v.get("reasons"), dict) else {}
    .               lines += [f"  {m}：{t}" for m, t in reasons.items() if str(m) in disputed(k, v.get("choice")) | set(map(str, also))]
    .       elif role == "選択肢だけ":
    .           ok, got = picked(k, v.get("choice"))
    .           why = v.get("why") if v.get("why") in WHYS else "?"
    .           guesses.append((ok, why))
    .           cells[role] = f"{'当' if ok else '外'}（{why}）"
    .           if ok and why not in ("principle", "guess"):
    .               lines.append(f"選択肢だけ：当たり（{why}）。{v.get('reason', '')}")
    .       elif role == "突き合わせ":
    .           issues = [f"{x.get('issue')}（{x.get('where')}）：{x.get('detail')}" for x in v.get("plan") or [] if isinstance(x, dict)]
    .           issues += [f"{x.get('result')}（{x.get('why_checked')}）：{x.get('claim')} ／ {x.get('source')} {x.get('chunk')}「{x.get('quote')}」"
    .                      for x in v.get("sources") or [] if isinstance(x, dict) and x.get("result") != "supported"]
    .           issues += [f"差 {x.get('id')}：{x.get('detail')}" for x in v.get("gaps") or [] if isinstance(x, dict)]
    .           cells[role] = f"指摘 {len(issues)}" if issues else "OK"
    .           lines += [f"突き合わせ：{x}" for x in issues]
    .       else:
    .           checks = checks_of(files[role].name)
    .           bad = flags(v, checks)
    .           cells[role] = "、".join(bad) or "OK"
    .           if role == "現場" and iid in second:
    .               again = flags(second[iid], checks)
    .               both = [c for c in bad if c in again]
    .               cells[role] = f"2回とも {'、'.join(both)}" if both else "OK（1回だけ）" if bad else "OK"
    .               lines += [f"現場（2回目）：{x}" for x in note_lines(second[iid], checks, notes=True)]
    .               lines += [f"現場（2回目）：返事の形が違います（{p}）" for p in shape_problems(files[role].name, second[iid])]
    .           lines += [f"{role}：{x}" for x in note_lines(v, checks, notes=role == "現場")]
    .       if broken:
    .           cells[role] = f"{cells[role]}？"
    .   out.append(f"| {iid} |  | {rnd} | " + " | ".join(cells[r] for r in ("解く役", "選択肢だけ", "現場", "設計", "突き合わせ")) + " |  |")
    .   if lines:
    .       details += ["", f"## {iid}（{label}）", ""] + [x if x.startswith("  ") else f"- {x}" for x in lines]
    .   else:
    .       clean.append(iid)
    .f guesses:
    .   out += ["", guess_counts(guesses)]
    .ut += details
    .f clean:
    .   out += ["", f"指摘のない問題：{', '.join(clean)}"]
    .eturn "\n".join(out)


def plan_show(root: Path, ex: Exam, name: str, rnd: int) -> str:
    .""計画の確認の返事のうち、指摘のある問題だけと、選択肢だけの当否を返す。"""
    .older = plan_dir(root, ex, name, rnd)
    .ey, ans = read_json(plan_key_path(folder)), read_json(folder / "answers.json")
    .ut, guesses, clean = [], [], []
    .or label, k in key.items():
    .   a = ans.get(label) if isinstance(ans.get(label), dict) else {}
    .   ok, got = picked(k, a.get("pick"))
    .   why = a.get("why") if a.get("why") in WHYS else "?"
    .   guesses.append((ok, why))
    .   lines = [f"返事の形が違います（{p}）" for p in shape_problems("answers.json", a)]
    .   lines += note_lines(a, PLAN, notes=True)
    .   if ok and why == "shape":
    .       lines.append("選択肢だけで正解を選んだ（shape）。選択肢を直す")
    .   if flags(a, PLAN):
    .       lines += [f"{t}：{a[f]}" for f, t in (("simplest", "いちばん簡単な手"), ("most_serious", "いちばん重い指摘")) if a.get(f)]
    .   head = f"{k['id']}：選択肢だけ {'当' if ok else '外'}（{why}）"
    .   if lines:
    .       out += [f"## {head}", ""] + [f"- {x}" for x in lines] + [""]
    .   else:
    .       clean.append(head)
    .eturn "\n".join([guess_counts(guesses), ""] + out + (["指摘のない問題："] + [f"- {c}" for c in clean] if clean else []))


# ---------------------------------------------------------------- 判定

def write_verdicts(root: Path, ex: Exam, batch: str, rnd: int, verdict: str, ids: list[str],
    .              user: str | None, note: str | None) -> list[str]:
    .""判定を verdicts.json に書く。sha256 は、レビューの用紙（その回の key.json）に出した問題のもの。"""
    .ath = root / ex.docs / "review" / "verdicts.json"
    .ata = read_json(path) if path.is_file() else {
    .   "_comment": "Review verdicts, written by ./dev review verdict (docs/authoring/review.md, section 5). sha256: the reviewed "
    .               "question without ja and supplement; doc_gaps: the reviewed notes (en and references); user: pending, ok or ng."}
    .ey_file = batch_dir(root, ex, batch, rnd) / "key.json"
    .een = {k["id"]: k["sha256"] for k in read_json(key_file).values()} if key_file.is_file() else {}
    .uestions = {} if verdict == "drop" else {q["id"]: q for q in cc.load_questions(root / "data" / "questions", ex.name, ids)}
    .aps_at = cc.gap_dir(root / "data" / "questions", ex.name)
    .ntries, out = {}, []
    .or iid in ids:
    .   old = data.get(iid) if isinstance(data.get(iid), dict) else {}
    .   if old.get("round", 0) > rnd:
    .       fail(f"{iid} には、もう {old['round']} 回目の判定があります（いま書こうとしたのは {rnd} 回目）")
    .   entry = {"verdict": verdict, "round": rnd}
    .   remarks = []
    .   if verdict != "drop":
    .       q = questions[iid]
    .       sha = cc.review_sha256(q)
    .       if iid in seen and seen[iid] != sha:
    .           fail(f"{iid} は、{rnd} 回目の用紙を作ったあとで変わっています。見ていない版に判定を付けられません。"
    .                f"直したあとの判定なら、回を {rnd + 1} にしてください")
    .       if iid not in seen:
    .           remarks.append("この回の用紙にない問題なので、今の問題を見たものとして記録")
    .       entry["sha256"] = sha
    .   entry["batch"] = batch
    .   if verdict != "drop" and questions[iid].get("doc_gaps"):
    .       entry["doc_gaps"] = {}
    .       for gid in questions[iid]["doc_gaps"]:
    .           gap = gaps_at / f"{gid}.json"
    .           if not gap.is_file():
    .               fail(f"{iid} の「注意」がありません: {gap.relative_to(root)}")
    .           entry["doc_gaps"][gid] = cc.gap_sha256(read_json(gap))
    .   said = user or old.get("user")
    .   if user is None and said == "ng" and verdict == "pass":
    .       said = "pending"  # 指摘を受けて直した問題は、もう一度見せる（review.md の「8」）
    .       remarks.append("ユーザーの指摘を直した問題なので、user を pending にした")
    .   if said and verdict != "drop":
    .       entry["user"] = said
    .   if note:
    .       entry["note"] = note
    .   entries[iid] = entry
    .   out.append(f"{iid}  {verdict}  {rnd}回目" + (f"  user: {entry['user']}" if "user" in entry else "")
    .              + (f"  「注意」 {', '.join(entry['doc_gaps'])}" if "doc_gaps" in entry else "")
    .              + (f"  （{'。'.join(remarks)}）" if remarks else ""))
    .   if verdict == "drop":
    .       left = [p.relative_to(root).as_posix() for p in (
    .           root / ex.docs / "plan" / f"d{ex.id_re.match(iid).group(1)}" / f"{iid}.json",
    .           root / "data" / "questions" / ex.name / f"d{ex.id_re.match(iid).group(1)}" / f"{iid}.json") if p.is_file()]
    .       out += [f"  消すファイル: {p}" for p in left]
    .rite_json(path, {**data, **entries})
    .eturn out


def positive(v: str) -> int:
    . = v.removeprefix("r")
    .f not v.isdigit() or int(v) < 1:
    .   raise argparse.ArgumentTypeError("回は1以上の数にしてください")
    .eturn int(v)


def name_arg(v: str) -> str:
    .f not NAME_RE.match(v):
    .   raise argparse.ArgumentTypeError("バッチとスキルの名前は、英数字と . - だけにしてください")
    .eturn v


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    .p = argparse.ArgumentParser(prog="./dev review", description="自作の問題のレビュー（plan_format 2 の試験）")
    .ub = ap.add_subparsers(dest="cmd", required=True)

    .ef add(name: str, text: str, *, batch: bool) -> argparse.ArgumentParser:
    .   p = sub.add_parser(name, help=text, description=text)
    .   p.add_argument("exam", help="試験ID")
    .   if batch:
    .       p.add_argument("batch", type=name_arg, help="バッチ（pilot、b01 など）")
    .       p.add_argument("round", type=positive, help="何回目のレビューか")
    .   else:
    .       p.add_argument("name", type=name_arg, help="スキル（1.1 など）")
    .       p.add_argument("--round", type=positive, default=1, help="何回目の確認か（2回目からは別のフォルダ）")
    .   return p
    .dd("plan-sheets", "計画の確認の用紙3枚と鍵を作る", batch=False).add_argument("--ids", required=True)
    .dd("plan-show", "計画の確認の返事のうち、指摘のある問題だけを出す", batch=False)
    .dd("sheets", "英文の用紙4枚と鍵を作る", batch=True).add_argument("--ids", required=True)
    .dd("again", "現場の確認役の2回目の用紙を作る", batch=True).add_argument("--ids", required=True)
    .dd("show", "返事を集め、指摘のある問題だけを出す。現場の確認を realism.json に記録する", batch=True)
    . = add("verdict", "判定を verdicts.json に書く", batch=True)
    ..add_argument("verdict", choices=("pass", "fix", "drop"))
    ..add_argument("ids")
    ..add_argument("--user", choices=sorted(cc.USER_CHECKS), help="ユーザーの確認（関門②③）")
    ..add_argument("--note")
    . = sub.add_parser("save", help="返事を確かめて、用紙のとなりに保存する")
    ..add_argument("sheet", type=Path, help="用紙（計画の確認は、用紙のフォルダ）")
    ..add_argument("reply", help="返事のファイル（- は標準入力）")
    ..add_argument("--transcript", action="store_true", help="返事が、サブエージェントの記録（.jsonl）")
    .rgs = ap.parse_args(argv)

    .f args.cmd == "save":
    .   text = sys.stdin.read() if args.reply == "-" else Path(args.reply).read_text(encoding="utf-8")
    .   out, problems = save(args.sheet, text, transcript=args.transcript)
    .   print(f"保存しました: {out}")
    .   for p_ in problems:
    .       print(f"返事の形が違います  {p_}")
    .   return 0
    .x = exam_v2(root, args.exam)
    .f args.cmd == "show":
    .   print(show(root, ex, args.batch, args.round))
    .lif args.cmd == "plan-show":
    .   print(plan_show(root, ex, args.name, args.round))
    .lse:
    .   ids = full_ids(ex, args.ids)
    .   if args.cmd == "verdict":
    .       print("\n".join(write_verdicts(root, ex, args.batch, args.round, args.verdict, ids, args.user, args.note)))
    .   else:
    .       out = (make_plan_sheets(root, ex, args.name, args.round, ids) if args.cmd == "plan-sheets"
    .              else (make_sheets if args.cmd == "sheets" else make_again)(root, ex, args.batch, args.round, ids))
    .       print(f"{len(ids)}問の用紙を作りました:")
    .       for f in sorted(out.rglob("*.md")):
    .           print(f"  {f.relative_to(root)}")
    .eturn 0


if __name__ == "__main__":
    .ys.exit(main())
