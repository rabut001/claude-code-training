# codex-062：CCDV-F 2612 の問題を作る（b10：スキル 3.2 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b09（3.1）は7問とも合格しました。3.1-004 は、計画どおりでは正解が1つに決まらないと申し送ってくれたおかげで、計画を直せました。計画どおりに作れない問題があれば、今回も作らずに作業メモに書いてください。

b10 は、スキル 3.2（Claude Code Customization and Extension）の7問です。チームが繰り返す作業に合う拡張の仕組み（スキル、ルールのファイル、フック、サブエージェント、プラグイン）を選び、作り方と配り方を決める力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 例：1 の CLAUDE.md（毎回のセッションで要るなら正解）、4 のサブディレクトリの CLAUDE.md（支払いのコードが1つのディレクトリにあるなら正解）、6 の管理された設定（全員に要るなら正解）。
- **欠点を選択肢の文に書きません。** どれが誤りかは、問題文の事実（頻度、誰が始めるか、毎回必ずか、誰に配るか）で決まるようにします。
- 正解の選択肢にだけ根拠（「so that 〜」など）を付けません。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-3.2-001` | `plan/d3/ccdvf2612-og-3.2-001.json` | `ops-agent` | `usage-data` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccdvf2612-og-3.2-002` | `plan/d3/ccdvf2612-og-3.2-002.json` | `saas-feature` | `trace` | `symptom` | 2 | `most-effective` |
| 3 | `ccdvf2612-og-3.2-003` | `plan/d3/ccdvf2612-og-3.2-003.json` | `ci-automation` | `usage-data` | `symptom` | 2 | `most-effective` |
| 4 | `ccdvf2612-og-3.2-004` | `plan/d3/ccdvf2612-og-3.2-004.json` | `fintech-ops` | `config` | `tradeoff` | 2 | `best-approach` |
| 5 | `ccdvf2612-og-3.2-005` | `plan/d3/ccdvf2612-og-3.2-005.json` | `health-notes` | `requirement` | `direct` | 2 | `best-approach` |
| 6 | `ccdvf2612-og-3.2-006` | `plan/d3/ccdvf2612-og-3.2-006.json` | `knowledge-assistant` | `requirement` | `direct` | 2 | `best-approach` |
| 7 | `ccdvf2612-og-3.2-007` | `plan/d3/ccdvf2612-og-3.2-007.json` | `data-pipeline` | `config` | `knowledge` | 3 | `root-cause` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます（計画と、決まったばかりの差の方針 G-3.2-a が入っています）。
- 置き場所：`data/questions/ccdv-f-2612/d3/`。どれも1つ選ぶ問題で、`subdomain` は `3.2 Claude Code Customization and Extension` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/3.2.md`
- 正解の位置（a〜d）は、7問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **G-3.2-a（ユーザーが決定。CCAR-F の G-3.2-e と同じ）：** すべての問題をスキル（`.claude/skills/`、`~/.claude/skills/`）で書きます。`.claude/commands/` と `~/.claude/commands/` は、問題文にも選択肢にも出しません（解説で「古い形式でも動く」と触れるのはかまいません）。「コマンドかスキルか」で比べません。2 の正解は「開発者が `/release` と打って始め、Claude は自分では呼ばないスキル」と振る舞いで書きます。
  - 設定の項目名で正誤が決まらないようにします。振る舞いを先に書き、名前は括弧で添えるだけにします（2 の `disable-model-invocation`、5 の `allowed-tools` など）。
  - G-3.2-b：ルールのファイルは「`.claude/rules/` のルールのファイル」と書き、`paths` があるかどうかを書きます。権限のルールは「deny rules」と呼び、混同させません。
  - 3 と 7 のフックは、振る舞い（「ファイルを編集するたびに整形を動かす」「Bash のコマンドの前に動き、SELECT 以外の SQL を止める」）で書きます。イベント名、matcher、終了コードで正誤が決まらないようにします（それは 1.2 の範囲です）。
  - 5 の「フォークして動くスキル」の選択肢には、`agent` の項目、読み取り専用の組み込みのエージェント、`disallowed-tools` を書きません（書くと道具が制限され、正解にもなってしまいます）。
  - 6 では、マーケットプレイスの出典の種類、CLI のサブコマンド、版の番号で正誤が決まらないようにします（G-3.2-f）。
  - `symptom` の問題（2・3）と、`knowledge` の root-cause の問題（7）は、原因を問題文に書きません。
  - 攻撃者や埋め込まれた指示は問題文に入れません（7.2 の範囲です）。

## 作業メモ（Codex が書く）
