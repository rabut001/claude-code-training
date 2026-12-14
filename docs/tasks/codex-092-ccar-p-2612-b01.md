# codex-092：CCAR-P 2612 の問題を作る（b01：スキル 3.1）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

量産の最初のバッチです。試作（`codex-088`）と同じ書き方で作ります。試作のレビュー（`docs/ccar-p-2612/review/pilot.md`）で決まったことは、計画の `situation` と `avoid` にすでに入れてあります。

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.1-001` | `plan/d3/ccarp2612-og-3.1-001.json` | single | `it-ops` | `config` | `direct` | 2 | `most-effective` |
| 2 | `ccarp2612-og-3.1-002` | `plan/d3/ccarp2612-og-3.1-002.json` | single | `logistics` | `trace` | `symptom` | 2 | `most-effective` |
| 3 | `ccarp2612-og-3.1-003` | `plan/d3/ccarp2612-og-3.1-003.json` | single | `legal-compliance` | `proposal` | `tradeoff` | 3 | `evaluate-proposal` |
| 4 | `ccarp2612-og-3.1-004` | `plan/d3/ccarp2612-og-3.1-004.json` | single | `public-sector` | `architecture` | `direct` | 2 | `best-approach` |
| 5 | `ccarp2612-og-3.1-005` | `plan/d3/ccarp2612-og-3.1-005.json` | **dropdown**（YES/NO） | `eng-platform` | `config` | `direct` | 2 | `yes-no-adopt` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、すべて `3.1 Least-Privilege Tool Configuration` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **正誤を問題文の事実で決める。** 計画の `avoid` に「どの問題文の事実が、どの選択肢（行）を退けるか」を書いてあります。その事実を必ず問題文に入れます。とくに 3 は、問題文がなければいちばんよく見える選択肢（12のツールを分けたまま、それぞれのエージェントに必要なものだけを渡す）が、問題文の「14%」の事実で誤りになる問題です。
  - **選択肢の長さをそろえる。** 1 は計画の正解の要点（25語）が誤りの要点（17語）より長いので、正解を長くしすぎないように、誤りの選択肢を少し具体的にするか正解を短くしてそろえます。
  - 2 は `symptom` です。原因（使わないツールまでつながっている）を問題文に書きません。
  - 5 の指示の文は "For each proposal, select Yes if you would adopt it, or No if you would not." です。要件（テストをシェルで動かす、指摘をプルリクエストのコメントで書く、デプロイは別のリリース用のサブエージェントだけが行う）は問題文の前半に短い事実の文で書き、指示の文に条件を入れません。行は 8〜20語で長さをそろえ、Yes の行を No の行より詳しくしません。
  - ツールの名前や設定の項目名で正誤が決まらないようにします（作問ガイドの「3-2」、`notes/ts/3.1.md` の G-3.1 の方針）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.1-001` | | |
| 2 | `ccarp2612-og-3.1-002` | | |
| 3 | `ccarp2612-og-3.1-003` | | |
| 4 | `ccarp2612-og-3.1-004` | | |
| 5 | `ccarp2612-og-3.1-005` | | |
