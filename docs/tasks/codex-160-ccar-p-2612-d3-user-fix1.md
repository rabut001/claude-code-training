# codex-160：CCAR-P 2612 の D3 を直す（ユーザーの作風の確認の指摘と、トレースの形式の決まり）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

ユーザーが D3 の15問の作風を確認し、3問に指摘がありました。あわせて、**Claude が出力するもの（ログ、トレース、リクエストと応答、エラー）は実際の形式で見せる**という決まりができました（作問ガイドの「3-2」「4-1」。2026-12-14）。独自の形式のログ行を見せていた 3.4-002 も、この決まりに合わせて直します。

## 直すこと

| 順 | 問題ID | 直すこと | 何を見るか |
|---|---|---|---|
| 1 | `ccarp2612-og-3.1-001` | 解説（`en.explanation`）を置き換える | `review/b01.md` の「ユーザーの確認（作風）」の「ccarp2612-og-3.1-001」 |
| 2 | `ccarp2612-og-3.1-002` | 呼び方を「Q&A agent」にし、トレースの抜粋を Claude のツール使用の形式にする | `review/b01.md` の「ユーザーの確認（作風）」の「ccarp2612-og-3.1-002」と、計画 `plan/d3/ccarp2612-og-3.1-002.json` の `situation` |
| 3 | `ccarp2612-og-3.4-002` | トレースの抜粋を Claude の形式にする | `review/b03.md` の「ユーザーの確認（作風）」の「ccarp2612-og-3.4-002」と、計画 `plan/d3/ccarp2612-og-3.4-002.json` の `situation` |
| 4 | `ccarp2612-og-3.8-005` | **計画から作り直す**（ID は変えない） | `review/b07.md` の「ユーザーの確認（作風）」の「ccarp2612-og-3.8-005」と、作り直した計画 `plan/d3/ccarp2612-og-3.8-005.json` |

- 1〜3 は、レビューの記録と計画に書いた部分だけを変えます。ほかの文、選択肢、`note`、`answer`、`references` は変えません。
  - 1：記録にある英文を**そのまま**使います。警告 `explanation が 45 語です` と理由と解説の合計の語数の警告は、ユーザーの決定によるものなので、そのままにします（作業メモにそう書く）。
  - 2：問題文の最初を `A Q&A agent for a freight forwarder answers shipment questions …` にし、残りの `chat agent` を `Q&A agent` にそろえます（問題文の最後の問い、選択肢 a・b・c の `text`、a の `note`）。トレースの抜粋は `tool_use` ブロック `{"name": "reroute_shipment", "input": {"shipment_id": 47, "address": "22 Elm St"}}` と、その `tool_result` の `confirmed` にします。
  - 3：抜粋を、変更の検索の `tool_result` ブロック `{"is_error": true, "content": "authorization failed"}`、ログ検索の `tool_result`（`is_error` なし）、コーディネーターの最後の応答 `"stop_reason": "end_turn"` にします。実行が完了したことは文章で書きます（独自の実行状態のフィールドを作らない）。
- 4 は、今のファイルの中身を、作り直した計画どおりの新しい問題に置き換えます（`id`、`exam`、`domain`、`subdomain` は同じ。`subdomain` は `3.8 Production Reliability Controls`）。計画の `situation` にある抜粋（`HTTP 529 {"type": "error", "error": {"type": "overloaded_error"}}`、`HTTP 200 "stop_reason": "refusal", "stop_details": {"type": "refusal", "category": "cyber"}, "content": []` など）は、フィールドと値を**そのまま**使い、足しも削りもしません。
  - 原因（拒否はエラーではなく普通の応答として返るので、ラッパーが成功として扱っている）を問題文に文章で書きません。抜粋から読み取らせます。
  - 正解の選択肢にだけ、問題文の事実を理由として書きません。選択肢の長さをそろえます。
  - `fallbacks` パラメーター、ベータのヘッダー、SDK のミドルウェア、モデルの名前を選択肢に出しません（計画の `avoid`）。
- 材料：表の計画とレビューの記録、`docs/ccar-p-2612/authoring-guide.md`（特に「3-2」「4-1」）、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.1.md`・`3.4.md`・`3.8.md`
- 1問直すたびに、次を1行ずつ実行してから、その1問だけをコミットします（例：「CCAR-P 2612 作風の確認の直し：ccarp2612-og-3.1-001 の解説に理由を足す」、4 は「CCAR-P 2612 作風の確認の直し：ccarp2612-og-3.8-005 を作り直す」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.1-001` | | |
| 2 | `ccarp2612-og-3.1-002` | | |
| 3 | `ccarp2612-og-3.4-002` | | |
| 4 | `ccarp2612-og-3.8-005`（作り直し） | | |
