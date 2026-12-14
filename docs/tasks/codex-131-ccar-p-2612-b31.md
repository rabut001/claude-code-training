# codex-131：CCAR-P 2612 の問題を作る（b31：スキル 2.2）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-2.2-001` | `plan/d2/ccarp2612-og-2.2-001.json` | single | `fin-services` | `incident` | `symptom` | 2 | `most-effective` |
| 2 | `ccarp2612-og-2.2-002` | `plan/d2/ccarp2612-og-2.2-002.json` | single | `it-ops` | `trace` | `symptom` | 2 | `best-approach` |
| 3 | `ccarp2612-og-2.2-003` | `plan/d2/ccarp2612-og-2.2-003.json` | dropdown（5行） | `saas-tenant` | `proposal` | `direct` | 2 | `yes-no-effective` |
| 4 | `ccarp2612-og-2.2-004` | `plan/d2/ccarp2612-og-2.2-004.json` | single | `legal-compliance` | `eval-results` | `symptom` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d2/`
- `subdomain` は、すべて `2.2 System Prompt Diagnosis and Revision` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`（3 はとくに「4-2」「4-6」）、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/2.2.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **「正当なばらつきを縛りすぎずに」がこのスキルの条件です。** どの問題にも、症状は消えるが、問題文が「変わってよい・残す」と書いたもの（回答の形、手順の数、質問をしない流れなど）を縛りすぎる選択肢（または No の行）があります。その「残すもの」の事実を、必ず問題文に書きます。
  - システムプロンプトは、短い引用（バッククォート）か文で見せます。1・2・4 は `symptom` なので、何が書かれていないか（原因）を問題文で言いません。
  - 例を足す、思考させる、構造化出力、モデルの段階、設定の値は、どの選択肢にも書きません（G-2.2-c・e）。
  - 3 は YES/NO のドロップダウンです。最後の指示は作問ガイドの「4-2」の決まった文にし、要件（手順を説明する返事は 12 の手順まで残す、など）は問題文の前半に短い事実の文で書きます。Yes の行にだけ根拠や細部を書きません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ問題文の事実を理由として書きません。問題文は 110語までです。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-2.2-001` | 完了 | 計画どおり作問。3つの確認を通過し、この問題の警告なし。 |
| 2 | `ccarp2612-og-2.2-002` | 完了 | 計画どおり作問。3つの確認を通過し、この問題の警告なし。 |
| 3 | `ccarp2612-og-2.2-003` | 完了 | 計画どおり5行（Yes 2・No 3）で作問。12手順の維持を問題文前半に記載し、指示は定型文。3つの確認を通過し、この問題の警告なし。 |
| 4 | `ccarp2612-og-2.2-004` | 完了 | 計画どおり作問。3つの確認を通過し、この問題の警告なし。 |
