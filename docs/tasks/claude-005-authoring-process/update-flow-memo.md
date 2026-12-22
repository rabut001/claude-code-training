# メモ：公開した問題を直すときの流れ（あとで検討する）

- 状態：**メモだけ**（2026-12-22）。初回作成の流れ（`docs/authoring/`）を整理したあとに検討する
- 対象：公開した試験の問題を直す・足すときの流れ（以下「修正作成の流れ」）

## 1. ユーザーが決めたこと（2026-12-22）

- 初回作成の流れを整理したあとに、修正作成の流れも整理する。詳細はそのときに決める。
- 公開のあとに問題点が見つかったときは、**その修正のときに、共通の手順へ反映すべきことがないかを確かめる**。
  - 前の版の資料を次の版の作問で読んで拾う形にはしない。反映するかの判断を挟まないと、引き継ぐべきでない内容まで引き継がれるため。
- 試験ガイドに載っていない事実（例：ドロップダウンの形式）は、初回作成の工程9（振り返り）で共通の手順に反映する。これも、前の版を参照する理由にはしない。

## 2. 検討のときの材料：小さな改訂の実例

CCAR-F の試験ガイド v1.2（2026-12-10 に掲載、「Effective December 2026」）は、v1.1 と本文を比べると、次の違いだけだった。

- 分野、配分、30個の Task Statement、問題数、シナリオは同じ。削られた知識・スキルはない。
- 問題の形式が「multiple-choice and multiple-response」から「scenario-based multiple-choice」になった。
- 知識・スキルが足された：設定ファイルの権限ルールとフックの使い分け、`--max-turns`・`--max-budget-usd`、`--system-prompt`・`--append-system-prompt`、`REVIEW.md`、会話履歴のスライディングウィンドウ、ツール定義が使うコンテキスト。

出典：公式の [CCAR-F の資格ページ](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification)からリンクされている [v1.2 の試験ガイド](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1796944047/Claude+Certified+Architect+-+Foundations+Exam+Guide+%28v1.2%29.pdf)。

## 3. まだ決めていないこと

- 小さな改訂のとき、問題を足す・直すだけで済ませるか、新しい試験IDで作り直すか。その線引き。
- 小さな改訂を、`docs/data-format.md` の「4-1」（版が違えば別の試験として扱う）とどう合わせるか。
