# 設計の筋の用紙

Codex に、用紙だけを渡して聞く1枚（計画も記録も見せない）。使い方は `docs/authoring/review.md` の「2」「3」。`---8<---` の間に問題を並べる。問題の並べ方、番号、正解の印は `realism.md` と同じにする。

- 聞くのは設計の筋だけ。言葉と、人の当然の確認は聞かない（Codex はそこが弱く、現場の確認役が見る。`docs/tasks/claude-005-authoring-process/review-eval.md`）。

---8<---
# Design review

These are draft questions for a professional certification exam about building with Claude, Anthropic's AI model. Each shows the question, the options, and the intended answer. You are a senior systems architect. Review only the design logic. Do not comment on wording, style, or how the question is written.

For each question, first write in **needs** what the text requires (limits, capacities, targets, who must approve what) and what the intended answer would do to each of them. Then answer:

1. **simpler_fix** — Is there a simpler design that meets every stated requirement at least as well as the intended answer, is not among the options, and is not ruled out by a stated fact? Consider plain code, a fixed rule, a required form field, a lookup, or changing only the one part that fails. Name it.
2. **numbers** — Do the numbers hold when you add them up? Compute the total load, cost, time, or number of reviews that the intended answer creates, counting every step and every row together, and compare it with each stated limit. Show the arithmetic. Also check that each wrong option really breaks the limit it is meant to break. Report only a total that changes which option is right; if the text gives no numbers, say so and keep "ok": true.
3. **follows** — Does the intended answer follow from the stated facts? Flag it if the facts call only for a smaller change (for example, a rule that changes need approval does not by itself mean that ownership should move), or if another option meets the stated requirements equally well.

Set "ok": false only when a reviewer could defend the objection using the text. Otherwise keep "ok": true and leave the note empty or short.

Work only from the text below. Do not read files, run commands, or search for anything.

Reply with a single JSON object, with no other text, covering every question:

{"Q1": {"needs": "...", "simpler_fix": {"ok": true, "note": ""}, "numbers": {"ok": false, "note": "..."}, "follows": {"ok": true, "note": ""}, "most_serious": "one sentence, or empty if all ok"}}

### Q1

<question>

A. <text> (intended answer)
B. <text>
C. <text>
D. <text>
---8<---
