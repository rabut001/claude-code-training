# codex-173：CCAR-P 2612 の問題を直す（b51 の直し：1回目）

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
| 1 | `ccarp2612-og-4.2-004` | `docs/ccar-p-2612/review/b51.md` の「ccarp2612-og-4.2-004」 | 1回目 |

- レビューの記録の「直すこと」だけを直します。ほかの部分（打つ手の部分、ほかの選択肢、`note`、`explanation`、正解）は変えません。
- 直したら、次を1行ずつ実行してから、その1問だけをコミットします（例：「CCAR-P 2612 b51：ccarp2612-og-4.2-004 を直す（1回目）」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-4.2-004` | 完了 | 選択肢 a の because 節だけを `because a combined score can hide losses on work already handled.` に変更（選択肢全体は28語）。打つ手の部分・ほかの選択肢・note・explanation・正解は変更なし。`aac74e7` で問題だけをコミット。 |

- 前提確認：指定 worktree・ブランチで、未コミットの変更なし。`app/ccar-p-2612-d4` だけを取り込んだ。
- 修正は1問。`./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` がすべて成功（159テスト成功）。
- 残った警告：検証・ビルドの問題数不足（102/180問）1件は量産途中のため。作問チェックの7件は既存のD3（3.1-001 の解説長・理由と解説の合計、3.1-002・3.4-002・3.6-001 の問題文長、3.8-004 の解説長・理由と解説の合計）。今回の修正問題の警告はなし。
- 計画への申し送り・判断に迷った点：なし。再レビューを依頼する。push はしていない。
