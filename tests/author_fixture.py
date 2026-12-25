"""計画の形が2の、仮の試験（zz-new）を一時フォルダに作る。author_*.py と dev のテストが使う。"""
import copy
import json
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAM = "zz-new"
IDS = [f"zznew-og-1.1-00{i}" for i in range(1, 5)]
REF = {"title": "Doc", "url": "https://example.com/doc"}
CONF = {
    "schema": 1, "exam": EXAM, "plan_format": 2, "questions_ref": f"app/{EXAM}-batches", "axes": ["setting", "material"],
    "types": ["single", "dropdown"], "asks": ["first-step", "most-effective", "yes-no-effective"], "banned_traps": [],
    "words": {"stem": [1, 60], "stem_max": 80, "option": [1, 40], "dropdown_stem": [1, 60]}, "first_mentions": [], "banned_terms": []}
EXAM_FILE = {
    "schema": 1, "id": EXAM, "code": "ZZ", "name": {"en": "Zz", "ja": "仮"}, "id_prefix": "zznew", "edition": {"from": "2026-12-07", "until": None},
    "exam": {"questions": 4, "minutes": 10, "pass_scaled": 720, "scale_min": 100, "scale_max": 1000, "pass_raw_estimate": 0.72},
    "domains": [{"id": "d1", "name": {"en": "One", "ja": "一"}, "weight": 100, "mock_items": 4}],
    "sources": [{"abbr": "og", "kind": "original", "license": "MIT", "questions": 4}]}
TARGETS = {"total": 4, "domains": {"d1": 4}, "patterns": {"symptom": 4}, "task_statements": {"1.1": {"title": "Skill", "items": 4}},
           "settings": {"clinic": "x", "bank": "y"}, "materials": {"trace": "x", "config": "y"},
           "dropdown": {"total": 1, "six_rows_max": 0, "forms": {"yes-no": 1}}}
WORDS = ["red", "green", "blue", "grey"]


def plan(iid, n):
    return {
        "id": iid, "domain": "d1", "ts": "1.1", "setting": ["clinic", "bank"][n % 2], "material": ["trace", "config"][n % 2],
        "verified": "2026-12-26", "type": "single", "select": 1, "difficulty": 2, "pattern": "symptom", "ask": "first-step",
        "situation": f"Team {WORDS[n]} runs a {WORDS[n]} agent for 40 clerks.", "keep": ["The agent serves clerks."], "withhold": [],
        "question": f"What should team {WORDS[n]} do first?", "tests": "Principle.",
        "correct": [{"point": f"Correct {WORDS[n]} step", "basis": ["S01"]}],
        "wrong": [{"point": f"{w} {WORDS[n]} step", "why_wrong": "No.", "kind": "judgment", "trap": "over-engineered", "basis": []}
                  for w in ("Second", "Third", "Fourth")],
        "references": [REF], "avoid": [f"Wrong option ({w}): ruled out by 40." for w in ("second", "third", "fourth")]}


def dropdown_plan(iid, n):
    p = {k: v for k, v in plan(iid, n).items() if k not in ("correct", "wrong")}
    return {**p, "type": "dropdown", "select": 4, "ask": "yes-no-effective",
            "choices": [{"id": "yes", "text": "Yes"}, {"id": "no", "text": "No"}],
            "rows": [{"point": f"{w} row of the {WORDS[n]} plan is written here", "answer": a, "why": "Because.", "kind": "judgment", "basis": ["S01"]}
                     for w, a in zip(("First", "Second", "Third", "Fourth"), ("yes", "no", "no", "yes"))]}


