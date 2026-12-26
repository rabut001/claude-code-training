"""見本や試作が、公式サンプルに似ているかを確かめる用紙と集計（./dev review likeness・likeness-show）。

手順は docs/authoring/character.md の「5」。1問ずつの合否には使わない（まとまりで見る）。
- 用紙：.cache/<試験ID>/likeness/<名前>/likeness.md。公式サンプル（likeness/sets/ の1試験1ファイル）、問題の順に並べる
- ほかの自作の試験の問題を混ぜ、どれが対象かを分からなくする
- 鍵はフォルダの外（<名前>-key.json）に置く
"""
from __future__ import annotations

import random
from pathlib import Path

from exam_config import configured_exams

GOOD = 4        # この点以上を「似ている」と数える
ANY = 0.75      # どれかの試験のサンプルに似ている問題の割合の目安
OWN = 0.5       # 自分の試験のサンプルに似ている問題の割合の目安
OTHERS = 4      # 混ぜる、ほかの試験の問題の数


def folder(root: Path, exam: str) -> Path:
    return root / ".cache" / exam / "likeness"


def draft_items(path: Path, read_json, fail) -> list[tuple[str, str, list[str]]]:
    """見本のファイル [{id, question, options}] を読む。"""
    data = read_json(path)
    ok = isinstance(data, list) and data and all(
        isinstance(d, dict) and isinstance(d.get("id"), str) and isinstance(d.get("question"), str)
        and isinstance(d.get("options"), list) and len(d["options"]) > 1 and all(isinstance(o, str) for o in d["options"]) for d in data)
    if not ok or len({d["id"] for d in data}) != len(data):
        fail(f'{path} は [{{"id": "s1", "question": "…", "options": ["…", "…"]}}] の形にしてください（id は重ねない）')
    return [(d["id"], d["question"], d["options"]) for d in data]


def as_items(questions: list[dict], fail) -> list[tuple[str, str, list[str]]]:
    if any(q["type"] == "dropdown" for q in questions):
        fail("ドロップダウンの問題は比べられません（公式サンプルにないため）。--ids から外してください")
    return [(q["id"], q["en"]["question"], [o["text"] for o in q["en"]["options"]]) for q in questions]


def other_items(root: Path, exam: str, rng: random.Random, read_json) -> list[tuple[str, str, list[str]]]:
    paths = [p for e in configured_exams(root) if e != exam for p in sorted((root / "data/questions" / e).rglob("*.json"))]
    rng.shuffle(paths)
    out = []
    for p in paths:
        q = read_json(p)
        if q.get("type") == "single":
            out.append((q["id"], q["en"]["question"], [o["text"] for o in q["en"]["options"]]))
        if len(out) == OTHERS:
            break
    return out


def make(root: Path, exam: str, name: str, items, *, head: str, new_folder, write_json, read_json, fail) -> Path:
    base = folder(root, exam)
    sets = sorted((base / "sets").glob("*.md"))
    if base / "sets" / f"{exam}.md" not in sets or len(sets) < 2:
        fail(f"公式サンプルを置いてください: {base}/sets/{exam}.md と、ほかの試験を1つ以上（docs/authoring/character.md の「5」）")
    rng = random.Random(f"{exam}:{name}")
    rng.shuffle(sets)
    rows = [("target", *x) for x in items] + [("other", *x) for x in other_items(root, exam, rng, read_json)]
    rng.shuffle(rows)
    parts = [head] + [f"## Set {n}\n\n{p.read_text(encoding='utf-8').strip()}\n" for n, p in enumerate(sets, 1)] + ["## Practice questions\n"]
    key = {"own": str([p.stem for p in sets].index(exam) + 1), "sets": {str(n): p.stem for n, p in enumerate(sets, 1)}, "questions": {}}
    for n, (kind, iid, question, options) in enumerate(rows, 1):
        options = list(options)
        rng.shuffle(options)
        parts.append(f"### Q{n}\n\n{question}\n\n" + "\n".join(f"{chr(65 + i)}. {o}" for i, o in enumerate(options)) + "\n")
        key["questions"][f"Q{n}"] = {"kind": kind, "id": iid}
    out = base / name
    new_folder(out)
    (out / "likeness.md").write_text("\n".join(parts), encoding="utf-8")
    write_json(base / f"{name}-key.json", key)
    return out


def shape_problems(a: dict) -> list[str]:
    s = a.get("scores")
    if isinstance(s, dict) and s and all(isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= 5 for v in s.values()):
        return []
    return ["scores が、組ごとの1〜5の点になっていません"]


def show(root: Path, exam: str, name: str, *, read_json, fail) -> str:
    base = folder(root, exam)
    key, ans = read_json(base / f"{name}-key.json"), read_json(base / name / "likeness-answers.json")
    own, good, some, nearest, lines = key["own"], 0, 0, {}, []
    rows = [(k["id"], ans.get(label) or {}) for label, k in key["questions"].items() if k["kind"] == "target"]
    for iid, a in sorted(rows, key=lambda x: x[0]):
        if shape_problems(a) or own not in a["scores"]:
            fail(f"{iid} の点がありません。同じ用紙で、もう一度頼んでください")
        mine = a["scores"][own]
        best = max(a["scores"].values())
        good += mine >= GOOD
        some += best >= GOOD
        if mine < GOOD <= best:
            for n, v in a["scores"].items():
                if v == best and n in key["sets"]:
                    nearest[key["sets"][n]] = nearest.get(key["sets"][n], 0) + 1
        rest = "、".join(f"{key['sets'][n]} {v}" for n, v in sorted(a["scores"].items()) if n != own and n in key["sets"])
        lines.append(f"{'○' if mine >= GOOD else '△' if best >= GOOD else '×'} {iid}  {mine}点（{rest}）  {a.get('decides', '')}"
                     + (f"\n    違う所：{a['apart']}" if a.get("apart") else ""))
    stop = "ユーザーに見せる前に止める（docs/authoring/character.md の「5」）"
    lines.append(f"どれかの試験のサンプルに似ている問題（{GOOD}点以上）：{some}／{len(rows)}。"
                 + ("目安（4分の3）を満たしています" if some >= ANY * len(rows) else f"目安（4分の3）より少ない。{stop}"))
    lines.append(f"{exam} のサンプルに似ている問題：{good}／{len(rows)}。"
                 + ("目安（半分）を満たしています" if good >= OWN * len(rows) else f"目安（半分）より少ない。{stop}")
                 + ("（ほかの試験に近いもの：" + "、".join(f"{e} {n}" for e, n in sorted(nearest.items())) + "）" if nearest else ""))
    return "\n".join(lines)
