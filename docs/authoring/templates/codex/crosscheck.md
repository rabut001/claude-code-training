# 依頼のひな形：計画や資料との突き合わせ（Codex。読むだけ）

`<…>` を埋めて、`---` の下だけを `.cache/<試験ID>/review/<バッチ>/r<回>/crosscheck-<試験ID>-<バッチ>.md` に書く。コミットしない。手順は `docs/authoring/review.md` の「9」にあるので、書き足さない。

---

# 突き合わせ：<試験ID> <バッチ>

スキル `author-crosscheck` に従って、次の問題を計画と資料に突き合わせてください。ファイルは書かず、git の操作もしないでください。

- 試験ID：`<試験ID>`
- 対象：
  - `<問題ID>`

最後の返事は、次の形の JSON だけにしてください。指摘のない欄は空の配列にし、`sources` には、確かめた主張を全部書きます。`detail` は日本語、`quote` は資料の言葉のまま1文まで。

{"<問題ID>": {"plan": [{"where": "question", "issue": "missing", "detail": "…"}], "sources": [{"claim": "…", "why_checked": "correct", "source": "S12", "chunk": "…", "quote": "…", "result": "supported"}], "gaps": [{"id": "G-2.1-a", "detail": "…"}]}}

- `where`：`question`、`a`（選択肢の id）、`a.note`、`explanation`、`doc_gap`
- `issue`：`missing`、`leak`、`contradicts`、`new_fact`
- `why_checked`：`correct`、`knowledge`、`new_fact`、`doc_gap`
- `result`：`supported`、`contradicted`、`not_found`
