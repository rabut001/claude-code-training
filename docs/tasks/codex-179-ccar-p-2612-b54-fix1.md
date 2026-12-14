# codex-179：CCAR-P 2612 の問題を直す（b54 の直し：1回目）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d4`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d4` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 直す問題

| 順 | 問題ID | レビューの記録 | 回 |
|---|---|---|---|
| 1 | `ccarp2612-og-4.5-005` | `docs/ccar-p-2612/review/b54.md` の「ccarp2612-og-4.5-005」 | 1回目 |

- レビューの記録の「直すこと」だけを直します。ほかの部分（打つ手の部分、ほかの選択肢、`note`、`explanation`、正解）は変えません。
- 直したら、次を1行ずつ実行してから、その1問だけをコミットします（例：「CCAR-P 2612 b54：ccarp2612-og-4.5-005 を直す（1回目）」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-4.5-005` | | |
