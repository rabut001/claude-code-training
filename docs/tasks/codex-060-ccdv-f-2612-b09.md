# codex-060：CCDV-F 2612 の問題を作る（b09：スキル 3.1 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

D1 の31問はすべて合格しました。b09 から D3（Claude Code）に入ります。b09 は、スキル 3.1（Claude Code Operation）の7問です。使う場所（surface）、設定の届き方、セッションの操作、ヘッドレスの出力、権限のルールとモードを問います。

b08 で、誤りの選択肢を「別の問題文なら正解になる直し方」にし、欠点を選択肢の文に書かないようにしたところ、選択肢だけを見たときの確信度が下がりました。b09 でも同じようにしてください（`docs/ccdv-f-2612/plan/README.md`）。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 例：1 の Remote Control（手元の機械にしかないファイルがあるなら正解）、4 の巻き戻し（Claude のファイルの道具だけで変更するなら正解）、7 の bypassPermissions（隔離されたコンテナの中なら正解）。
- **欠点を選択肢の文に書きません。** 「〜なので使えない」「〜は閉じられるのに」のような言い方をせず、正解と同じ程度にもっともらしく書きます。どれが誤りかは、問題文の事実で決まるようにします（1 はノートPCを閉じること・手元にしかないものがないこと、2 は開発者が外せてはいけないこと、4 はシェルで移行のスクリプトを動かすこと、7 は自分のノートPCでコンテナがないこと）。
- 正解の選択肢にだけ根拠（「so that 〜」など）を付けません。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-3.1-001` | `plan/d3/ccdvf2612-og-3.1-001.json` | `saas-feature` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccdvf2612-og-3.1-002` | `plan/d3/ccdvf2612-og-3.1-002.json` | `fintech-ops` | `config` | `symptom` | 2 | `most-effective` |
| 3 | `ccdvf2612-og-3.1-003` | `plan/d3/ccdvf2612-og-3.1-003.json` | `coding-agent` | `trace` | `symptom` | 1 | `most-effective` |
| 4 | `ccdvf2612-og-3.1-004` | `plan/d3/ccdvf2612-og-3.1-004.json` | `data-pipeline` | `requirement` | `direct` | 2 | `best-approach` |
| 5 | `ccdvf2612-og-3.1-005` | `plan/d3/ccdvf2612-og-3.1-005.json` | `ops-agent` | `code` | `direct` | 2 | `best-approach` |
| 6 | `ccdvf2612-og-3.1-006` | `plan/d3/ccdvf2612-og-3.1-006.json` | `health-notes` | `config` | `knowledge` | 2 | `root-cause` |
| 7 | `ccdvf2612-og-3.1-007` | `plan/d3/ccdvf2612-og-3.1-007.json` | `doc-review` | `usage-data` | `tradeoff` | 2 | `best-approach` |

- 置き場所：`data/questions/ccdv-f-2612/d3/`。どれも1つ選ぶ問題で、`subdomain` は `3.1 Claude Code Operation` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/3.1.md`
- 正解の位置（a〜d）は、7問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 権限モードは振る舞いで書きます。7 の問題文では、セッションのモードを「Manual mode (config value `default`)」と書きます。新しいセッションがどのモードで始まるかは書きません（差の方針 G-3.1-b、ユーザーが決定）。
  - コマンドやフラグの名前で正誤が決まらないようにします。「会話をクリアする」「会話を分岐する」のように振る舞いで書き、名前は添えるだけにします（G-3.1-d・f）。
  - 5 の「ストリーミング」は、`-p` の実行を `stream-json` で出力することです。選択肢どうしの違いを、フラグの組み合わせだけにしません（G-3.1-e）。
  - 2 は、管理された設定がどの使う場所に届くかを問います。攻撃者は問題文に入れません（それは 7.2 の範囲です）。
  - 6 は、二つの設定ファイルのルールを問題文に示し、ルールが評価される順番で答えが決まるようにします。ファイル名を覚えているかどうかで決まらないようにします。
  - `symptom` の問題（2・3）は、原因を問題文に書きません。

## 作業メモ（Codex が書く）
