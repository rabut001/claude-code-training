# codex-089：CCAR-P 2612 の試作を直す（1回目：ccarp2612-og-3.8-004）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

試作8問（`codex-088`）のレビュー（`docs/ccar-p-2612/review/pilot.md`）で、7問が合格、1問が「直す」になりました。原因は計画の誤りで、計画はすでに直してあります。

## 始めかた

```bash
cd ~/repos/claude-code-training.codex
git status --short
git branch --show-current                        # content/ccar-p-2612-author であること
git merge --no-edit app/ccar-p-2612-batches      # レビューの記録・直した計画・この指示書を取り込む
```

## 直す問題（1回目）

| 順 | 問題ID | レビューの記録 | 計画 |
|---|---|---|---|
| 1 | `ccarp2612-og-3.8-004` | `review/pilot.md` の「ccarp2612-og-3.8-004（ドロップダウン・YES/NO）」 | `plan/d3/ccarp2612-og-3.8-004.json`（`situation` と `avoid` を直した） |

- レビューの記録の「直すこと」だけを直します。合格した7問は変えません。
- 直したら、次を1行ずつ実行してからコミットします（例：「CCAR-P 2612 試作の直し：ccarp2612-og-3.8-004 の指示の長さを直す」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-3.8-004` | 完了 | レビュー指示どおり、問題文の `a 3,000-token tagging guide` を `a 6,000-token tagging guide` に変更。問題文は78語で、モデル名は追加していない。数値1か所以外（行 b の `note`、ほかの行、`explanation` を含む）は変更なし。問題の修正コミット：`04f9c6f`。 |

- 2026-12-14：前提（`content/ccar-p-2612-author`、未コミットの変更なし）を確認し、`app/ccar-p-2612-batches` を取り込んだ。
- 修正は1問。合格済みの7問は変更していない。計画からの変更・判断に迷う点・計画への追加の申し送りはなし。
- `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` がすべて成功（159テスト、検証、ビルド）。作問チェックはエラー0件・警告0件。最終の `./dev check` も成功。
- 残る警告：`ccar-p-2612` の問題数が8問（予定180問）。試作段階のため、今回の修正では増やさない。
- 補助の差分確認は、コンテナに `git` がないため初回は失敗。Linux側の `git show` で比較用JSONを `.cache/ccar-p-2612/` に置き、コンテナ内で再実行し、指定の数値1か所以外が一致することと78語であることを確認した。
- 再レビューを依頼する。push はしていない。
