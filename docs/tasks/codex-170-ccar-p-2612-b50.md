# codex-170：CCAR-P 2612 の問題を作る（b50：スキル 4.1）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d4`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d4` で取り込む。`docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-4.1-001` | `plan/d4/ccarp2612-og-4.1-001.json` | single | `legal-compliance` | `eval-results` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-4.1-002` | `plan/d4/ccarp2612-og-4.1-002.json` | single | `insurance` | `incident` | `symptom` | 2 | `missing-element` |
| 3 | `ccarp2612-og-4.1-003` | `plan/d4/ccarp2612-og-4.1-003.json` | dropdown | `retail` | `throughput` | `direct` | 2 | `yes-no-effective` |
| 4 | `ccarp2612-og-4.1-004` | `plan/d4/ccarp2612-og-4.1-004.json` | single | `healthcare` | `cost-telemetry` | `symptom` | 2 | `most-effective` |
| 5 | `ccarp2612-og-4.1-005` | `plan/d4/ccarp2612-og-4.1-005.json` | single | `eng-platform` | `process` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.1 Evaluation Coverage Gaps` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **評価の指標は、何を数え、どのケースで、どう採点し、どうリリースを止めるかで書きます。** 「groundedness」「latency」のような次元の名前で正誤が決まる書き方にしません（G-4.1-a）。安全性・セキュリティの指標も、確かめる振る舞いで書き、スキャナーや製品の名前を出しません（G-4.1-e）。
  - **数字で決まる問題です。** 計画の `situation` の数字（ケース数、割合、トークン、秒、分）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - 2（insurance）は契約の手続きの問題です。保険金の請求の処理にしません。
  - 3 はドロップダウン（YES/NO、5行のうち Yes は1行）です。要件は問題文の前半に事実の文で書き、最後の指示は作問ガイドの「4-2」の決まった文にします。Yes の行にだけ理由や細部を書きません。
  - 1・2・4 は `symptom` です。足りなかった指標（原因）を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.1-001` | 作成済み | 計画どおり。対象問題の警告なし。3コマンド成功。再開位置：001のコミット後は002から。未コミットの対象問題は書きかけとして扱う。 |
| 2 | `ccarp2612-og-4.1-002` | 作成済み | 計画どおり（契約の変更手続き）。対象問題の警告なし。3コマンド成功。再開位置：002のコミット後は003から。 |
| 3 | `ccarp2612-og-4.1-003` | 作成済み | 計画どおり（5行、Yes 1行）。要件を冒頭、指示を定型文にした。対象問題の警告なし。3コマンド成功。再開位置：003のコミット後は004から。 |
| 4 | `ccarp2612-og-4.1-004` | 作成済み | 計画どおり。入力と出力の合計で予算を判定。対象問題の警告なし。3コマンド成功。再開位置：004のコミット後は005から。 |
| 5 | `ccarp2612-og-4.1-005` | 作成済み | 計画どおり。400件×3秒＋20分＝40分、レビュー20/400件、5回の実行100分で選別。対象問題の警告なし。3コマンド成功。再開位置：005のコミット後は最終確認と完了メモ。 |
