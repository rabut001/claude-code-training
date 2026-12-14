# codex-094：CCAR-P 2612 の問題を作る（b02：スキル 3.3）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.3-001` | `plan/d3/ccarp2612-og-3.3-001.json` | single | `public-sector` | `eval-results` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-3.3-002` | `plan/d3/ccarp2612-og-3.3-002.json` | single | `legal-compliance` | `proposal` | `tradeoff` | 2 | `evaluate-proposal` |
| 3 | `ccarp2612-og-3.3-003` | `plan/d3/ccarp2612-og-3.3-003.json` | single | `insurance` | `throughput` | `direct` | 2 | `most-effective` |
| 4 | `ccarp2612-og-3.3-004` | `plan/d3/ccarp2612-og-3.3-004.json` | single | `fin-services` | `cost-telemetry` | `tradeoff` | 2 | `binding-constraint` |
| 5 | `ccarp2612-og-3.3-005` | `plan/d3/ccarp2612-og-3.3-005.json` | single | `logistics` | `requirement` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、すべて `3.3 Relieving the Binding Performance Constraint` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.3.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です。** 計画の `situation` の数字（正答率の下限と今の値、遅延の上限と今の値、試した結果）は、すべて問題文に入れます。数字を変えたり省いたりしません。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - 問題文で、どの条件が拘束になるかを言いません（`symptom`・`tradeoff` の問題）。
  - 選択肢は「打つ手；受け入れること」の形で、長さをそろえます。正解の選択肢にだけ数字や問題文の細部を書きません。
  - モデルの名前、価格、速さ、キャッシュの寿命や最低の長さは書きません（`notes/ts/3.3.md` の G-3.3 の方針）。
  - 問題文は 110語までです。長くなるときは、数字以外の説明を削ります。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.3-001` | 完了 | 計画どおり作成。追加検索1回約2.5秒を avoid の計算に沿って問題文にも明記。validate・check_ccar_f・check 成功。対象問の警告なし。 |
| 2 | `ccarp2612-og-3.3-002` | 完了 | 計画どおり作成。直列案の合計時間や拘束条件は問題文で明かしていない。validate・check_ccar_f・check 成功。対象問の警告なし。 |
| 3 | `ccarp2612-og-3.3-003` | 完了 | 計画どおり作成。独立性・各呼び出しの時間・小型ティアの試験値を明示。validate・check_ccar_f・check 成功。対象問の警告なし。 |
| 4 | `ccarp2612-og-3.3-004` | 完了 | 計画どおり作成。全テレメトリ・間隔・試験値を保持。キャッシュの寿命・最低長・改善倍率を記載せず。validate・check_ccar_f・check 成功。対象問の警告なし。 |
| 5 | `ccarp2612-og-3.3-005` | 完了 | 計画どおり作成。逐語転記と利用箇所を明示し、推論の削除と読まれないようにした。validate・check_ccar_f・check 成功。対象問の警告なし。 |

### 完了記録

- 前提確認：`content/ccar-p-2612-author` 上で未コミットの変更なし。`app/ccar-p-2612-batches` を取り込み、表の順に5問を作成し、各問を個別にコミットした。
- 作成数：英語の single 問題5問。`ja` は全問 `todo`。参考資料は計画をそのまま使用し、補足は追加していない。
- 数値・長さ：計画の situation にある数値をすべて問題文に保持。check_ccar_f の数え方で、問題文は順に103・103・102・104・104語、選択肢は25〜28語。各問の最長／最短比は1.5以下。
- 確認：各問で `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` が成功。テスト159件成功。今回の5問について、語数・選択肢の長さ・参考資料・公式サンプルとの言い回しの重なりの警告なし。
- 残った警告：validate の予定問題数不足（18/180問）は量産途中のため。check_ccar_f の既存 `ccarp2612-og-3.8-004` の2件（explanation 48語、理由と解説の合計129語）は今回の対象外なので変更していない。
- 計画への申し送り：計画の変更依頼なし。3.3-001 の追加検索1回約2.5秒は avoid の計算から問題文にも明示。3.3-004 は計画の方針に沿い、キャッシュ後の具体的な秒数や改善倍率を断定せず、初回の処理時間を受け入れる選択として記述した。
- 全問作成済みで再開対象なし。push はしていない。Claude のレビュー待ち。
