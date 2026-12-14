# codex-105：CCAR-P 2612 の問題を作る（b13：スキル 1.6）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.6-001` | `plan/d1/ccarp2612-og-1.6-001.json` | single | `public-sector` | `requirement` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccarp2612-og-1.6-002` | `plan/d1/ccarp2612-og-1.6-002.json` | single | `legal-compliance` | `discovery-notes` | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarp2612-og-1.6-003` | `plan/d1/ccarp2612-og-1.6-003.json` | single | `it-ops` | `incident` | `symptom` | 2 | `root-cause` |
| 4 | `ccarp2612-og-1.6-004` | `plan/d1/ccarp2612-og-1.6-004.json` | single | `education` | `architecture` | `knowledge` | 2 | `evaluate-proposal` |
| 5 | `ccarp2612-og-1.6-005` | `plan/d1/ccarp2612-og-1.6-005.json` | single | `fin-services` | `throughput` | `tradeoff` | 3 | `best-approach` |
| 6 | `ccarp2612-og-1.6-006` | `plan/d1/ccarp2612-og-1.6-006.json` | dropdown（5行） | `saas-tenant` | `adr` | `direct` | 2 | `yes-no-valid` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.6 Deployment Surface and Agent Runtime Selection` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.6.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **どの提供面・実行環境で何が使えるか、どこにデータが残るかは、計画の `situation` のとおり、組織の調べた事実として問題文に書きます。** 覚えていないと解けない書き方にしません（まとめ資料の G-1.6-a〜e）。ガイドの4つの名前（Anthropic API、Amazon Bedrock、Google Vertex AI、Microsoft Foundry）以外の提供面の名前、機能の一覧、ベータのヘッダー、地域の値は書きません。
  - 3 は `symptom` です。原因（会話の記録が、消えたコンテナのローカルのディスクにだけあったこと）を問題文に書かず、計画の記録と数字だけを見せます。
  - 4 は `knowledge` です。正解は、実行環境が何を受け持ち、チームが何を受け持つかという変わらない概念で決まります。製品の一覧や日付で決まる書き方にしません。
  - 6 はドロップダウン（YES/NO、`yes-no-valid`）です。作問ガイドの「4-6」に従い、要件の文を問題文の前半に置き、最後は決まった文（"For each statement, select Yes if it is valid, or No if it is not."）にします。どの行が Yes かは書きません。Yes の行にだけ根拠や細部を書きません。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢の長さと形をそろえます。
  - **選択肢の「受け入れること」（accept …）は、どれも中立の書き方にします。** 誤りの選択肢の受け入れることに、欠点をにおわせる言葉を入れません（b10 のレビューで、選択肢だけで5問とも当てられたため）。
  - 問題文は 110語までを目安にします。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.6-001` | | |
| 2 | `ccarp2612-og-1.6-002` | | |
| 3 | `ccarp2612-og-1.6-003` | | |
| 4 | `ccarp2612-og-1.6-004` | | |
| 5 | `ccarp2612-og-1.6-005` | | |
| 6 | `ccarp2612-og-1.6-006` | | |
