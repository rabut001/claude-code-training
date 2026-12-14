# codex-104：CCAR-P 2612 の問題を作る（b12：スキル 1.5）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.5-001` | `plan/d1/ccarp2612-og-1.5-001.json` | single | `insurance` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccarp2612-og-1.5-002` | `plan/d1/ccarp2612-og-1.5-002.json` | single | `knowledge-base` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-1.5-003` | `plan/d1/ccarp2612-og-1.5-003.json` | single | `logistics` | `proposal` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccarp2612-og-1.5-004` | `plan/d1/ccarp2612-og-1.5-004.json` | single | `public-sector` | `throughput` | `symptom` | 3 | `root-cause` |
| 5 | `ccarp2612-og-1.5-005` | `plan/d1/ccarp2612-og-1.5-005.json` | single | `eng-platform` | `discovery-notes` | `direct` | 2 | `missing-element` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.5 Value-Based Architectural Decisions` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.5.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- 1〜3 と 5 は数字で決まる問題です。問題文で計算せず、数字だけを見せます。値段はチームが測った費用として書き、モデルの名前・価格・割引率は書きません（まとめ資料の G-1.5-b）。
  - 4 は `symptom` です。原因（節約した場所が成果の動かない段階だったこと）を問題文に書かず、計画の数字だけを見せます。
  - 価値の柱（efficiency、productivity など）の名前だけで正誤が決まる書き方にしません（G-1.5-a）。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢の長さと形をそろえます。
  - **選択肢の「受け入れること」（accept …）は、どれも中立の書き方にします。** 誤りの選択肢の受け入れることに、欠点をにおわせる言葉を入れません（b10 のレビューで、選択肢だけで5問とも当てられたため）。
  - 問題文は 110語までを目安にします。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.5-001` | | |
| 2 | `ccarp2612-og-1.5-002` | | |
| 3 | `ccarp2612-og-1.5-003` | | |
| 4 | `ccarp2612-og-1.5-004` | | |
| 5 | `ccarp2612-og-1.5-005` | | |
