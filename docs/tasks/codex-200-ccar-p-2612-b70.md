# codex-200：CCAR-P 2612 の問題を作る（b70：スキル 5.1）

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
| 1 | `ccarp2612-og-5.1-001` | `plan/d5/ccarp2612-og-5.1-001.json` | single | `retail` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccarp2612-og-5.1-002` | `plan/d5/ccarp2612-og-5.1-002.json` | single | `eng-platform` | `incident` | `symptom` | 3 | `most-effective` |
| 3 | `ccarp2612-og-5.1-003` | `plan/d5/ccarp2612-og-5.1-003.json` | dropdown（5行） | `insurance` | `architecture` | `direct` | 2 | `phase` |
| 4 | `ccarp2612-og-5.1-004` | `plan/d5/ccarp2612-og-5.1-004.json` | single | `healthcare` | `discovery-notes` | `tradeoff` | 2 | `best-approach` |
| 5 | `ccarp2612-og-5.1-005` | `plan/d5/ccarp2612-og-5.1-005.json` | single | `logistics` | `trace` | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-p-2612/d5/`
- `subdomain` は、すべて `5.1 Guardrail Placement` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`（とくに「4-6」のドロップダウン）、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/5.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - この worktree での最初の作業です。最初に `git merge --no-edit app/ccar-p-2612-d5` を行い、`docs/ccar-p-2612/plan/d5/` があることを確かめます。
  - **どの問題も「正当な使い方を損なわずに」が条件です。** 計画の `situation` にある正当な使い方（要件）と、それを数字で示す事実は、すべて問題文に入れます。計画の `avoid` に、どの事実がどの選択肢を退けるかがあります。
  - 正解の選択肢を、原則の言葉（「すべてを検査する」「決定的に止める」など）で書かないでください。誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません。
  - 3 はドロップダウン（段階）です。4つの検査が何をするかは問題文に書き、どの対策がどの段階かは書きません。最後の指示は作問ガイドの「4-2」の決まった文（名詞だけ "control" に変える）にします。
  - 5 のトレースは、Claude の `tool_use` ブロックの実際の形式で見せます（作問ガイドの「4-1」）。独自の形式のログ行は作りません。
  - 2・5 は `symptom` です。原因を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-5.1-001` | 完了 | 計画どおり作問。要件・試行の全数値を問題文に収めた。validate・計画確認・check 成功、新規警告なし。前提確認済み（指定ブランチ、変更なし）、指定 app ブランチ取り込み済み。 |
| 2 | `ccarp2612-og-5.1-002` | 完了 | 計画どおり作問。許可先・push・外部トークンの所在を提示し、原因の説明を問題文から除いた。validate・計画確認・check 成功、新規警告なし。 |
| 3 | `ccarp2612-og-5.1-003` | 完了 | 計画どおり5行の段階選択。choices・答えは計画どおり、4検査の説明と全文の銀行情報を読む要件を提示。最後は定型文。validate・計画確認・check 成功、新規警告なし。 |
| 4 | `ccarp2612-og-5.1-004` | 完了 | 計画どおり作問。3製品・非管理端末・60%の正当な利用と、全プロンプトの許可／拒否のみという機能を明示。validate・計画確認・check 成功、新規警告なし。 |
| 5 | `ccarp2612-og-5.1-005` | 完了 | 計画どおり作問。tool_use の type・name・input を1行のJSON抜粋で提示。3回の成功と財務集計を示し、原因の説明は除いた。validate・計画確認・check 成功、新規警告なし。 |
