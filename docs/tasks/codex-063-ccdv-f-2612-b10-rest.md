# codex-063：CCDV-F 2612 の問題を作る（b10 の残り：3.2-003・3.2-005）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

codex-062 では、3.2-003 と 3.2-005 の作問を見送りました。「全員が個人の設定に同じものを置く」という誤りの選択肢を、問題文の事実で退けられないという申し送りでした。そのとおりなので、計画を直しました（`app/ccdv-f-2612-batches` の最新）。

- 003：「来週2人が加わる。リポジトリを clone した人なら誰にでも、一人ひとりが設定しなくても整形のルールが効くようにしたい」を足しました。
- 005：「四半期ごとに新しい人が当番に加わる。clone した人なら誰でも、一人ひとりが設定しなくても監査を動かせるようにしたい」を足しました。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-3.2-003` | `plan/d3/ccdvf2612-og-3.2-003.json` | `ci-automation` | `usage-data` | `symptom` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-3.2-005` | `plan/d3/ccdvf2612-og-3.2-005.json` | `health-notes` | `requirement` | `direct` | 2 | `best-approach` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d3/`。`subdomain` は `3.2 Claude Code Customization and Extension` です。
- codex-062 の「このバッチで特に気をつけること」をそのまま守ります。特に次の点です。
  - G-3.2-a：`.claude/commands/` を出さず、コマンドとスキルを比べない。
  - 設定の項目名は振る舞いのあとに括弧で添える。
  - 3 のフックは振る舞いで書く。
  - 5 の「フォークして動くスキル」の選択肢に、`agent`、読み取り専用の組み込みのエージェント、`disallowed-tools` を書かない。
  - 003 は原因を問題文に書かない。
- 個人の設定の選択肢は、欠点を選択肢の文に書きません。退けるのは、問題文に足した事実です。
- 正解の位置は、b10 の5問（a 2・b 1・c 1・d 1）を見て偏らないように選びます。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）
