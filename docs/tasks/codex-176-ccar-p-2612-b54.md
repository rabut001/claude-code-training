# codex-176：CCAR-P 2612 の問題を作る（b54：スキル 4.5）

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
| 1 | `ccarp2612-og-4.5-001` | `plan/d4/ccarp2612-og-4.5-001.json` | single | `legal-compliance` | `eval-results` | `symptom` | 2 | `most-effective` |
| 2 | `ccarp2612-og-4.5-002` | `plan/d4/ccarp2612-og-4.5-002.json` | single | `fin-services` | `trace` | `symptom` | 3 | `most-effective` |
| 3 | `ccarp2612-og-4.5-003` | `plan/d4/ccarp2612-og-4.5-003.json` | single | `it-ops` | `trace` | `symptom` | 2 | `most-effective` |
| 4 | `ccarp2612-og-4.5-004` | `plan/d4/ccarp2612-og-4.5-004.json` | single | `education` | `incident` | `symptom` | 3 | `most-effective` |
| 5 | `ccarp2612-og-4.5-005` | `plan/d4/ccarp2612-og-4.5-005.json` | single | `knowledge-base` | `cost-telemetry` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.5 Root-Cause Isolation from Logs and Traces` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.5.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **Claude の出力は、公式ドキュメントにある実際の形式で見せます**（作問ガイドの「4-1」）。`stop_reason`（`end_turn`、`max_tokens`）、`stop_details`、`usage` の `output_tokens`、`tool_result` の `is_error` などは、計画の `situation` と `basis` のとおりにバッククォートで引用します。独自のログ行（`run=… status=…` のような形）を作りません。Claude の外のシステムの記録や、トレースの集計（14件のうち…など）は文章で書きます。
  - **原因の種類の名前を問題文に出しません**（検索の失敗、作り話、ツールやサブエージェントの誤り、プロンプトの失敗、モデルの不一致）。原因は、問題文のトレースの事実（各手順が受け取ったものと返したもの、応答の止まり方、失敗した実行と成功した実行の違い、別の条件での再実行）だけで決まるようにします（G-4.5-a）。
  - **数字で決まる問題です。** 計画の `situation` の数字は、すべて問題文に入れます。計画の `avoid` に、どの事実がどの選択肢を退けるかが書いてあります。
  - 2・3・4 は事実が多く、110語を超えるおそれがあります。選択肢を退けるのに使わない背景だけを削り、`avoid` に挙げた事実は残します。超えたときは、作業メモに語数と理由を書きます。
  - 5 では、モデルの段階は相対的な言い方（より大きい段階、など）で書き、モデル名・価格表の値は出しません。費用は問題文にあるチームの数字だけを使います（G-4.5-d）。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.5-001` | | |
| 2 | `ccarp2612-og-4.5-002` | | |
| 3 | `ccarp2612-og-4.5-003` | | |
| 4 | `ccarp2612-og-4.5-004` | | |
| 5 | `ccarp2612-og-4.5-005` | | |
