# codex-132：CCAR-P 2612 の問題を作る（b32：スキル 2.3）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-2.3-001` | `plan/d2/ccarp2612-og-2.3-001.json` | single | `logistics` | `adr` | `tradeoff` | 2 | `evaluate-proposal` |
| 2 | `ccarp2612-og-2.3-002` | `plan/d2/ccarp2612-og-2.3-002.json` | single | `education` | `eval-results` | `symptom` | 2 | `most-effective` |
| 3 | `ccarp2612-og-2.3-003` | `plan/d2/ccarp2612-og-2.3-003.json` | single | `public-sector` | `incident` | `symptom` | 2 | `best-approach` |
| 4 | `ccarp2612-og-2.3-004` | `plan/d2/ccarp2612-og-2.3-004.json` | single | `insurance` | `cost-telemetry` | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-p-2612/d2/`
- `subdomain` は、すべて `2.3 Prompting Technique Selection` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/2.3.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です。** 計画の `situation` の数字（トークン数、正答率、チームの上限、割合）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。上限はチームが決めた値として書きます。
  - 思考（native thinking）を使う問題では、モデルの名前を書かず、「このモデルは思考の機能を持ち、チームはそれを切っている」ことを1文で書きます。思考の予算・effort・表示の設定・"adaptive" という言葉、どのモデルで切れるかは書きません（G-2.3-a・e）。
  - 構造化出力は「応答をスキーマに沿わせる」と効果で書き、「保証する」とは書きません。プレフィル、JSON 出力と strict なツール使用の選び分けは書きません（G-2.3-c）。
  - 例を使う選択肢は、例の数やタグで正誤が決まらないようにします（G-2.3-b）。
  - 2・3・4 は `symptom` です。原因（どの技法が足りない・余計か）を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです。数字が多い 1 と 4 は、退けるのに使わない背景を削ります。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

- 前提確認：指定の worktree・ブランチで、未コミットの変更なし。`app/ccar-p-2612-batches` を取り込み済み。
- 再開位置：1問目から作成。コミット済みの問題は飛ばし、未コミットの新規問題ファイルがあれば書きかけとして削除して作り直す。

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-2.3-001` | 完了 | 計画どおり。全数値を保持し、3確認を通過。本問の警告なし。 |
| 2 | `ccarp2612-og-2.3-002` | 完了 | 計画どおり。評価数値・定義改訂の結果・思考の観察を保持。3確認を通過し、本問の警告なし。 |
| 3 | `ccarp2612-og-2.3-003` | 完了 | 計画どおり。全数値・フィールド・対応モデルの前提を保持。3確認を通過し、本問の警告なし。 |
| 4 | `ccarp2612-og-2.3-004` | 完了 | 計画の計算（8,000÷40＝200トークン/例）を一意に使えるよう、例が同じ長さであると明記。数値・正誤は計画どおり。3確認を通過し、本問の警告なし。 |
