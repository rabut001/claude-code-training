# codex-201：CCAR-P 2612 の問題を作る（b71：スキル 5.2）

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
| 1 | `ccarp2612-og-5.2-001` | `plan/d5/ccarp2612-og-5.2-001.json` | single | `legal-compliance` | `process` | `direct` | 2 | `most-effective` |
| 2 | `ccarp2612-og-5.2-002` | `plan/d5/ccarp2612-og-5.2-002.json` | single | `education` | `trace` | `symptom` | 2 | `most-effective` |
| 3 | `ccarp2612-og-5.2-003` | `plan/d5/ccarp2612-og-5.2-003.json` | single | `knowledge-base` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarp2612-og-5.2-004` | `plan/d5/ccarp2612-og-5.2-004.json` | single | `fin-services` | `incident` | `symptom` | 3 | `root-cause` |
| 5 | `ccarp2612-og-5.2-005` | `plan/d5/ccarp2612-og-5.2-005.json` | single | `public-sector` | `architecture` | `direct` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d5/`
- `subdomain` は、すべて `5.2 Prompt Injection Surface and Controls` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/5.2.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **どの問題も、教科書どおりに見える選択肢（小さく速いモデルでの選別、出どころの印、ポリシーの文など）を、問題文の数字か事実で誤りにしています。** 計画の `situation` の数字と事実（すでに入れてある対策、試した結果、上限、量）は、すべて問題文に入れます。計画の `avoid` に、どの事実がどの選択肢を退けるかがあります。
  - 前のバッチ（b70）では、選択肢だけの解答役が5問とも当てました。正解の選択肢を原則の言葉（「信頼できない内容を指示として扱わない」「決定的に」など）で書かず、誤りの選択肢の「受け入れること」に欠点をにおわせる言葉を入れないでください。
  - 2・4 のトレースや記録は、Claude API の `tool_result` ブロックの実際の形式（`type`、`tool_use_id`、`content` の `text` ブロック）で見せます（作問ガイドの「4-1」）。独自の形式のログ行は作りません。
  - 2・4 は `symptom` です。原因を問題文で言いません。4 は計画のとおり、すでにある対策がなぜ効かなかったかを問う問題です。
  - 製品や機能の名前で正誤が決まらないようにします（G-5.2-d・f）。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（4 は事実が多いので、退けるのに使わない背景を削る）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-5.2-001` | 完了 | 計画どおり作問。独立したレビュー、夜間コピー、評価通過、判定なし、必要な通信先を提示。validate・計画確認・check 成功、新規警告なし。指定ブランチ・変更なしの前提確認後、指定 app ブランチを取り込んだ。再開時はコミット済みの問題を飛ばす。 |
| 2 | `ccarp2612-og-5.2-002` | 完了 | 計画どおり作問。tool_result の実形式、全数値、既存の出典表示とポリシーを提示し、原因は明言していない。問題文106語。validate・計画確認・check 成功、新規警告なし。 |
| 3 | `ccarp2612-og-5.2-003` | 完了 | 計画どおり作問。1実行1社の制限、188/200件、350対40件と1時間の要件を問題文に提示。正解は固定項目をアプリが開始時の対象表へ書く構成。validate・計画確認・check 成功、新規警告なし。 |
| 4 | `ccarp2612-og-5.2-004` | 完了 | 計画どおり診断問題を作問。tool_result の実形式、借り手が書くフィールド、2,140件の検査先、変更のないツール一覧を提示。判断に使わない背景を削って110語。validate・計画確認・check 成功、新規警告なし。 |
| 5 | `ccarp2612-og-5.2-005` | 完了 | 計画どおり設計レビュー問題を作問。入力を1つずつ示し、手紙のOCRとケースノートの行き先は問題文で結び付けて説明していない。フラグ設定の継続要件も明示。validate・計画確認・check 成功、新規警告なし。 |
