# codex-163：CCAR-P 2612 を直す（codex-162 の再レビューで残った3問の言葉）

- 状態：未着手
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
| 1 | `ccarp2612-og-1.6-002` | | |
| 2 | `ccarp2612-og-4.3-004` | | |
| 3 | `ccarp2612-og-5.3-002` | | |
