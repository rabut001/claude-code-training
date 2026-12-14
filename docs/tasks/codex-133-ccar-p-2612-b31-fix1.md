# codex-133：CCAR-P 2612 の問題を直す（b31 の1回目の直し：スキル 2.2）

- 状態：完了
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
| 1 | `ccarp2612-og-2.2-003` | 完了 | option `a` の `text` だけを16語の打つ手に変更し、表示事情を理由にする句を削除。答え・note・ほかの行・問題文は変更なし。修正コミット：`34f9d2a`。 |

- 前提確認：`content/ccar-p-2612-author`、未コミットの変更なし。`git merge --no-edit app/ccar-p-2612-batches` は Already up to date。
- 検証：`./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` がすべて成功。修正コミット後の最終 `./dev check` も成功（159テスト）。対象問題のエラー・警告なし。
- 残った警告：作問途中の問題数 71/180 による警告1件。別問題の語数警告4件（`3.6-001` の問題文119語、`3.8-004` の explanation 48語と理由・解説合計129語、`3.8-005` の問題文135語）は今回の対象外のため変更しない。
- 計画への申し送り：計画 rows[0] と avoid は理由を添える設計だが、今回のレビューと指示書を優先して option `a` の理由を削除した。根拠は既存の note に残っている。再レビューを依頼する。push は行っていない。
