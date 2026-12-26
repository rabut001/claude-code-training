# 依頼のひな形：realism-checker（計画の段階）

`<…>` を埋めて、`---` の下だけを渡す。返事の形は `docs/authoring/templates/review/plan-check.md` の最後と同じ。

---

Review the questions in these three sheets. Open them in this order:

1. <用紙のフォルダのフルパス>/1-options.md — then write your picks as text before you go on.
2. <用紙のフォルダのフルパス>/2-story.md
3. <用紙のフォルダのフルパス>/3-avoid.md

Each file says what to look for. Your last message must be a single JSON object covering all <問題数> questions, in this form (keep the picks you made after file 1 unchanged):

{"Q1": {"pick": "<letter>", "sure": 4, "why": "principle", "walkthrough": "...", "simplest": "...", "cause": {"ok": true, "note": ""}, "obvious_check": {"ok": true, "note": ""}, "better_fix": {"ok": false, "note": "..."}, "wording": {"ok": true, "note": ""}, "loophole": {"ok": true, "note": ""}, "most_serious": "one sentence, or empty if all ok"}}

"pick" is one letter; for a question that says to choose more than one option, a list: ["<letter>", "<letter>"]; for numbered rows, one answer per row: {"1": "<answer>", "2": "<answer>"}.
