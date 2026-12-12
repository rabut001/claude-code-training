# codex-057：CCDV-F 2612 の問題を作る（b06：スキル 1.2 の11問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b06 は、スキル 1.2（Agent Implementation and Control）の11問です。フック、権限、手書きのループ、サブエージェントの定義を、正しく組み立てられるかを問います。

b05 と同じく、次の2つに気をつけてください（`docs/ccdv-f-2612/plan/README.md`）。

- **原則として正しく聞こえる選択肢を、問題文の事実で誤りにする。** b06 では次の形です。どれも、問題文の事実がなければ正解に見えるように、正解と同じ程度にもっともらしく書きます。その事実は、問題文ではっきり書きます。
  - 2：「Bash を外す」は穴をふさぐが、Bash はほかの作業に必要（問題文に書く）。
  - 4：「ツールの呼び出しごとに承認を求めるモード」は書き込みを止められるが、無人で動かす要件がある（問題文に書く）。
  - 9：「範囲を絞った決定的なフック」は、強制の原則どおりに見えるが、要件はチームの好みにすぎない（問題文に書く）。
- **正解の選択肢にだけ根拠を書かない。** 「so that 〜」「because 〜」を付けるなら、誤りの選択肢にも同じ程度に付けます。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-1.2-001` | `plan/d1/ccdvf2612-og-1.2-001.json` | `coding-agent` | `trace` | `symptom` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-1.2-002` | `plan/d1/ccdvf2612-og-1.2-002.json` | `doc-review` | `config` | `symptom` | 2 | `most-effective` |
| 3 | `ccdvf2612-og-1.2-003` | `plan/d1/ccdvf2612-og-1.2-003.json` | `fintech-ops` | `usage-data` | `symptom` | 2 | `most-effective` |
| 4 | `ccdvf2612-og-1.2-004` | `plan/d1/ccdvf2612-og-1.2-004.json` | `data-pipeline` | `config` | `direct` | 2 | `best-approach` |
| 5 | `ccdvf2612-og-1.2-005` | `plan/d1/ccdvf2612-og-1.2-005.json` | `ops-agent` | `code` | `symptom` | 3 | `most-effective` |
| 6 | `ccdvf2612-og-1.2-006` | `plan/d1/ccdvf2612-og-1.2-006.json` | `saas-feature` | `code` | `direct` | 2 | `best-approach` |
| 7 | `ccdvf2612-og-1.2-007` | `plan/d1/ccdvf2612-og-1.2-007.json` | `ci-automation` | `code` | `symptom` | 2 | `most-effective` |
| 8 | `ccdvf2612-og-1.2-008` | `plan/d1/ccdvf2612-og-1.2-008.json` | `health-notes` | `config` | `direct` | 2 | `best-approach` |
| 9 | `ccdvf2612-og-1.2-009` | `plan/d1/ccdvf2612-og-1.2-009.json` | `coding-agent` | `request` | `direct` | 2 | `best-approach` |
| 10 | `ccdvf2612-og-1.2-010` | `plan/d1/ccdvf2612-og-1.2-010.json` | `knowledge-assistant` | `code` | `knowledge` | 2 | `root-cause` |
| 11 | `ccdvf2612-og-1.2-011` | `plan/d1/ccdvf2612-og-1.2-011.json` | `fintech-ops` | `config` | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccdv-f-2612/d1/`。どれも1つ選ぶ問題で、`subdomain` は `1.2 Agent SDK Construction and Hooks` です（作問時に Codex が `plan/targets.json` の名前に合わせた）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/1.2.md`
- 正解の位置（a〜d）は、11問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - フックのイベントは、「ツールの呼び出しの前」「成功したあと」「失敗したあと」「エージェントが終わろうとするとき」のように、いつ動くかを言葉で書きます。イベント名を添えてもかまいませんが、名前を覚えているかどうかで正誤が決まらないようにします（差の方針 G-1.2-b・c）。
  - 権限のモードも、「すべてのツールを確認なしで承認するモード」のように振る舞いで書きます（G-1.2-f）。
  - シェルのフックの終了コードの番号、Stop フックを何回まで繰り返せるかの数は書きません（G-1.2-d・e）。
  - パスで絞り込むマッチャーのような、ドキュメントにない機能は、誤りの選択肢にも使いません（作問ガイドの「3-2」）。
  - 攻撃者や、文書に仕込まれた指示は、問題文に入れません（それは 7.1・7.2 の範囲です）。
  - 10 の `error_max_turns` などのサブタイプの文字列は、問題文のログとして示します。選択肢では、文字列を覚えているかどうかで正誤が決まらないようにします（G-1.2-g）。
  - 6 の「Agent SDK に作り直す」選択肢では、SDK の監査の機能のような、ドキュメントにない機能を書きません。大げさな作り直しとして誤りにします。
  - `symptom` の問題（1・2・3・5・7・11）は、原因を問題文に書きません。

## 作業メモ（Codex が書く）
