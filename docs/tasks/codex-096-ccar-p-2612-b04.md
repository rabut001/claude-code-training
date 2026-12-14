# codex-096：CCAR-P 2612 の問題を作る（b04：スキル 3.5）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.5-001` | `plan/d3/ccarp2612-og-3.5-001.json` | single | `education` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccarp2612-og-3.5-002` | `plan/d3/ccarp2612-og-3.5-002.json` | single | `healthcare` | `throughput` | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarp2612-og-3.5-003` | `plan/d3/ccarp2612-og-3.5-003.json` | single | `it-ops` | `discovery-notes` | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarp2612-og-3.5-004` | `plan/d3/ccarp2612-og-3.5-004.json` | single | `insurance` | `eval-results` | `knowledge` | 2 | `most-effective` |
| 5 | `ccarp2612-og-3.5-005` | `plan/d3/ccarp2612-og-3.5-005.json` | **dropdown**（段階） | `retail` | `architecture` | `direct` | 2 | `phase` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、すべて `3.5 Retrieval Architecture Selection` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.5.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です**（1〜4）。計画の `situation` の数字（資料の大きさ、1回に送れる上限、手順の時間と回数、遅延の上限、費用の上限、更新の頻度、評価の内訳）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - 1 と 3 は、問題文がなければいちばんよく見える選択肢（保存のたびに更新する索引）が、問題文の事実（多くの文書にまたがる質問、前の結果に応じた次の検索）で誤りになる問題です。その事実を必ず書きます。
  - 手法は効果で書き、手法の名前だけ、記事の数字、チャンクの大きさ、ベンダーの名前は書きません（`notes/ts/3.5.md` の G-3.5 の方針）。
  - 5 は**段階を選ぶドロップダウンの最初の問題**です（作問ガイドの「4-6」、データの形は `docs/data-format.md` の「2-5」）。
    - 問題文は「状況 → 要件 → 指示」の順で 50〜90語。3つの段階がそれぞれ何をするかを問題文で説明し、どの行がどの段階かは書きません（計画の `situation`）。
    - 指示の文は "For each step, select the stage where it is performed." です。指示の文に条件を入れません。
    - 計画の `choices` を `en.choices` にそのまま写し、`rows` を上から順に行 `a`〜`e` にします。行は 8〜20語で長さをそろえます。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部を書きません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.5-001` | | |
| 2 | `ccarp2612-og-3.5-002` | | |
| 3 | `ccarp2612-og-3.5-003` | | |
| 4 | `ccarp2612-og-3.5-004` | | |
| 5 | `ccarp2612-og-3.5-005` | | |
