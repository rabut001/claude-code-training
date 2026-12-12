# codex-056：CCDV-F 2612 の問題を作る（b05：スキル 1.1 の10問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

D2 の36問はすべてレビューに合格しました。b05 から D1（Agents and Workflows）に入ります。b05 は、スキル 1.1（Architecture and Runtime Selection）の10問です。

b03・b04 のレビューで、選択肢だけを見ても18問とも正解が当たりました。そこで計画の確認に、次の2つを足しました（`docs/ccdv-f-2612/plan/README.md`）。

- **原則として正しく聞こえる選択肢を、問題文の事実で誤りにする。** b05 では 1・3・8・9 がその形です（1 は「トレースで監査を満たす」、3 は「単純で予測しやすいワークフロー」、8 は「完全な制御のために自前で運用する」、9 は「ドキュメントが勧めるクラウド環境から始める」）。この選択肢は、問題文の事実がなければ正解に見えるように、正解と同じ程度にもっともらしく書いてください。その事実（1 は規制当局の「毎回同じ手順」、3 は「どのファイルを直すかは読むまで分からない」、8 は「運用の担当者がいない」「自社のサーバーで動かす要件はない」、9 は「インターネットから届かない」「監査済みのホストで動かす」）は、問題文ではっきり書きます。
- **正解の選択肢にだけ根拠を書かない。** 「because 〜」のような根拠を正解だけに付けると、選択肢だけで当たります。書くなら、誤りの選択肢にも同じ程度の根拠を書きます。10（提案の評価）では、4つの選択肢すべてが「満たす／満たさない」と理由を持つ形になっています。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-1.1-001` | `plan/d1/ccdvf2612-og-1.1-001.json` | `fintech-ops` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccdvf2612-og-1.1-002` | `plan/d1/ccdvf2612-og-1.1-002.json` | `support-chat` | `eval-results` | `direct` | 2 | `best-approach` |
| 3 | `ccdvf2612-og-1.1-003` | `plan/d1/ccdvf2612-og-1.1-003.json` | `coding-agent` | `request` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccdvf2612-og-1.1-004` | `plan/d1/ccdvf2612-og-1.1-004.json` | `knowledge-assistant` | `eval-results` | `direct` | 3 | `best-approach` |
| 5 | `ccdvf2612-og-1.1-005` | `plan/d1/ccdvf2612-og-1.1-005.json` | `coding-agent` | `usage-data` | `symptom` | 2 | `most-effective` |
| 6 | `ccdvf2612-og-1.1-006` | `plan/d1/ccdvf2612-og-1.1-006.json` | `saas-feature` | `usage-data` | `tradeoff` | 1 | `best-approach` |
| 7 | `ccdvf2612-og-1.1-007` | `plan/d1/ccdvf2612-og-1.1-007.json` | `support-chat` | `config` | `direct` | 2 | `best-approach` |
| 8 | `ccdvf2612-og-1.1-008` | `plan/d1/ccdvf2612-og-1.1-008.json` | `data-pipeline` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 9 | `ccdvf2612-og-1.1-009` | `plan/d1/ccdvf2612-og-1.1-009.json` | `fintech-ops` | `requirement` | `tradeoff` | 3 | `best-approach` |
| 10 | `ccdvf2612-og-1.1-010` | `plan/d1/ccdvf2612-og-1.1-010.json` | `health-notes` | `requirement` | `knowledge` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccdv-f-2612/d1/`。どれも1つ選ぶ問題で、`subdomain` は `1.1 Architecture and Runtime Selection` です。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/1.1.md`
- 正解の位置（a〜d）は、10問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 「ワークフロー」「エージェント」という呼び名で正誤が決まらないようにします。道筋がコードで決まっているかどうかを、言葉で書きます（差の方針 G-1.1-a）。
  - 記事の数値（トークンの倍率、評価の割合など）は書きません。問題文の数値は、計画にある、その会社のデータだけです（G-1.1-f）。
  - Managed Agents のベータのヘッダー、リサーチプレビューの機能、「self-hosted Managed Agents」（サービス全体を自前で動かすもの）は書きません（G-1.1-c・d）。
  - 7 は、承認を強制する場所を問う設計の問題です。フックの書き方やオプションの綴りでは正誤が決まらないようにします（「事前承認のツールの一覧」「承認のコールバック」のように言葉で書く）。
  - `symptom` の5は、原因（作業が密に結びついていて並列に向かない）を問題文に書きません。

## 作業メモ（Codex が書く）
