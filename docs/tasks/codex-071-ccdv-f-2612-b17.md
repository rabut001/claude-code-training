# codex-071：CCDV-F 2612 の問題を作る（b17：6.1-005 の作り直しと、スキル 6.2 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b17 は、最初に b16 で見送った 6.1-005 を作り直し、そのあとスキル 6.2（Prompt Revision）の7問です。回帰評価で見つかった、意図した出力と実際の出力の差を、指示の明確さ、system と user の置き場所、例の数、出力の制約、入力の区切りでプロンプトを直して埋め、埋めたままにする力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- **問題文の数字どうしが合うかを確かめます。** 合わないときや、誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください（b14 の 5.2-007 で見送ってくれたのは正しい判断でした）。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 0 | `ccdvf2612-og-6.1-005` | `plan/d6/ccdvf2612-og-6.1-005.json` | `saas-feature` | `usage-data` | `knowledge` | 3 | `root-cause` |
| 1 | `ccdvf2612-og-6.2-001` | `plan/d6/ccdvf2612-og-6.2-001.json` | `saas-feature` | `prompt` | `direct` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-6.2-002` | `plan/d6/ccdvf2612-og-6.2-002.json` | `doc-review` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccdvf2612-og-6.2-003` | `plan/d6/ccdvf2612-og-6.2-003.json` | `ci-automation` | `eval-results` | `symptom` | 2 | `most-effective` |
| 4 | `ccdvf2612-og-6.2-004` | `plan/d6/ccdvf2612-og-6.2-004.json` | `knowledge-assistant` | `request` | `symptom` | 3 | `root-cause` |
| 5 | `ccdvf2612-og-6.2-005` | `plan/d6/ccdvf2612-og-6.2-005.json` | `health-notes` | `code` | `direct` | 3 | `best-approach` |
| 6 | `ccdvf2612-og-6.2-006` | `plan/d6/ccdvf2612-og-6.2-006.json` | `support-chat` | `prompt` | `tradeoff` | 3 | `best-approach` |
| 7 | `ccdvf2612-og-6.2-007` | `plan/d6/ccdvf2612-og-6.2-007.json` | `fintech-ops` | `eval-results` | `direct` | 2 | `best-approach` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d6/`。どれも1つ選ぶ問題で、`subdomain` は `6.2 Prompt Revision` です（`plan/targets.json` の名前）。6.1-005 だけは `6.1 Context Management for Long-Running Sessions` です。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/6.2.md`
- 正解の位置（a〜d）は、6.2 の7問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 6.1-005 は計画を直しました（b16 の作業メモの指摘のとおり）。選択肢はどれも「原因と、それに合う変更」で、誤りの3つは別の問題文なら正しい診断です。キャッシュの有効期間や、キャッシュできる最小の長さの数字は書きません（問題文の事実で退けます）。
  - モデル名を書きません。答えが頼るモデルの振る舞いは問題文に書きます（G-2.1-c）。
  - **どの選択肢も、プロンプトの直し方か、直したことの確かめ方にします。** サンプリングの設定（G-5.1-a）と prefill（G-2.1-d）は出しません。例の数で正誤を決めず、「system の方が強く守られる」とは書きません（G-6.2-a・b）。
  - コードが読む出力の形は 6.3、攻撃は 7.1 です（G-6.2-c・d）。4・6 の入力は、攻撃ではないこと（社内の文書、古い書き出しツールの名残）を問題文に書きます。
  - 4 で「最大30%」の数字は出しません。
  - 5 の検索結果は信頼できる社内の索引からのもので、これは注入対策ではなく、指示の置き場所の問題です。

## 作業メモ（Codex が書く）

