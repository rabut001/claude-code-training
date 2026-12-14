# codex-175：CCAR-P 2612 の問題を作る（b53：スキル 4.4）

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
| 1 | `ccarp2612-og-4.4-001` | `plan/d4/ccarp2612-og-4.4-001.json` | single | `healthcare` | `proposal` | `direct` | 2 | `best-approach` |
| 2 | `ccarp2612-og-4.4-002` | `plan/d4/ccarp2612-og-4.4-002.json` | single | `insurance` | `requirement` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-4.4-003` | `plan/d4/ccarp2612-og-4.4-003.json` | single | `public-sector` | `eval-results` | `knowledge` | 3 | `evaluate-proposal` |
| 4 | `ccarp2612-og-4.4-004` | `plan/d4/ccarp2612-og-4.4-004.json` | single | `logistics` | `process` | `direct` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.4 Experimental Design for Configuration Comparison` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.4.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **計算で決まる問題です。** 計画の `situation` の数字（ケース数、1回の費用、予算、期限、同じケースをくり返したときの結果の動き、構成の差）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - 統計の検定の名前、式、信頼水準、しきい値、推奨される試行回数やセットの大きさは出しません。考え方は、何をするかで書きます（G-4.4-a・b）。
  - 選択肢だけで正解が読めないようにする問題です。「試行を増やす」「ケースを増やす」「同じケースで比べる」のような教科書どおりに見える選択肢が、問題文の数字で誤りになるように書きます。誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません。
  - 2（insurance）は引受けの問題です。保険金の請求の処理にしません。
  - 3 は `knowledge` です。正解の選択肢がほかより目立って長くならないようにします（計画では 30語で、ほかは 24〜27語。ほかとそろえる）。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.4-001` | 完了 | 計画どおり作問。validate・check_ccar_f・check（159テスト）成功。新規警告なし。 |
| 2 | `ccarp2612-og-4.4-002` | 完了 | 引受けの設定を維持し、全数値を記載。validate・check_ccar_f・check（159テスト）成功。新規警告なし。 |
| 3 | `ccarp2612-og-4.4-003` | 完了 | 試行回数と同じケースでの比較の違いを問う知識問題。4択の長さをそろえた。validate・check_ccar_f・check（159テスト）成功。新規警告なし。 |
| 4 | `ccarp2612-og-4.4-004` | 完了 | 全数値と構成の差を記載し、実行時間帯をそろえる設計を正解にした。validate・check_ccar_f・check（159テスト）成功。新規警告なし。 |

- 再開位置：004 まで検証済み。4問のコミット後、最終確認と完了記録を行う。未コミットのこの指示書の状態・作業メモは、この実行で更新したもの。
