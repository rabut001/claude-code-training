# codex-130：CCAR-P 2612 の問題を作る（b30：スキル 2.1）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-2.1-001` | `plan/d2/ccarp2612-og-2.1-001.json` | single | `retail` | `discovery-notes` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccarp2612-og-2.1-002` | `plan/d2/ccarp2612-og-2.1-002.json` | single | `healthcare` | `cost-telemetry` | `symptom` | 3 | `most-effective` |
| 3 | `ccarp2612-og-2.1-003` | `plan/d2/ccarp2612-og-2.1-003.json` | single | `knowledge-base` | `adr` | `direct` | 2 | `evaluate-proposal` |
| 4 | `ccarp2612-og-2.1-004` | `plan/d2/ccarp2612-og-2.1-004.json` | single | `eng-platform` | `eval-results` | `tradeoff` | 2 | `binding-constraint` |

- 置き場所：`data/questions/ccar-p-2612/d2/`（D2 の最初のバッチです。フォルダがなければ作ります）
- `subdomain` は、すべて `2.1 Model Tier Selection` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/2.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です。** 計画の `situation` の数字（各モデルの段階の正答率・遅延・費用、件数、チームの上限）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - モデルは**相対的な段階**（いちばん小さい段階、中くらいの段階、いちばん能力の高い段階など）で書き、モデルの名前・価格・速さ・文脈の大きさは書きません。数字はすべてチームが測った値として書きます（`notes/ts/2.1.md` の G-2.1 の方針）。effort や fast mode は書きません。
  - 2 は `symptom` です。原因（1回あたりではなく、終わった1件あたりで比べていない）を問題文に書きません。数字が多いので、退けるのに使わない背景を削って、問題文を 110語までに収めます。収まらなければ、作業メモに語数と理由を書きます。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-2.1-001` | | |
| 2 | `ccarp2612-og-2.1-002` | | |
| 3 | `ccarp2612-og-2.1-003` | | |
| 4 | `ccarp2612-og-2.1-004` | | |
