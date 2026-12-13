# codex-069：CCDV-F 2612 の問題を作る（b15：スキル 5.3 の8問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b15 は、スキル 5.3（Cost Diagnosis and Optimization）の8問です。使用量や費用のデータから費用を大きくしている要因を見つけ、それに効く最適化（prompt caching のブレークポイントの置き方、Message Batches、トークンの上限）を選び、効果を見積もる力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- 誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-5.3-001` | `plan/d5/ccdvf2612-og-5.3-001.json` | `saas-feature` | `code` | `symptom` | 3 | `root-cause` |
| 2 | `ccdvf2612-og-5.3-002` | `plan/d5/ccdvf2612-og-5.3-002.json` | `support-chat` | `usage-data` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccdvf2612-og-5.3-003` | `plan/d5/ccdvf2612-og-5.3-003.json` | `knowledge-assistant` | `request` | `direct` | 3 | `best-approach` |
| 4 | `ccdvf2612-og-5.3-004` | `plan/d5/ccdvf2612-og-5.3-004.json` | `health-notes` | `code` | `symptom` | 3 | `most-effective` |
| 5 | `ccdvf2612-og-5.3-005` | `plan/d5/ccdvf2612-og-5.3-005.json` | `doc-review` | `usage-data` | `direct` | 3 | `best-approach` |
| 6 | `ccdvf2612-og-5.3-006` | `plan/d5/ccdvf2612-og-5.3-006.json` | `data-pipeline` | `request` | `direct` | 3 | `best-approach` |
| 7 | `ccdvf2612-og-5.3-007` | `plan/d5/ccdvf2612-og-5.3-007.json` | `fintech-ops` | `code` | `knowledge` | 3 | `root-cause` |
| 8 | `ccdvf2612-og-5.3-008` | `plan/d5/ccdvf2612-og-5.3-008.json` | `coding-agent` | `usage-data` | `symptom` | 3 | `most-effective` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d5/`。どれも1つ選ぶ問題で、`subdomain` は `5.3 Cost Diagnosis and Optimization` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/5.3.md`
- 正解の位置（a〜d）は、8問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **答えに要る料金の倍率、キャッシュの有効期間、トークン数は、すべて問題文に書きます**（G-5.3-b・d）。モデルの名前や、覚えていないと解けない既定値に頼りません。
  - 選択肢は、ブレークポイントを「どこに置くか」で書きます。「layered」「rolling」などの名前だけの選択肢にしません（G-5.3-a）。
  - 試験ガイドのサンプル問題 Q2（静的なシステムプロンプトとツール、顧客ごとの文書、質問、質問のあとに1つのブレークポイント）と同じ構成にせず、「有効期間を延ばす／小さい階層にする／プロンプトを短くする」の3つを組で使いません。
  - 5 の計算は、問題文の数字だけで解けるようにします（1回の書き込み＋11回の読み込み ≒ 211,500 と、12回の全量 1,080,000 → 約80%減）。4つの選択肢は、どれも「何をするか」と「入力の費用への効果」を同じ形で書きます。
  - 6 は、キャッシュの的中率の範囲や、事前に温める手順で正誤が決まらないようにします（G-5.3-f）。
  - 8 では、メッセージごとの effort や、会話の途中に足すシステムのメッセージを選択肢にしません（G-5.3-e）。どのモデルでツールやシステムのキャッシュまで無効になるかも書きません。
  - サンプリングの設定の選択肢は作りません（G-5.1-a）。

## 作業メモ（Codex が書く）

