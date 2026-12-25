# 依頼のひな形：realism-checker（英文の段階）

`<…>` を埋めて、`---` の下だけを渡す。聞くことは用紙（`docs/authoring/templates/review/realism.md`）にある。

---

Review the questions in this sheet: <用紙のフォルダのフルパス>/realism.md

Reply with a single JSON object covering all <問題数> questions, in this form:

{"Q1": {"walkthrough": "...", "simplest": "...", "cause": {"ok": true, "note": ""}, "obvious_check": {"ok": true, "note": ""}, "better_fix": {"ok": false, "note": "..."}, "wording": {"ok": true, "note": ""}, "most_serious": "one sentence, or empty if all ok"}}
