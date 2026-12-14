# codex-134：CCAR-P 2612 の問題を作る（b33：スキル 2.4）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-2.4-001` | `plan/d2/ccarp2612-og-2.4-001.json` | single | `healthcare` | `trace` | `symptom` | 2 | `most-effective` |
| 2 | `ccarp2612-og-2.4-002` | `plan/d2/ccarp2612-og-2.4-002.json` | single | `legal-compliance` | `cost-telemetry` | `symptom` | 3 | `most-effective` |
| 3 | `ccarp2612-og-2.4-003` | `plan/d2/ccarp2612-og-2.4-003.json` | single | `knowledge-base` | `config` | `direct` | 2 | `best-approach` |
| 4 | `ccarp2612-og-2.4-004` | `plan/d2/ccarp2612-og-2.4-004.json` | single | `retail` | `adr` | `tradeoff` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d2/`
- `subdomain` は、すべて `2.4 Context Composition and Token Economics` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/2.4.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です。** 計画の `situation` のトークンの内訳、1日の呼び出しの数、チームの上限、キャッシュの読み書きの割合は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。数字を変えるときは、その計算がそのまま成り立つかを確かめます。
  - **問題文がなければいちばんよく見える選択肢**（2 の契約書をキャッシュする、3 のいちばん大きな部分を半分にする、4 の会話を直近だけにする）を、問題文の数字か「作業がそれを使う」という事実で誤りにする問題です。その事実を必ず問題文に書きます。
  - キャッシュは問題文の読み書きの数字だけで扱い、価格・倍率・寿命・最小の長さ・ブレークポイントの決まりは書きません。要約や直近だけの会話は誤りの選択肢にだけ使います。圧縮（compaction）・context editing・文脈の大きさ・モデルの段階は書きません（G-2.4-b・d）。
  - 1・2 は `symptom` です。原因（どの部分が無駄か）を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。2 は正解と誤りの1つが同じ書き出し（Return only）なので、ほかの選択肢と書き出しが偏らないようにします。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-2.4-001` | 完了 | 計画どおり作成。日次225M→99M、要約90M（逐語引用を失う）、記録全削除でも180M、指示・ツール半減207Mを確認。3種類の検証に合格し、本問の警告なし。 |
| 2 | `ccarp2612-og-2.4-002` | 完了 | 計画どおり作成。選択肢の冒頭を Emit / Extend / Drop / Return に変更。変更条項と理由で約3,560出力トークン、支出約63%減、必要削減率1/3を確認。3種類の検証に合格し、本問の警告なし。 |
| 3 | `ccarp2612-og-2.4-003` | 完了 | 計画どおり作成。日次379.9M→187.9M、報告データ半減359.9M、ガイド要約250.3M（全規則の要件違反）、分類表縮小331.3Mを確認。3種類の検証に合格し、本問の警告なし。 |
| 4 | `ccarp2612-og-2.4-004` | | |
