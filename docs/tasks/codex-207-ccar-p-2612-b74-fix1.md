# codex-207：CCAR-P 2612 の問題を直す（b74 の1回目の直し：スキル 5.5）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d5`
- 作業フォルダ：`~/repos/claude-code-training.codex-d5`
- 取り込むブランチ：`app/ccar-p-2612-d5`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d5` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d5` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く
- 回：1回目

## やること

| 順 | 直す問題 | 計画 | レビューの記録 |
|---|---|---|---|
| 1 | `ccarp2612-og-5.5-002` | `plan/d5/ccarp2612-og-5.5-002.json`（`situation` と `avoid` の最後を更新済み） | `docs/ccar-p-2612/review/b74.md` の「ccarp2612-og-5.5-002」の「直すこと」 |

- 直すのは `en` の問題文に1文を足すこと（ゲートウェイの保管庫には、エージェントを含む社内のサービスも書き込める）と、行5（option `e`）の `note` だけです。答え、ほかの行、選択肢は変えません。問題文は 110語までです。
- 1問直したら、次を1行ずつ実行してから、その1問だけをコミットします（「CCAR-P 2612 b74-fix1：ccarp2612-og-5.5-002 を直す」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-5.5-002` | | |
