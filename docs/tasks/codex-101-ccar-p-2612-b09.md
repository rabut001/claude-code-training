# codex-101：CCAR-P 2612 の問題を作る（b09：スキル 1.2）

- 状態：完了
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
| 1 | `ccarp2612-og-1.2-001` | 完了 | 計画どおり。validate・計画チェック・check 成功。この問題の警告なし。 |
| 2 | `ccarp2612-og-1.2-002` | 完了 | 計画どおり。設定名をチーム独自と明記。validate・計画チェック・check 成功。この問題の警告なし。 |
| 3 | `ccarp2612-og-1.2-003` | 完了 | 計画どおり。症状・構成・ログを提示し、原因は選択肢で問う。validate・計画チェック・check 成功。この問題の警告なし。 |
| 4 | `ccarp2612-og-1.2-004` | 完了 | 計画どおり。4案ともルールの置き場所・アクセス範囲・受け入れる負担を記述。validate・計画チェック・check 成功。この問題の警告なし。 |
| 5 | `ccarp2612-og-1.2-005` | 完了 | 計画どおりの5行・4段階。役割・要件を問題文で定義し、末尾は指定の定型文。validate・計画チェック・check 成功。この問題の警告なし。 |

### 完了記録

- 前提確認：`content/ccar-p-2612-author`、未コミット変更なし。`app/ccar-p-2612-batches` を取り込んで着手した。
- 作成：`ccarp2612-og-1.2-001`〜`005` の5問（single 4問、dropdown 1問・5行）。英語のみ、`ja.status` は `todo`。各問を個別にコミットした。
- 計画からの変更なし。001・002の計算は選択肢の理由・解説だけに置き、問題文では使用量や限界を計算して示していない。003も構成とログの事実から原因を選ばせる形にした。
- 004は選択肢を短くしつつ、固定手順・ツールなしの抽出・コードによるルール適用・担当者が編集できる表・申請単位のアクセス・地域別の出力先・例外の人手対応を維持した。計画への修正依頼、判断保留なし。
- 各問で `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` が成功。最終の `./dev check` も成功（159テスト、検証、ビルド）。今回の5問の警告なし。既存のS01を用いた公式サンプルとの言い回しの重なり検査でも警告なし。
- 残った警告：量産途中の総数52/180問が1件。計画チェックの既存4件は、`3.6-001` の問題文119語、`3.8-004` の解説48語・理由と解説の合計129語、`3.8-005` の問題文135語。今回の対象外なので変更していない。
- レビュー待ち。push はしていない。
