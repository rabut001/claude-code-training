# codex-101：CCAR-P 2612 の問題を作る（b09：スキル 1.2）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.2-001` | `plan/d1/ccarp2612-og-1.2-001.json` | single | `retail` | `throughput` | `symptom` | 2 | `fails-first` |
| 2 | `ccarp2612-og-1.2-002` | `plan/d1/ccarp2612-og-1.2-002.json` | single | `insurance` | `config` | `symptom` | 3 | `fails-first` |
| 3 | `ccarp2612-og-1.2-003` | `plan/d1/ccarp2612-og-1.2-003.json` | single | `knowledge-base` | `architecture` | `symptom` | 2 | `root-cause` |
| 4 | `ccarp2612-og-1.2-004` | `plan/d1/ccarp2612-og-1.2-004.json` | single | `fin-services` | `proposal` | `tradeoff` | 3 | `best-approach` |
| 5 | `ccarp2612-og-1.2-005` | `plan/d1/ccarp2612-og-1.2-005.json` | dropdown（5行） | `healthcare` | `architecture` | `direct` | 2 | `phase` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.2 End-to-End Architecture Evaluation` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.2.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 1〜3 は `symptom` です。どの部品が先に壊れるか・原因は何かを問題文に書かず、計算もしません。計画の `situation` の数字と事実だけを見せます（1・2 は数字から計算して答えを出す問題です）。
  - 2 の設定の名前（`sandbox_max_sessions` など）は、チームが自分で付けた名前と分かる書き方にします（Anthropic の設定の名前に見せない）。
  - 5 はドロップダウン（段階）です。作問ガイドの「4-6」に従い、4つの段階が何をするかと要件を問題文の前半に書き、最後は決まった文（"For each step, select the stage where it is performed."）にします。どの行がどの段階かは書きません。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢の長さと形をそろえます。
  - 問題文は 110語までを目安にします。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.2-001` | | |
| 2 | `ccarp2612-og-1.2-002` | | |
| 3 | `ccarp2612-og-1.2-003` | | |
| 4 | `ccarp2612-og-1.2-004` | | |
| 5 | `ccarp2612-og-1.2-005` | | |
