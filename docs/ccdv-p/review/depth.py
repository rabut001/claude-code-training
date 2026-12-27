#!/usr/bin/env python3
"""問題に要る知識の深さを、公式サンプルを伏せて混ぜて判定させる用紙を作り、返事を集計する（exam.md の「7-1」）。

    python3 docs/ccdv-p/review/depth.py sheet <名前> 1.1-001,1.1-003     # .cache/ccdv-p/depth/<名前>.md を作る
    python3 docs/ccdv-p/review/depth.py show <名前> <返事か .output のファイル>

用紙は、新しい exam-reader に、フルパスだけを渡す。深さ1（読めば決まる）の問題は、筋を直す。
"""
import json, random, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; OUT = ROOT / ".cache/ccdv-p/depth"
TASK = """You will judge how deep the knowledge is that each multiple-choice question needs. All questions come from one pool of drafts for a professional certification exam about building with Claude. Their sources differ; do not guess the source. The marked answer is given and is correct.

For each question, decide:
- need: the deepest knowledge that is really required to pick the marked answer over the MOST tempting wrong option.
  1 = careful reading plus common sense: the text itself states the facts that settle it
  2 = general software engineering, operations, security or statistics knowledge
  3 = general knowledge of LLM applications (agents, RAG, prompts, evaluation, caching), not tied to one vendor
  4 = documented behavior of the Claude API, Claude Code, the Agent SDK, Managed Agents or MCP that a person could not work out by reasoning
- outsider: would a strong backend engineer with no LLM or Claude experience pick the marked answer? "likely", "unsure" or "unlikely"
- tempting: how many wrong options (0-4) would really attract a candidate who has used Claude but has a gap in this topic
- term: does the question or its options use a specialist term that the candidate must understand to answer, without the text explaining it? "yes" or "no"

Judge each question on its own. Be strict and use the whole scale. Return one line per question and nothing else, in this form:
Q1|need|outsider|tempting|term
"""


def officials():
    for src, name in (("S01", "P"), ("S02", "F")):
        t = "\n".join(x for x in (ROOT / f".cache/ccdv-p/sources/chunks/{src}.md").read_text(encoding="utf-8").split("\n")
                      if not re.search(r"Claude Certification Program|Exam guide\s*$", x))
        ans = dict(re.findall(r"Sample (\d+): ([A-E])\b", t)); body = t[t.index("Sample 1 ·"):t.rindex("Answer key")]
        for m in re.finditer(r"Sample (\d+) ·[^\n]*\n(.*?)(?=Sample \d+ ·|\Z)", body, re.S):
            p = re.split(r"\n\s*([A-E])\.\s+", m[2])
            yield f"公式 {name}{m[1]}", " ".join(p[0].split()), [(p[i], " ".join(p[i + 1].split())) for i in range(1, len(p) - 1, 2)], ans[m[1]]


def main():
    cmd, name, arg = sys.argv[1:4]
    if cmd == "sheet":
        items = list(officials())
        for i in arg.split(","):
            q = json.loads((ROOT / f"data/questions/ccdv-p/d{i[0]}/ccdvp-og-{i}.json").read_text(encoding="utf-8"))
            items.append((i, q["en"]["question"], [(o["id"].upper(), o["text"]) for o in q["en"]["options"]], ", ".join(q["answer"]).upper()))
        random.Random(name).shuffle(items); OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"{name}.md").write_text(TASK + "".join(f"\n### Q{n}\n{s}\n" + "\n".join(f"{a}. {t}" for a, t in o) + f"\nMarked answer: {k}\n" for n, (_, s, o, k) in enumerate(items, 1)), encoding="utf-8")
        (OUT / f"{name}.key.json").write_text(json.dumps({f"Q{n}": x[0] for n, x in enumerate(items, 1)}), encoding="utf-8")
        print(OUT / f"{name}.md", f"（{len(items)}問。うち公式6問）")
    else:
        key = json.loads((OUT / f"{name}.key.json").read_text(encoding="utf-8"))
        got = {m[1]: m.groups()[1:] for m in re.finditer(r"(Q\d+)\|([1-4])\|(likely|unsure|unlikely)\|([0-4])\|(yes|no)", Path(arg).read_text(encoding="utf-8", errors="replace"))}
        for q, i in sorted(key.items(), key=lambda x: x[1]):
            r = got.get(q); print(i, "返事なし" if r is None else f"深さ{r[0]} 経験なしでも:{r[1]} 迷う誤り:{r[2]} 用語:{r[3]}" + ("  ← 直す" if r[0] == "1" and not i.startswith("公式") else ""))


if __name__ == "__main__":
    main()
