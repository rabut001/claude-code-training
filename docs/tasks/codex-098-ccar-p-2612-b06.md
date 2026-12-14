# codex-098：CCAR-P 2612 の問題を作る（b06：スキル 3.7）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.7-001` | `plan/d3/ccarp2612-og-3.7-001.json` | single | `fin-services` | `cost-telemetry` | `tradeoff` | 3 | `binding-constraint` |
| 2 | `ccarp2612-og-3.7-002` | `plan/d3/ccarp2612-og-3.7-002.json` | single | `legal-compliance` | `proposal` | `tradeoff` | 2 | `evaluate-proposal` |
| 3 | `ccarp2612-og-3.7-003` | `plan/d3/ccarp2612-og-3.7-003.json` | single | `eng-platform` | `trace` | `symptom` | 2 | `most-effective` |
| 4 | `ccarp2612-og-3.7-004` | `plan/d3/ccarp2612-og-3.7-004.json` | single | `education` | `config` | `direct` | 2 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、すべて `3.7 Progressive Discovery vs. Monolithic Context Loading` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.7.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です。** 計画の `situation` の数字（候補の文脈のトークン数、1回の作業で使う割合、チームの上限、1回の発見の時間と回数、遅延の上限）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - 2 は、問題文がなければいちばんよく見える選択肢（必要なときに読み込む提案を採る）が、問題文の事実（9つのうち7〜9つを毎回使う、試行で 11秒 > 8秒）で誤りになる問題です。その事実を必ず書きます。
  - 3 は `symptom` です。原因（毎回同じ3つのツールを探している）を問題文に書きません。
  - 仕組みは効果で書き、機能の名前、しきい値、フィールドの名前、モデルの文脈の大きさは書きません（`notes/ts/3.7.md` の G-3.7 の方針）。上限はチームが決めた値として書きます。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部を書きません。問題文は 110語までです。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.7-001` | 完了 | 計画どおり英語で作問（和訳は todo）。残存定義数の計算を明確にするため、計画の 60,000÷240 から導ける約250トークン/定義も記載。validate・check_ccar_f・check を通過し、本問の警告なし。 |
| 2 | `ccarp2612-og-3.7-002` | 完了 | 計画どおり英語で作問（和訳は todo）。7〜9/9冊、試行11秒と上限8秒、将来の増加上限、原文どおり適用の要件を明記。validate・check_ccar_f・check を通過し、本問の警告なし。 |
| 3 | `ccarp2612-og-3.7-003` | 完了 | 計画どおり英語で作問（和訳は todo）。検索と利用ツールの割合・時間・サービスの対応をトレースとして示し、問題文に原因は書かない。validate・check_ccar_f・check を通過し、本問の警告なし。 |
| 4 | `ccarp2612-og-3.7-004` | 完了 | 計画どおり英語で作問（和訳は todo）。構成のラベルはフィールド名ではなく一般語で表現し、数値は維持。ファイル読み取り・コード実行、科目変更18%、上限の品質上の理由を明記。validate・check_ccar_f・check を通過し、本問の警告なし。 |
