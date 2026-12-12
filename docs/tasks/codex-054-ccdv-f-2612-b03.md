# codex-054：CCDV-F 2612 の問題を作る（b03：スキル 2.2 の9問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b01（2.1）と b02（2.4）の12問は、レビューに合格し、ユーザーも了承しました。b03 は、スキル 2.2（Application Boundary and Surface Behavior）の9問です。2.2 には試作の問題がないので、9問とも新しく作ります。

b01・b02 のレビューで分かったこと：

- 選択肢だけを見ても、正解が当たる問題が多くありました（正解が教科書どおりのやり方だったため）。b03 では、**教科書どおりの選択肢が、問題文の事実で誤りになる問題**を入れています（1 と 6）。その事実（1 は予算の制約、6 はデータの規則）を、問題文ではっきり書いてください。
- 誤りの選択肢の値は、正しい範囲の中にします。上限などを超える値は使いません（計画にある値だけを使う）。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-2.2-001` | `plan/d2/ccdvf2612-og-2.2-001.json` | `support-chat` | `request` | `symptom` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-2.2-002` | `plan/d2/ccdvf2612-og-2.2-002.json` | `health-notes` | `tool-def` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccdvf2612-og-2.2-003` | `plan/d2/ccdvf2612-og-2.2-003.json` | `data-pipeline` | `code` | `symptom` | 2 | `most-effective` |
| 4 | `ccdvf2612-og-2.2-004` | `plan/d2/ccdvf2612-og-2.2-004.json` | `coding-agent` | `trace` | `knowledge` | 2 | `root-cause` |
| 5 | `ccdvf2612-og-2.2-005` | `plan/d2/ccdvf2612-og-2.2-005.json` | `saas-feature` | `code` | `symptom` | 3 | `most-effective` |
| 6 | `ccdvf2612-og-2.2-006` | `plan/d2/ccdvf2612-og-2.2-006.json` | `fintech-ops` | `requirement` | `tradeoff` | 3 | `evaluate-proposal` |
| 7 | `ccdvf2612-og-2.2-007` | `plan/d2/ccdvf2612-og-2.2-007.json` | `ops-agent` | `request` | `direct` | 2 | `best-approach` |
| 8 | `ccdvf2612-og-2.2-008` | `plan/d2/ccdvf2612-og-2.2-008.json` | `ci-automation` | `config` | `symptom` | 2 | `most-effective` |
| 9 | `ccdvf2612-og-2.2-009` | `plan/d2/ccdvf2612-og-2.2-009.json` | `data-pipeline` | `trace` | `direct` | 2 | `best-approach` |

- 置き場所：`data/questions/ccdv-f-2612/d2/`。どれも1つ選ぶ問題で、`subdomain` は `2.2 Application Boundary and Surface Behavior` です。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/2.2.md`
- 正解の位置（a〜d）は、9問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - `symptom` の4問（1・3・5・8）は、原因を問題文に書きません。1 は「ルールは削られたメッセージにある」と書かない（40件で古いものを落とすこと、ルールが最初のユーザーメッセージにあることを見せる）。3 は「リストにないキーは返せない」と書かない。5 は「最新のセッションを続けている」の結果を書かない（選んでいるオプションの説明だけ）。8 は「既定のプロンプトが置き換わった」と書かない。
  - 4 は原因を問う問題（`root-cause`）です。正解は原因の説明で、直し方ではありません。
  - 6 は、アーキテクトの主張（自前のサンドボックスならデータはネットワークの中に残る）を評価する問題です。「self-hosted Managed Agents」（サービス全体を自前で動かすもの）には触れず、「自前のサンドボックス（self-hosted sandbox）」とだけ書きます（計画の `avoid`）。
  - Agent SDK の言語ごとのオプション名（`fork_session`、`continue: true`、`settingSources` など）や、Managed Agents のフィールド名・型の名前で正誤が決まらないようにします。選択肢では、振る舞いを言葉で書きます（差の方針 G-2.2-f・g）。
  - 8 の選択肢では、フラグの名前に「既定のプロンプトに足す」「置き換える」という説明を添えて、名前だけで正誤が決まらないようにします。

## 作業メモ（Codex が書く）
