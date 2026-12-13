# codex-072：CCDV-F 2612 の問題を作る（b18：スキル 6.3 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b18 は、スキル 6.3（Structured Output and Defensive Parsing）の7問です。structured outputs と strict なスキーマの検証、応答の検証、自由文の出力の防御的な解析で、後ろのコードを不正な出力や想定外の出力から守る力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- **問題文の数字どうしが合うかを確かめます。** 合わないときや、誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください（b14 の 5.2-007 で見送ってくれたのは正しい判断でした）。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-6.3-001` | `plan/d6/ccdvf2612-og-6.3-001.json` | `support-chat` | `error-log` | `symptom` | 3 | `root-cause` |
| 2 | `ccdvf2612-og-6.3-002` | `plan/d6/ccdvf2612-og-6.3-002.json` | `data-pipeline` | `code` | `direct` | 3 | `best-approach` |
| 3 | `ccdvf2612-og-6.3-003` | `plan/d6/ccdvf2612-og-6.3-003.json` | `health-notes` | `error-log` | `symptom` | 3 | `most-effective` |
| 4 | `ccdvf2612-og-6.3-004` | `plan/d6/ccdvf2612-og-6.3-004.json` | `fintech-ops` | `code` | `direct` | 3 | `best-approach` |
| 5 | `ccdvf2612-og-6.3-005` | `plan/d6/ccdvf2612-og-6.3-005.json` | `coding-agent` | `trace` | `symptom` | 2 | `root-cause` |
| 6 | `ccdvf2612-og-6.3-006` | `plan/d6/ccdvf2612-og-6.3-006.json` | `ops-agent` | `code` | `tradeoff` | 3 | `best-approach` |
| 7 | `ccdvf2612-og-6.3-007` | `plan/d6/ccdvf2612-og-6.3-007.json` | `saas-feature` | `tool-def` | `tradeoff` | 3 | `best-approach` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d6/`。どれも1つ選ぶ問題で、`subdomain` は `6.3 Structured Output and Defensive Parsing` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/6.3.md`
- 正解の位置（a〜d）は、7問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 計画を 2026-12-13 に見直し、誤りの選択肢を退ける事実を問題文に足しました（2・3・4・6・7）。計画の `avoid` の最後の行に、どの事実でどの選択肢を退けるかを書いてあります。その事実を問題文から落とさないでください。
  - モデル名を書きません。答えが頼るモデルの振る舞いは問題文に書きます（G-2.1-c）。
  - **`output_config.format` と strict tool use は、正解にしてかまいません**（G-6.3-a。ユーザーが 2026-12-13 に決定）。ただし「何が結果を保証するか」とは問いません。
  - SDK のヘルパーの名前、古いパラメタ、バージョンを覚えていないと解けない形にしません（G-6.3-g）。2 は、ヘルパーが何をするかを問題文に書き、名前や言語は書きません。
  - 3 は、拒否のカテゴリや分類器のあるモデルを書きません（G-4.2-e）。5 は「thinking をオフにする」を選択肢にしません（G-5.1-c）。
  - 6 は、structured outputs が使えない理由を問題文に書きます（防御的な解析は、そのときだけ正解です。G-6.3-e）。プラットフォームの名前は書きません。
  - ツールの強制（G-2.1-e）とサンプリングの設定（G-5.1-a）の選択肢は作りません。

## 作業メモ（Codex が書く）

