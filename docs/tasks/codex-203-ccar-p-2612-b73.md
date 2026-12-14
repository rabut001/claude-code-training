# codex-203：CCAR-P 2612 の問題を作る（b73：スキル 5.4）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d5`
- 作業フォルダ：`~/repos/claude-code-training.codex-d5`
- 取り込むブランチ：`app/ccar-p-2612-d5`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d5` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d5` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-5.4-001` | `plan/d5/ccarp2612-og-5.4-001.json` | dropdown（5行） | `retail` | `process` | `direct` | 2 | `actor` |
| 2 | `ccarp2612-og-5.4-002` | `plan/d5/ccarp2612-og-5.4-002.json` | single | `logistics` | `discovery-notes` | `tradeoff` | 3 | `evaluate-proposal` |
| 3 | `ccarp2612-og-5.4-003` | `plan/d5/ccarp2612-og-5.4-003.json` | single | `public-sector` | `throughput` | `symptom` | 2 | `most-effective` |
| 4 | `ccarp2612-og-5.4-004` | `plan/d5/ccarp2612-og-5.4-004.json` | single | `fin-services` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 5 | `ccarp2612-og-5.4-005` | `plan/d5/ccarp2612-og-5.4-005.json` | single | `education` | `incident` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d5/`
- `subdomain` は、すべて `5.4 Human-in-the-Loop Checkpoints` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/5.4.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **どの問題も「受け入れてよいリスクの流れを止めずに」が条件です。** 計画の `situation` の数字（量、審査できる件数、待ち時間、取り消せる期限、承認率）は、すべて問題文に入れます。計画の `avoid` に、どの事実がどの選択肢を退けるかがあります。
  - **公式のサンプル問題（6つの手順の口座変更エージェントで、すべてのツールの呼び出しの前に承認を置いた問題）と同じ形にしない**でください。
  - 1 はドロップダウン（主体）です。4つの主体が何をするか・何を知っているかは問題文に書き、どの行がどの主体かは書きません。行は、受け持つ側の動詞で1つの動作を書きます。最後の指示は作問ガイドの「4-2」の決まった文にします。
  - 3 のトレースは、計画にある Managed Agents のイベントの実際の形式（`session.status_idle` と `stop_reason` の `requires_action`）で見せます。計画のとおり、セッションが承認を待って先に進まないことと、12 × 20 の計算は問題文に書きません（`symptom`）。
  - **計画では、正解の選択肢がどの問題でもいちばん長くなっています。** 作るときに、正解の選択肢がいちばん長くならないように、ほかの選択肢と長さをそろえてください。
  - 前のバッチでは、選択肢だけの解答役がほとんどの問題を当てました。正解の選択肢を原則の言葉で書かず、誤りの選択肢の「受け入れること」に欠点をにおわせる言葉を入れないでください。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（事実が多いときは、退けるのに使わない背景を削る）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-5.4-001` | 完了 | 5行の主体選択を作成。全担当の説明・全数値・独立した2つの必須ルールを残すため108語（dropdownの90語目安の警告）。指示書の110語以内。3種の確認は成功。 |
| 2 | `ccarp2612-og-5.4-002` | 完了 | 計画どおり作成。夜間の全件確認・却下分の取消を選択肢に明記。3種の確認は成功、新規警告なし。 |
| 3 | `ccarp2612-og-5.4-003` | 完了 | 公式形式のidleイベントを掲載。停止原因・12×20の計算結果は問題文に書かず症状から判断させる。3種の確認は成功、新規警告なし。 |
| 4 | `ccarp2612-og-5.4-004` | 完了 | codex-206 で書きかけを削除し、計画から再作成。全数値を残し、審査容量・損失の発生先・取消不可で選別。3種の確認は成功、新規警告なし。 |
| 5 | `ccarp2612-og-5.4-005` | | |
