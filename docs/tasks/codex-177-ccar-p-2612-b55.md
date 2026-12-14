# codex-177：CCAR-P 2612 の問題を作る（b55：スキル 4.6）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d4`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d4` で取り込む。`docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-4.6-001` | `plan/d4/ccarp2612-og-4.6-001.json` | single | `saas-tenant` | `cost-telemetry` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-4.6-002` | `plan/d4/ccarp2612-og-4.6-002.json` | single | `retail` | `trace` | `symptom` | 2 | `most-effective` |
| 3 | `ccarp2612-og-4.6-003` | `plan/d4/ccarp2612-og-4.6-003.json` | single | `eng-platform` | `cost-telemetry` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccarp2612-og-4.6-004` | `plan/d4/ccarp2612-og-4.6-004.json` | single | `insurance` | `trace` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.6 Cost and Latency Optimization` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.6.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **計算で決まる問題です。** 計画の `situation` の内訳（部品ごとのトークン、キャッシュの読み書き、呼び出しの数、秒、費用の割合）と、品質の下限・試した結果の数字は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - **Claude の出力は、公式ドキュメントにある実際の形式で見せます**（作問ガイドの「4-1」）。1 の `usage`（`cache_read_input_tokens`、`cache_creation_input_tokens`、`input_tokens`）と 2 の `stop_reason`（`max_tokens`）は、計画のとおりにバッククォートで引用します。独自のログ行を作りません。
  - キャッシュの有効期間、料金の倍率、最小の長さ、価格表の値、モデル名、機能の名前（tool search など）は出しません。モデルの段階は相対的な言い方で書きます。effort と fast mode は選択肢にしません（G-4.6-b・d）。
  - 1・2 は `symptom` です。原因（ツールの並び順が変わってキャッシュが効かない、出力の上限で切れて送り直している）を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.6-001` | | |
| 2 | `ccarp2612-og-4.6-002` | | |
| 3 | `ccarp2612-og-4.6-003` | | |
| 4 | `ccarp2612-og-4.6-004` | | |
