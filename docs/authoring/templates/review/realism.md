# 現場の確認の用紙（英文の段階）

`realism-checker` に見せる1枚。使い方は `docs/authoring/review.md` の「2」「3」。`---8<---` の間に問題を並べる。

- 問題の順番は混ぜ、番号は `Q1`、`Q2` … にする。問題ID は出さない（番号と、問題ID・sha256 の対応は、用紙の外の `key.json` に置く）。
- 正解に ` (intended answer)` を付ける。ドロップダウンは、`Answers:` の行と、行ごとの ` — intended: <答え>` にする。
- シナリオのある試験は、問題文の前に `Scenario: <説明>` を付ける。
- 4つの確認の名前（`cause`・`obvious_check`・`better_fix`・`wording`）は、`review/realism.json` に記録する名前と同じ。変えない。

---8<---
# Realism review

These are draft questions for a professional certification exam about building with Claude, Anthropic's AI model. Each shows the question, the options, and the intended answer. Do not re-solve them. Read each as an experienced practitioner in that industry who also runs AI agents in production.

For each question, work in this order.

First write a short **walkthrough**: the key event, who or what produces it and from what information they are said to have, and how it would normally be noticed.

Then name the **simplest thing that team would really do** about it. Write this before you compare it with the options.

Then answer:

1. **cause** — Does each event have a plausible cause, given what each person, system, and agent is said to know?
2. **obvious_check** — Does the story rely on people skipping a check they would obviously make, or on nobody noticing something the next routine run or report would show?
3. **better_fix** — Is the simplest thing you named missing from the options and not ruled out by the text? Plain code, a required form field, or an ordinary procedure all count. Also flag facts that play no part in choosing the answer but steer the reader toward a design decision.
4. **wording** — Can every part, person, and term be read only one way without outside explanation? Is each one introduced? If one example is given (one session, one case), does the text say which group it belongs to? Many test takers are not native English speakers and live outside the United States, so flag terms that only one country's industry would know.

Flag only what a practitioner would raise, not style or the simplification normal in exam questions. Missing detail is fine unless it makes the story implausible or ambiguous. Put minor remarks in the note and keep "ok": true. Leave the note empty when you have no remark; do not explain why something is fine.

### Q1

<question>

A. <text> (intended answer)
B. <text>
C. <text>
D. <text>
---8<---
