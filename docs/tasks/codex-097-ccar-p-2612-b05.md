# codex-097：CCAR-P 2612 の問題を作る（b05：スキル 3.6）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.6-001` | `plan/d3/ccarp2612-og-3.6-001.json` | single | `logistics` | `throughput` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccarp2612-og-3.6-002` | `plan/d3/ccarp2612-og-3.6-002.json` | single | `public-sector` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarp2612-og-3.6-003` | `plan/d3/ccarp2612-og-3.6-003.json` | single | `knowledge-base` | `proposal` | `tradeoff` | 3 | `evaluate-proposal` |
| 4 | `ccarp2612-og-3.6-004` | `plan/d3/ccarp2612-og-3.6-004.json` | single | `saas-tenant` | `config` | `knowledge` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、すべて `3.6 Connection Mechanism Selection` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.6.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **問題文の事実で正誤が決まる問題です**（1〜3）。計画の `situation` の数字と事実（呼び出しの回数と時間、遅延の上限、だれが認証情報を持ち、どこで確かめるか、呼び出しの間に何を持ち越すか）は、すべて問題文に入れます。計画の `avoid` に、どの事実がどの選択肢を退けるかと、その計算があります。
  - 1〜3 は、問題文がなければいちばんよく見える選択肢（MCP サーバーを使い続ける、など）が、問題文の事実で誤りになる問題です。その事実を必ず書きます。
  - 仕組みは効果で書きます（「アプリケーションが自分のコードで呼ぶ」「エージェントがサンドボックスで動かすスクリプト」など）。トランスポートの名前、仕様の版、SDK のクラス、ヘッダーの名前は書きません（`notes/ts/3.6.md` の G-3.6 の方針）。
  - 4 は `knowledge` です。誤りの選択肢は計画のとおり「〜だから」の理由を持ちますが、正解の選択肢も同じ重さの理由を持つようにし、長さをそろえます。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部を書きません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.6-001` | | |
| 2 | `ccarp2612-og-3.6-002` | | |
| 3 | `ccarp2612-og-3.6-003` | | |
| 4 | `ccarp2612-og-3.6-004` | | |
