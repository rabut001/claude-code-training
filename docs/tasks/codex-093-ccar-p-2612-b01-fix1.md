# codex-093：CCAR-P 2612 の問題を直す（b01 の1回目の直し：スキル 3.1）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 直すこと | 回 |
|---|---|---|---|
| 1 | `ccarp2612-og-3.1-003` | `docs/ccar-p-2612/review/b01.md` の「ccarp2612-og-3.1-003」の「直すこと」 | 1回目 |

- 最初に `git merge --no-edit app/ccar-p-2612-batches` で、直した計画（`plan/d3/ccarp2612-og-3.1-003.json`）とレビューの記録を取り込みます。
- 計画の `situation` が変わっています（起草のエージェントは12のツールをすべて使う。ツールの説明を書き直しても 14% は下がらなかった）。問題文をそれに合わせます。レビューの記録にない部分は変えません。
- 直したら、次を1行ずつ実行してから、その1問だけをコミットします（例：「CCAR-P 2612 b01：ccarp2612-og-3.1-003 を直す（1回目）」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-3.1-003` | | |
