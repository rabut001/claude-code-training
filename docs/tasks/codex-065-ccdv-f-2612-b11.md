# codex-065：CCDV-F 2612 の問題を作る（b11：スキル 4.1 の9問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b10（3.2）は7問とも合格し、D3 が終わりました。b11 から D4（評価・テスト・デバッグ）に入ります。b11 は、スキル 4.1（Evaluation Design）の9問です。品質の目標を測る評価の作り方（基準、採点の方法、ケースの集め方、指標）を問います。

b09・b10 では、誤りの選択肢を問題文の事実で退けられないと申し送ってくれたおかげで、計画を直せました。今回の計画では、誤りの選択肢ごとに、それを退ける事実が `situation` にあるかを確かめてあります。それでも足りなければ、作らずに作業メモに書いてください。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部（件数、場所など）を、正解の選択肢にだけ並べません**（b10 の 3.2-004 は、正解だけが3つの場所を並べていたので、選択肢を見ただけで当たりました）。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-4.1-001` | `plan/d4/ccdvf2612-og-4.1-001.json` | `doc-review` | `requirement` | `direct` | 2 | `best-approach` |
| 2 | `ccdvf2612-og-4.1-002` | `plan/d4/ccdvf2612-og-4.1-002.json` | `support-chat` | `request` | `direct` | 2 | `evaluate-proposal` |
| 3 | `ccdvf2612-og-4.1-003` | `plan/d4/ccdvf2612-og-4.1-003.json` | `health-notes` | `eval-results` | `symptom` | 3 | `most-effective` |
| 4 | `ccdvf2612-og-4.1-004` | `plan/d4/ccdvf2612-og-4.1-004.json` | `saas-feature` | `trace` | `symptom` | 2 | `most-effective` |
| 5 | `ccdvf2612-og-4.1-005` | `plan/d4/ccdvf2612-og-4.1-005.json` | `support-chat` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 6 | `ccdvf2612-og-4.1-006` | `plan/d4/ccdvf2612-og-4.1-006.json` | `knowledge-assistant` | `usage-data` | `direct` | 2 | `best-approach` |
| 7 | `ccdvf2612-og-4.1-007` | `plan/d4/ccdvf2612-og-4.1-007.json` | `coding-agent` | `trace` | `symptom` | 2 | `root-cause` |
| 8 | `ccdvf2612-og-4.1-008` | `plan/d4/ccdvf2612-og-4.1-008.json` | `data-pipeline` | `eval-results` | `knowledge` | 2 | `best-approach` |
| 9 | `ccdvf2612-og-4.1-009` | `plan/d4/ccdvf2612-og-4.1-009.json` | `doc-review` | `requirement` | `tradeoff` | 3 | `best-approach` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d4/`（なければ作ります）。どれも1つ選ぶ問題で、`subdomain` は `4.1 Evaluation Design` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/4.1.md`
- 正解の位置（a〜d）は、9問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **CCDV-P のサンプル問題2と同じ切り口にしません。** 一対で比べる LLM の採点、答えの順番の偏り、「リリースの判定を止める」を、どの問題の決め手にもしません。
  - 指標は数えるもので書きます（「5回のうち1回でも通った課題の割合」「5回とも通った課題の割合」）。pass@k・pass^k などの名前は、書くとしても括弧で添えるだけです（G-4.1-e）。指標の式、統計の検定、一致率の名前や基準値を覚えていないと解けない問題にしません。数字は問題文に書いたものだけを使います（G-4.1-b・d）。
  - ROUGE・BLEU などの名前は使いません。1 の重なりの点数は言葉で書きます。
  - 「golden set」「saturated」という語そのもので正誤が決まらないようにします。事実（人が確かめた答えのあるケース、3か月ずっと100%）で書きます（G-4.1-a）。
  - `symptom` の問題（3・4・7）は、原因を問題文に書きません。
  - 4 と 6 は、評価をどう変えるかを問います。エージェントやプロンプトを直す問題にしません（それは 4.2・6.x の範囲です）。

## 作業メモ（Codex が書く）
