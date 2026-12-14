# codex-099：CCAR-P 2612 の問題を作る（b07：スキル 3.2・3.8 の5問目）と、b06 の直し（3.7-002）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.2-005` | `plan/d3/ccarp2612-og-3.2-005.json` | single | `it-ops` | `incident` | `symptom` | 2 | `most-effective` |
| 2 | `ccarp2612-og-3.8-005` | `plan/d3/ccarp2612-og-3.8-005.json` | single | `public-sector` | `trace` | `symptom` | 3 | `most-effective` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、1 が `3.2 Authentication and Authorization Posture`、2 が `3.8 Production Reliability Controls` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.2.md`、`docs/ccar-p-2612/notes/ts/3.8.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - どちらも `symptom` です。原因（1 はツールの結果にトークンが入ること、2 は失敗のたびに最初からやり直すこと）を問題文に書きません。計画の `situation` が見せる証拠（保存された会話、実行の記録）だけを見せます。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 理由を書くなら、誤りの選択肢にも同じ重さの理由を書きます（b06 のレビューで、正解の選択肢だけが問題文の事実を引いていたため選択肢だけで当てられた）。
  - 選択肢の長さをそろえます。

## 直すこと（b06 の1回目の直し）

| 順 | 問題ID | 直すこと | 回 |
|---|---|---|---|
| 3 | `ccarp2612-og-3.7-002` | `docs/ccar-p-2612/review/b06.md` の「ccarp2612-og-3.7-002」の「直すこと」 | 1回目 |

- 1・2 を作ったあとに直します。レビューの記録にない部分は変えません。コミットは「CCAR-P 2612 b06：ccarp2612-og-3.7-002 を直す（1回目）」のように、この1問だけにします。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.2-005` | | |
| 2 | `ccarp2612-og-3.8-005` | | |
| 3 | `ccarp2612-og-3.7-002`（直し） | | |
