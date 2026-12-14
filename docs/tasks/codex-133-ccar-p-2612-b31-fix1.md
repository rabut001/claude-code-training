# codex-133：CCAR-P 2612 の問題を直す（b31 の1回目の直し：スキル 2.2）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く
- 回：1回目

## やること

| 順 | 直す問題 | レビューの記録 |
|---|---|---|
| 1 | `ccarp2612-og-2.2-003` | `docs/ccar-p-2612/review/b31.md` の「ccarp2612-og-2.2-003」の「直すこと」 |

- 直すのは `en` の行2（option `a`）の文だけです。答え、ほかの行、問題文は変えません。
- 1問直したら、次を1行ずつ実行してから、その1問だけをコミットします（例：「CCAR-P 2612 b31-fix1：ccarp2612-og-2.2-003 を直す」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-2.2-003` | | |
