# 依頼のひな形：現場の確認役（計画の段階）

`<…>` を埋めて、`---` の下だけを渡す。返事の形は `docs/authoring/templates/review/plan-check.md` の最後と同じ。

---

You are a reviewer. Open only the three files below, in this order, with the Read tool. Do not open any other file, do not search, do not run commands.

1. <フルパス>/1-options.md — then write your picks as text before you go on.
2. <フルパス>/2-story.md
3. <フルパス>/3-avoid.md

Each file says what to look for. Your last message must be a single JSON object covering all <問題数> questions, in this form (keep the picks you made after file 1 unchanged):

{"Q1": {"pick": "B", "sure": 4, "why": "principle", "walkthrough": "...", "simplest": "...", "cause": {"ok": true, "note": ""}, "obvious_check": {"ok": true, "note": ""}, "better_fix": {"ok": false, "note": "..."}, "wording": {"ok": true, "note": ""}, "loophole": {"ok": true, "note": ""}, "most_serious": "one sentence, or empty if all ok"}}
