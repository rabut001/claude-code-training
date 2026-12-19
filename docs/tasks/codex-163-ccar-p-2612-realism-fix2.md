# codex-163：CCAR-P 2612 を直す（codex-162 の再レビューで残った3問の言葉）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」（最初に `app/ccar-p-2612-batches` を取り込む）
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

Claude Code が、`codex-162` で直した27問を再レビューしました（2026-12-19）。24問は合格し、3問で現場の確認役が2回続けて言葉の指摘を出しました。ユーザーが、次の置き換えで直すと決めました。

3問とも、直すのはこれが2回目で最後です（次のレビューで合格しなければ捨てる）。決めた箇所のほかは変えないでください。

## 直すこと

| 順 | 問題ID | 前 | 後 | 何を見るか |
|---|---|---|---|---|
| 1 | `ccarp2612-og-1.6-002` | `Requirements notes place all workloads with one cloud provider;` | `Requirements notes prefer keeping all workloads with one cloud provider;` | `review/b13.md` の「ccarp2612-og-1.6-002：直しのレビュー（2回目。2026-12-19）」 |
| 2 | `ccarp2612-og-4.3-004` | `on 93% of 500 fixed replies they had labelled` | `on 93% of a fixed set of 500 replies they had labelled` | `review/b52.md` の「ccarp2612-og-4.3-004：直しのレビュー（2回目。2026-12-19）」 |
| 3 | `ccarp2612-og-5.3-002` | `Without prompt caching, weekday chat peaks at 1,200,000 input tokens/minute` | `Weekday chat peaks at 1,200,000 input tokens/minute` | `review/b72.md` の「ccarp2612-og-5.3-002：直しのレビュー（2回目。2026-12-19）」 |

- 置き換えるのは `en.question` の中だけです。「前」の文が、今のファイルの `en.question` にちょうど1回あることを確かめてから置き換えます。見つからないときは、その問題を変えずに作業メモに書き、次へ進みます。
- ほかの英文、`answer`、`note`、`explanation`、`references` は変えません。
- `ja` の問題文を、置き換えた英文に合わせて直します（`docs/translation-guide.md`、`docs/glossary.md`）。3では、和訳からもキャッシュに触れた部分を除きます。`ja.status` は `draft` のままにします。

## 材料

- 表のレビューの記録と、計画（`plan/<分野>/<問題ID>.json`。`situation` と `avoid` の最後の行を合わせてある）
- `docs/translation-guide.md`、`docs/glossary.md`

## コミット

1問直すたびに、次を1行ずつ実行してから、その1問だけをコミットします。コミットの題は「CCAR-P 2612 現場の確認役の直し（2回目）：ccarp2612-og-1.6-002 の言葉を直す」のようにします。

```bash
./dev validate
./dev py tools/check_ccar_f.py --exam ccar-p-2612
./dev check
```

利用枠の上限で止まったときは、作業メモの表に、どこまで終わったかを書きます（`docs/ccar-p-2612/batches.md` の「5」）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.6-002` | 完了 | `82694ee`。指定の英文が1回だけあることを確認して置換。和訳を「まとめることを希望しています」に変更。対象の警告なし。 |
| 2 | `ccarp2612-og-4.3-004` | 完了 | `bef2641`。指定の英文が1回だけあることを確認して置換。和訳を「500件の返信からなる固定のセット」に変更。問題文116語（修正前113語）の警告が残るが、指定箇所以外は変えない指示に従い短縮しない。 |
| 3 | `ccarp2612-og-5.3-002` | 完了 | `af3e8be`。指定の英文が1回だけあることを確認して置換。和訳の「プロンプトキャッシュは使わず、」も削除。問題文が107語となり、従来の111語の警告は解消。 |

### 完了記録（2026-12-19）

- 開始時は指定の worktree・ブランチで未コミット変更なし。`git merge --no-edit main` は取り込み済みで、続いて `app/ccar-p-2612-batches` を取り込んだ。
- 3問を表の順に修正し、1問ずつコミットした。各問のコミット前に `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` が成功。全問のコミット後の `./dev check` も成功（161テスト、検証、ビルド）。
- 修正前の JSON と照合し、3問とも変更は指定の `en.question` と対応する `ja.question` だけで、`ja.status` は `draft`、その他の全項目は一致することを確認した。
- 最終の計画・問題チェックはエラー0件、警告30件。今回の対象では `4.3-004` の語数警告だけが残る。ほかの29件は対象外の既存警告。指定箇所以外は変えないため、そのまま残した。
- 編集用の `./dev py -` は Docker ソケットの権限エラーになったため、文字列置換と JSON の照合には Linux 側の標準ライブラリだけを使用した。指定の検証・テスト・ビルドはすべて `./dev` のコンテナ内で実行できた。
- 計画への変更依頼・追加判断なし。3問とも Claude Code の再レビュー待ち。push・main へのマージは行っていない。
