# codex-206：CCAR-P 2612 の問題を作る（b73 の続き：スキル 5.4 の 4・5）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d5`
- 作業フォルダ：`~/repos/claude-code-training.codex-d5`
- 取り込むブランチ：`app/ccar-p-2612-d5`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d5` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d5` であること。未コミットの変更は、次の2つだけなら前提を満たします（codex-203 が利用枠の上限で止まったときに残したもの）。ほかの変更があれば、何も変えずに止めて、作業メモにそう書く
  - `docs/tasks/codex-203-ccar-p-2612-b73.md` の変更（状態と、1〜3 の作業メモ）
  - 追跡されていない `data/questions/ccar-p-2612/d5/ccarp2612-og-5.4-004.json`（書きかけ。**削除して、計画から作り直す**）

## やること

codex-203（b73）の 4 と 5 を作ります。1〜3 はコミット済みなので触りません。
問題の作り方・材料・確認・「このバッチで特に気をつけること」は、`docs/tasks/codex-203-ccar-p-2612-b73.md` のとおりです。

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 4 | `ccarp2612-og-5.4-004` | `plan/d5/ccarp2612-og-5.4-004.json` | single | `fin-services` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 5 | `ccarp2612-og-5.4-005` | `plan/d5/ccarp2612-og-5.4-005.json` | single | `education` | `incident` | `tradeoff` | 3 | `best-approach` |

- 最初のコミットで、codex-203 の作業メモ（1〜3）の変更もいっしょにコミットしてかまいません。
- 4 と 5 の作業メモは、codex-203 の作業メモの 4・5 の行に書き、codex-203 の状態も 5 がコミットできたら `完了` にします。この指示書の状態と作業メモも更新します。
- コミットのメッセージは `CCAR-P 2612 b73：<問題ID> を作る` です。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 4 | `ccarp2612-og-5.4-004` | 完了 | 前提を確認し指定ブランチを取り込み。未追跡の書きかけは削除して計画から再作成。全数値を掲載し、選択肢は長さと中立な受容条件をそろえた。validate・計画チェック・check 成功、新規警告なし。 |
| 5 | `ccarp2612-og-5.4-005` | | |
