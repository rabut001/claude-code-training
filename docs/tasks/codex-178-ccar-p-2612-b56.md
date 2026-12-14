# codex-178：CCAR-P 2612 の問題を作る（b56：スキル 4.7）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d4`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d4` で取り込む。`docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-4.7-001` | `plan/d4/ccarp2612-og-4.7-001.json` | single | `healthcare` | `eval-results` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccarp2612-og-4.7-002` | `plan/d4/ccarp2612-og-4.7-002.json` | single | `legal-compliance` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-4.7-003` | `plan/d4/ccarp2612-og-4.7-003.json` | single | `logistics` | `config` | `knowledge` | 2 | `most-effective` |
| 4 | `ccarp2612-og-4.7-004` | `plan/d4/ccarp2612-og-4.7-004.json` | dropdown | `public-sector` | `proposal` | `tradeoff` | 2 | `yes-no-adopt` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.7 Model Version Migration` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.7.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **実在のモデル名、モデルの ID、ID の形式、廃止の日付、廃止の状態のラベル、HTTP のエラーコードは出しません。** 廃止までの日数、版の状態、エイリアスかどうかは、計画のとおり問題文に事実として書きます（G-4.7-a・b）。
  - 打つ手（固定する、プロンプトを直す、評価をやり直す、見送る）は効果で書きます。effort、サンプリング、思考の設定、トークナイザーは出しません（G-4.7-c）。
  - **数字で決まる問題です。** 日数、週、課題の種類ごとの合格率、基準、ばらつきの数字は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかが書いてあります。
  - 4 はドロップダウン（YES/NO、6行のうち Yes は3行）です。要件は問題文の前半に事実の文で書き、最後の指示は作問ガイドの「4-2」の `yes-no-adopt` の決まった文（"For each proposal, select Yes if you would adopt it, or No if you would not."）にします。名詞を変えません。Yes の行にだけ理由や細部を書きません。問題文は 100語までにします。
  - 1・2 は問題文の事実が多いので、選択肢を退けるのに使わない背景を削って 110語に収めます。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.7-001` | | |
| 2 | `ccarp2612-og-4.7-002` | | |
| 3 | `ccarp2612-og-4.7-003` | | |
| 4 | `ccarp2612-og-4.7-004` | | |
