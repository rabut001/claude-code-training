# codex-073：CCDV-F 2612 の問題を作る（b19：スキル 6.4 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b19 は、スキル 6.4（Grounding and Source Citation）の6問です。渡した文書に基づいて答え、出典を示し、文書に答えがないときは「見つからない」と返すリクエストを組み立てる力と、文書の量・費用・更新の頻度から、文書を丸ごと渡すか関係する部分だけを検索して渡すかを決める力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- **問題文の数字どうしが合うかを確かめます。** 合わないときや、誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください（b14 の 5.2-007 で見送ってくれたのは正しい判断でした）。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-6.4-001` | `plan/d6/ccdvf2612-og-6.4-001.json` | `saas-feature` | `requirement` | `direct` | 2 | `best-approach` |
| 2 | `ccdvf2612-og-6.4-002` | `plan/d6/ccdvf2612-og-6.4-002.json` | `doc-review` | `eval-results` | `direct` | 3 | `best-approach` |
| 3 | `ccdvf2612-og-6.4-003` | `plan/d6/ccdvf2612-og-6.4-003.json` | `doc-review` | `error-log` | `knowledge` | 3 | `best-approach` |
| 4 | `ccdvf2612-og-6.4-004` | `plan/d6/ccdvf2612-og-6.4-004.json` | `ops-agent` | `code` | `symptom` | 3 | `root-cause` |
| 5 | `ccdvf2612-og-6.4-005` | `plan/d6/ccdvf2612-og-6.4-005.json` | `knowledge-assistant` | `usage-data` | `tradeoff` | 3 | `best-approach` |
| 6 | `ccdvf2612-og-6.4-006` | `plan/d6/ccdvf2612-og-6.4-006.json` | `ci-automation` | `code` | `symptom` | 3 | `most-effective` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d6/`。どれも1つ選ぶ問題で、`subdomain` は `6.4 Grounding and Source Citation` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/6.4.md`
- 正解の位置（a〜d）は、6問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 計画を 2026-12-13 に見直し、誤りの選択肢を退ける事実を問題文に足しました（2・3・4）。計画の `avoid` の最後の行に、どの事実でどの選択肢を退けるかを書いてあります。その事実を問題文から落とさないでください。
  - モデル名を書きません。答えが頼るモデルの振る舞いは問題文に書きます（G-2.1-c）。
  - **citations 機能は、正解にしてかまいません**（G-6.4-b。ユーザーが 2026-12-13 に決定）。ただし、位置の数え方（0 から数えるか）、location の種類の文字列、トークンの数え方、ストリーミングのイベント名で正誤が決まらないようにします。`search_result` ブロックと Agent ツールの `citations` は出しません。
  - 文書の量のしきい値を覚えていないと解けない形にしません。コーパスとウィンドウの大きさは問題文に書きます（G-6.4-d）。記事の「200,000トークン」は出しません。
  - 2 は、PDF がテキストの PDF であることを書きます（画像は引用できないため）。
  - 3 は、citations と structured outputs を一緒に使うと 400 になることを、問題文の事実として見せます（G-6.4-c。この組み合わせを問うのは 6.4 で1問だけです）。
  - 1 と 5 は対になる問題です（大きく毎時変わるコーパス → 検索、小さく安定した手引き → 丸ごと渡してキャッシュ）。

## 作業メモ（Codex が書く）

