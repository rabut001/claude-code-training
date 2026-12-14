# codex-171：CCAR-P 2612 の問題を直す（b50 の直し：1回目）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d4`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d4` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 直す問題

| 順 | 問題ID | レビューの記録 | 回 |
|---|---|---|---|
| 1 | `ccarp2612-og-4.1-003` | `docs/ccar-p-2612/review/b50.md` の「ccarp2612-og-4.1-003」 | 1回目 |

- レビューの記録の「直すこと」だけを直します。ほかの部分（行、`note`、`explanation`、正解）は変えません。
- 直したら、次を1行ずつ実行してから、その1問だけをコミットします（例：「CCAR-P 2612 b50：ccarp2612-og-4.1-003 を直す（1回目）」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-4.1-003` | 完了 | 問題文末の2文を、指定の定型文 "For each measure, select Yes if it is effective for this problem, or No if it is not." の1文に置換。行・`note`・`explanation`・正解は変更なし。コミット `2319bef`。 |

- 2026-12-14：前提（指定のブランチ、未コミットの変更なし）を確認し、`app/ccar-p-2612-d4` を取り込んだ。
- 修正は1問。`./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` を通過。問題のコミット後の最終 `./dev check` も159テスト・検証・ビルドが成功。
- 残った警告：量産途中の問題数98/180による警告1件、D3の既知・了承済みの長さ警告7件（3.1-001の解説と合計、3.1-002・3.4-002・3.6-001の問題文、3.8-004の解説と合計）。今回の修正対象には警告なし。
- 計画への申し送り：計画の `situation` は名詞を metric にしてよいとしているが、今回のレビューと作問ガイド4-2に従い measure を採用した。計画は変更していない。ほかに判断に迷う点なし。
