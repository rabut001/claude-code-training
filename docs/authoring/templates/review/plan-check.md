# 計画の確認の用紙

現場の確認役に、計画の段階で見せる3枚。使い方は `docs/authoring/plan-loop.md` の「3」。`---8<---` の間を、それぞれ1つのファイルにする。`Q1` などの番号は、どの用紙でも同じ問題を指す。

## `1-options.md`

選択肢の順番は混ぜる。印は付けない。

---8<---
# Part 1: options only

Read this part first. Before you open part 2, write down your pick for each question.

You see only the final question and the options, not the situation. For each, say which option you would pick, how sure you are (1-5), and what made you pick it: `principle` (it is what good practice says), `shape` (it stands out: more specific, more complete, the others are weak), or `guess`.

If a question says to choose more than one option, pick that many. If it lists numbered rows and a list of answers instead of options, pick one answer for every row.

### Q1

<question>

A. <point>
B. <point>
C. <point>
D. <point>
---8<---

## `2-story.md`

選択肢の並びは1枚目と同じ。計画に `show` があれば、`situation` のあとに並べる。正解に `(intended answer)` を付ける。ドロップダウンは、行ごとに ` — intended: <答え>` を付ける。

---8<---
# Part 2: the story

Now you see the situation behind each question and the intended answer. The situation is a design note, longer than the final question will be. Do not re-solve the question. Read it as an experienced practitioner in that industry who also runs AI agents in production.

First write a short **walkthrough**: the key event, who or what produces it and from what information, and how it would normally be noticed. Then name the **simplest thing that team would really do**, before you compare it with the options. Then answer:

1. **cause** — Does each event have a plausible cause, given what each person, system, and agent is said to know?
2. **obvious_check** — Does the story rely on people skipping a check they would obviously make, or on nobody noticing something the next routine run or report would show?
3. **better_fix** — Is the simplest thing you named missing from the options and not ruled out by the situation? Plain code, a required form field, or an ordinary procedure all count.
4. **wording** — Is every part, person, and term introduced, and can it be read only one way? If one example is given (one session, one case), does the text say which group it belongs to?

Flag only what a practitioner would raise. Put minor remarks in the note and keep "ok": true. Leave the note empty when you have no remark; do not explain why something is fine.

### Q1

<situation>

<question>

A. <point> (intended answer)
B. <point>
C. <point>
D. <point>
---8<---

## `3-avoid.md`

計画の `avoid` をそのまま並べる。

---8<---
# Part 3: the writer's own notes

These are the writer's notes on what to keep out of each question. Notes on which fact rules out which option, on arithmetic, and on similar questions are normal. Look for one thing:

5. **loophole** — Does a note show that the writer saw a weakness (a simpler or more effective fix, a doubtful fact, a way another option could also be right) and only decided not to mention it, while the situation itself does not settle it? Leaving out an alternative that is about as good and no simpler than the intended answer is fine.

### Q1

- <avoid>
---8<---

## 返事の形

---8<---
{"Q1": {"pick": "<letter>", "sure": 4, "why": "principle",
  "walkthrough": "...", "simplest": "...",
  "cause": {"ok": true, "note": ""}, "obvious_check": {"ok": true, "note": ""},
  "better_fix": {"ok": false, "note": "..."}, "wording": {"ok": true, "note": ""},
  "loophole": {"ok": true, "note": ""},
  "most_serious": "one sentence, or empty if all ok"}}
---8<---

`pick` は、2つ以上選ぶ問題では配列、ドロップダウンでは行の番号ごとの答えにする（`docs/authoring/templates/briefs/plan-check.md` に書いてある）。
