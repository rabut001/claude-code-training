# codex-136：CCAR-P 2612 の問題を作る（b35：スキル 2.6）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-2.6-001` | `plan/d2/ccarp2612-og-2.6-001.json` | single | `fin-services` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccarp2612-og-2.6-002` | `plan/d2/ccarp2612-og-2.6-002.json` | single | `public-sector` | `cost-telemetry` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-2.6-003` | `plan/d2/ccarp2612-og-2.6-003.json` | single | `education` | `incident` | `symptom` | 2 | `most-effective` |
| 4 | `ccarp2612-og-2.6-004` | `plan/d2/ccarp2612-og-2.6-004.json` | single | `logistics` | `adr` | `tradeoff` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d2/`
- `subdomain` は、すべて `2.6 Reasoning Effort and Context Lifecycle` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/2.6.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です。** 計画の `situation` の数字（手順ごとの正答率と遅延、トークンの内訳、会話の長さ、チームの上限）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - 3つの方法は効果で書きます：処理済みのツールの結果を消す（context editing）、会話の外の置き場所にエージェントが書き、各セッションの最初に読む（memory tool）、古いやり取りを要約する（compaction）。effort は「推論の effort を上げる・下げる設定」と効果で書きます。beta のヘッダー、パラメーターの名前、しきい値、既定値、effort の段階の名前、どのモデルで使えるかは書きません（G-2.6-a〜d）。
  - 1つの選択肢に複数の方法を組み合わせません。サブエージェント、より大きな文脈、モデルの段階は選択肢にしません（G-2.6-e）。
  - 3 は `symptom` です。原因（覚えておくべき事実が会話の中にしかない）を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-2.6-001` | | |
| 2 | `ccarp2612-og-2.6-002` | | |
| 3 | `ccarp2612-og-2.6-003` | | |
| 4 | `ccarp2612-og-2.6-004` | | |
