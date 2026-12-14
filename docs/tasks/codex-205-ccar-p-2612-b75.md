# codex-205：CCAR-P 2612 の問題を作る（b75：スキル 5.6）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d5`
- 作業フォルダ：`~/repos/claude-code-training.codex-d5`
- 取り込むブランチ：`app/ccar-p-2612-d5`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d5` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d5` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-5.6-001` | `plan/d5/ccarp2612-og-5.6-001.json` | single | `healthcare` | `eval-results` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-5.6-002` | `plan/d5/ccarp2612-og-5.6-002.json` | single | `education` | `eval-results` | `symptom` | 2 | `root-cause` |
| 3 | `ccarp2612-og-5.6-003` | `plan/d5/ccarp2612-og-5.6-003.json` | single | `public-sector` | `discovery-notes` | `direct` | 2 | `most-effective` |
| 4 | `ccarp2612-og-5.6-004` | `plan/d5/ccarp2612-og-5.6-004.json` | single | `insurance` | `incident` | `symptom` | 3 | `best-approach` |
| 5 | `ccarp2612-og-5.6-005` | `plan/d5/ccarp2612-og-5.6-005.json` | single | `retail` | `proposal` | `tradeoff` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d5/`
- `subdomain` は、すべて `5.6 Bias Source Identification and Mitigation` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/5.6.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **偏りの出どころ（データ・プロンプトの書き方・評価の設計）を、問題文の数字で見分ける問題です。** 計画の `situation` の、グループごとの割合と、条件を1つ変えたときの割合は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかがあります。数字は計画どおりに入れ、計算の答えや「出どころは〜だ」という結論は問題文に書きません。
  - 公平さの指標の名前、人口の統計、研究記事の数字で正誤が決まらないようにします。2 の採点は、手順の答えと照らすスクリプトです。LLM の判定役の偏り（位置、長さ、自分の出力のひいき）の話にしないでください（4.3 の範囲）。
  - 1・2・4 は `symptom` です。原因を問題文で言いません。
  - 5 は事実が多いので、退けるのに使わない背景を数字より先に削ります。
  - 前のバッチでは、選択肢だけの解答役が数字や期限で決まる問題だけを外しました。正解の選択肢を原則の言葉で書かず、誤りの選択肢の「受け入れること」に欠点をにおわせる言葉を入れないでください。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（事実が多いときは、退けるのに使わない背景を削る）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-5.6-001` | | |
| 2 | `ccarp2612-og-5.6-002` | | |
| 3 | `ccarp2612-og-5.6-003` | | |
| 4 | `ccarp2612-og-5.6-004` | | |
| 5 | `ccarp2612-og-5.6-005` | | |