def question(p):
    head = {"schema": 1, "id": p["id"], "exam": EXAM, "domain": "d1", "subdomain": "1.1 Skill", "type": p["type"], "select": p["select"],
            "difficulty": 2, "tags": []}
    tail = {"ja": {"status": "todo"}, "references": p["references"], "source": {"kind": "original", "license": "MIT"}}
    if p["type"] == "dropdown":
        en = {"question": f"{p['situation']} For each step, select Yes if it helps, or No if not.", "choices": p["choices"],
              "options": [{"id": "abcd"[i], "text": r["point"], "note": "It is so."} for i, r in enumerate(p["rows"])], "explanation": "Use 40."}
        return {**head, "answer": {"abcd"[i]: r["answer"] for i, r in enumerate(p["rows"])}, "en": en, **tail}
    texts = [p["correct"][0]["point"], *(w["point"] for w in p["wrong"])]
    en = {"question": f"{p['situation']} {p['question']}",
          "options": [{"id": "abcd"[i], "text": t, "note": f"Note for {t}."} for i, t in enumerate(texts)], "explanation": "Use 40."}
    return {**head, "answer": ["a"], "en": en, **tail}


def translate(q, status="draft"):
    q = copy.deepcopy(q)
    ja = {"status": status, "question": "40人の事務員が使うエージェントです。最初に何をすべきですか？"}
    if "choices" in q["en"]:
        ja["choices"] = copy.deepcopy(q["en"]["choices"])
    ja["options"] = [{"id": o["id"], "text": f"手順{'あいうえ'[i]}を行う", "note": "理由です。"} for i, o in enumerate(q["en"]["options"])]
    ja["explanation"] = "40を使います。"
    q["ja"] = ja
    return q


GAP = {"schema": 1, "id": "G-1.1-a", "exam": EXAM, "checked": "2026-12-26", "basis": ["S01"], "references": [REF],
       "en": "The exam guide says A. The current documentation says B.", "ja": {"status": "todo"}}


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class Repo:
    """仮のリポジトリ。4問目はドロップダウン。"""

    def __init__(self, case):
        self.root = Path(tempfile.mkdtemp())
        case.addCleanup(shutil.rmtree, self.root)
        dump(self.root / f"docs/{EXAM}/exam.json", CONF)
        dump(self.root / f"docs/{EXAM}/plan/targets.json", TARGETS)
        dump(self.root / f"data/exams/{EXAM}.json", EXAM_FILE)
        dump(self.root / "data/editions.json", {"schema": 1, "checked": "2026-12-26", "exams": {EXAM: "https://example.com/guide"}})
        (self.root / f"docs/{EXAM}/sources.md").write_text("| S01 | Doc | https://example.com/doc | x |\n", encoding="utf-8")
        shutil.copytree(ROOT / "docs/authoring/templates", self.root / "docs/authoring/templates")
        for n, iid in enumerate(IDS):
            p = (dropdown_plan if n == 3 else plan)(iid, n)
            dump(self.plan(iid), p)
            dump(self.question(iid), question(p))

    def plan(self, iid):
        return self.root / f"docs/{EXAM}/plan/d1/{iid}.json"

    def question(self, iid):
        return self.root / f"data/questions/{EXAM}/d1/{iid}.json"

    @property
    def gap(self):
        return self.root / f"data/doc-gaps/{EXAM}/G-1.1-a.json"

    def edit(self, path, **changes):
        dump(path, {**load(path), **changes})

    def add_gap(self, iid, handling="guide"):
        self.edit(self.plan(iid), gaps=[{"id": "G-1.1-a", "handling": handling}])
        if handling == "guide":
            self.edit(self.question(iid), doc_gaps=["G-1.1-a"])
            dump(self.gap, GAP)

    def task(self, ids=tuple(IDS), name=f"docs/tasks/codex-300-{EXAM}-translate-pilot.md", status="未着手", commit="0123456", extra=()):
        """和訳の指示書を、リポジトリのひな形から作る。"""
        text = (ROOT / "docs/authoring/templates/codex/translate.md").read_text(encoding="utf-8")
        files = [self.question(i).relative_to(self.root).as_posix() for i in ids] + list(extra)
        text = text.replace("<試験ID>", EXAM).replace("状態：未着手", f"状態：{status}").replace("<コミット>", commit)
        a, b = text.index("```text\n") + 8, text.rindex("```\n\n## この回だけ")
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text[:a] + "\n".join(files) + "\n" + text[b:], encoding="utf-8")
        return name
