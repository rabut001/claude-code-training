# 公式サンプルと比べる用紙

`exam-reader` に見せる1枚。使い方は `docs/authoring/character.md` の「5」。`./dev review likeness` が、`### Q1` の前までを使い、公式サンプルと問題を並べる。

---8<---
# Compare practice questions with official samples

First come official sample questions from several certification exams (Set 1, Set 2, and so on). Then come practice questions. Judge how closely each practice question matches the *kind of question* each set asks.

Topics overlap across the exams, and all of them concern systems built with Claude, so do not judge by topic or by length.

For each set, write one or two sentences: what decides the answer, and what the stem spends its words on.

Then, for each practice question, write in one short phrase what decides the answer, and give a score from 1 to 5 for every set: 5 = could sit among that set's samples unnoticed; 3 = related, but noticeably different; 1 = a different kind of question. A question may score high for several sets or for none. If its best score is 3 or less, say in "apart" what sets it apart from the samples; otherwise leave "apart" empty.

Reply with a single JSON object, with no other text, covering every set and every question:

{"sets": {"1": "...", "2": "..."},
 "Q1": {"decides": "...", "scores": {"1": 2, "2": 4}, "apart": ""}}

### Q1
---8<---
