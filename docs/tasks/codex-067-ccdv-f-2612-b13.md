# codex-067：CCDV-F 2612 の問題を作る（b13：スキル 5.1 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b12（4.2）は9問とも合格しました。誤りの選択肢を退ける事実を問題文に足してくれたのは良い判断でした（002 のシステムの指示、007 の「新しい表記が出続ける」）。b13 は、スキル 5.1（Generation Mechanics and Model Options）の7問です。トークン、コンテキストウィンドウ、非決定性、adaptive thinking、effort についての理解をもとに、見えている振る舞い（使用量、`stop_reason`、待ち時間、実行ごとの違い）を予測・説明し、目的に合う設定を選ぶ力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実（使用量の数字、`stop_reason`、トレース、要件）で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- 誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-5.1-001` | `plan/d5/ccdvf2612-og-5.1-001.json` | `saas-feature` | `usage-data` | `symptom` | 3 | `most-effective` |
| 2 | `ccdvf2612-og-5.1-002` | `plan/d5/ccdvf2612-og-5.1-002.json` | `doc-review` | `trace` | `symptom` | 3 | `root-cause` |
| 3 | `ccdvf2612-og-5.1-003` | `plan/d5/ccdvf2612-og-5.1-003.json` | `fintech-ops` | `requirement` | `tradeoff` | 3 | `best-approach` |
| 4 | `ccdvf2612-og-5.1-004` | `plan/d5/ccdvf2612-og-5.1-004.json` | `knowledge-assistant` | `prompt` | `tradeoff` | 3 | `best-approach` |
| 5 | `ccdvf2612-og-5.1-005` | `plan/d5/ccdvf2612-og-5.1-005.json` | `coding-agent` | `config` | `knowledge` | 3 | `evaluate-proposal` |
| 6 | `ccdvf2612-og-5.1-006` | `plan/d5/ccdvf2612-og-5.1-006.json` | `ci-automation` | `code` | `direct` | 2 | `best-approach` |
| 7 | `ccdvf2612-og-5.1-007` | `plan/d5/ccdvf2612-og-5.1-007.json` | `ops-agent` | `error-log` | `direct` | 3 | `best-approach` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d5/`。どれも1つ選ぶ問題で、`subdomain` は `5.1 Generation Mechanics and Model Options` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/5.1.md`
- 正解の位置（a〜d）は、7問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **サンプリングの設定（`temperature`・`top_p`・`top_k`）は、正解にも誤りにも出しません**（G-5.1-a。ユーザーが 2026-12-13 に決定）。6 の非決定性も、「出力を同じにする設定」ではなく、確かめ方の問題にします。どの設定でも出力が同じになるとは書きません（G-5.1-b）。
  - **モデル名を書きません。** 答えが頼るモデルの振る舞い（thinking が既定で有効、thinking の文が返らない など）は、問題文に書きます（G-2.1-c、G-5.1-c・d）。ツールの強制の選択肢も作りません。
  - 「thinking をオフにする」や、手動の thinking の予算（`budget_tokens`）は選択肢にしません（G-5.1-c）。
  - 1・3 の thinking の表示（`display`）の選択肢は、「thinking の文はすでに返っていないのに課金されている」という問題文の事実で退けられるようにします。4 では表示の選択肢を使いません（待ち時間には効くため）。
  - 3 は、4つの選択肢をどれも「`max_tokens` と effort の両方をどうするか」の形にして、正解だけが2つの設定を書く形にしません。
  - 5 は、観察された数字（ツールの呼び出し回数の変化など）を出しません。4.2-005 と同じ切り口にしないためです。
  - 7 の数字（約30%、18,000トークン、60%）は問題文に書きます。30% を覚えていないと解けない形にしません（G-5.1-e）。圧縮や context editing の仕組み（6.1）は問いません。
  - 2 はストリーミングを出しません（試験ガイドのサンプル問題 Q1 と同じ切り口にしないため）。

## 作業メモ（Codex が書く）

