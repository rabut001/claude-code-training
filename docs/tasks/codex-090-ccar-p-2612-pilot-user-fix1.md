# codex-090：CCAR-P 2612 の試作を直す（ユーザーの指摘1回目：ccarp2612-og-3.8-004 の解説）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

ユーザーが試作の作風を確認し、3.8-004 の解説に具体的な例を足すことに決めました（`docs/ccar-p-2612/review/pilot.md` の「ユーザーの確認（作風）」）。問題文は変えません。

## 始めかた

```bash
cd ~/repos/claude-code-training.codex
git status --short
git branch --show-current                        # content/ccar-p-2612-author であること
git merge --no-edit app/ccar-p-2612-batches      # レビューの記録・この指示書を取り込む
```

## 直す問題

| 順 | 問題ID | レビューの記録 |
|---|---|---|
| 1 | `ccarp2612-og-3.8-004` | `review/pilot.md` の「ccarp2612-og-3.8-004（直す：解説に例を足す。2026-12-14）」 |

- `en.explanation` を、レビューの記録にある文に**そのまま**置き換えます。ほかのフィールドは変えません。
- `check_ccar_f.py` の警告 `explanation が 48 語です` と `理由と解説の合計が 129 語です` は、ユーザーの決定によるものなので、そのままにします（作業メモにそう書く）。
- 直したら、次を1行ずつ実行してからコミットします（例：「CCAR-P 2612 試作の直し：ccarp2612-og-3.8-004 の解説に例を足す」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-3.8-004` | 完了 | `en.explanation` だけをレビューの指定文にそのまま置換。問題文・行・`note`・`answer`・`references` など、ほかのフィールドは変更なし。修正コミット：`996b297`。 |

- 2026-12-14：指定ブランチと未コミットの変更がないことを確認し、`app/ccar-p-2612-batches` を取り込んだ。1問を修正し、新規作問はなし。
- `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` を順に実行して成功。修正コミット後の最終 `./dev check` も成功（159テスト、データ検証、ビルド）。
- 残る警告：`explanation が 48 語です（30 語まで）` と `理由と解説の合計が 129 語です（105 語まで）` は、ユーザーの決定で具体例を入れたため、そのままにした。検証の問題数警告（8問／予定180問）も、試作段階のためそのまま。
- 計画への追加の申し送り・判断に迷う点はなし。再開が必要な作業はなし。push はしていない。レビュー後の `main` へのマージはユーザーに依頼する。
