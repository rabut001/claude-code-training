# codex-028：CCAR-F の問題を作る（b17：TS 3.6 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-027 が完了していること（`content/ccar-f-author` にいて、b16 の6問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-3.6-001` | `plan/d3/ccarf-og-3.6-001.json` | S5 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-3.6-002` | `plan/d3/ccarf-og-3.6-002.json` | S5 | `symptom` | 2 | `most-effective` |
| 3 | `ccarf-og-3.6-003` | `plan/d3/ccarf-og-3.6-003.json` | S5 | `direct` | 2 | `most-effective` |
| 4 | `ccarf-og-3.6-004` | `plan/d3/ccarf-og-3.6-004.json` | S5 | `tradeoff` | 3 | `best-approach` |
| 5 | `ccarf-og-3.6-005` | `plan/d3/ccarf-og-3.6-005.json` | S5 | `symptom` | 3 | `root-cause` |
| 6 | `ccarf-og-3.6-006` | `plan/d3/ccarf-og-3.6-006.json` | S5 | `knowledge` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d3/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s5.md`、`notes/ts/3.6.md`
- 分野3の方針は、ロードマップ（`docs/tasks/claude-001-ccar-f-roadmap.md`）の表「ガイドと現行ドキュメントの差への方針（分野3、本番）」と、`notes/ts/3.6.md` の「Guide vs current docs」にあります。分野3の最後のバッチです。
- このバッチで特に気をつけること：
  - **G-3.6-g（2026-12-09 にユーザーが確認）・G-3.1-i**：CLAUDE.md が決め手の問題（2・4・6）では、問題文に「CI がリポジトリのチェックアウトで `claude -p` を動かし、リポジトリの CLAUDE.md を読み込む」と書きます。`--bare`、`CLAUDE_CODE_SIMPLE`、`--setting-sources`、`--append-system-prompt`、`--system-prompt` は、問題文・選択肢・`note`・`explanation` のどこにも出しません。「CLAUDE.md しか方法がない」「`claude -p` は必ず CLAUDE.md を読む」とも書きません。
  - **公式サンプル Q10 を避けます。** 入力を待って止まるジョブ、`-p` を付けて直す切り口、`CLAUDE_HEADLESS`・標準入力のリダイレクト・`--batch` の選択肢、Q10 の言い回しは使いません。呼び出しはすべて `claude -p ...` と書き、どの問題でも実行が止まったり入力を待ったりしません。環境変数の名前は出しません。Q11・Q12 の場面（待ち時間の違う2つの仕事、14ファイルの PR、ファイルごとの確認）も使いません。
  - **構造化した出力（1、G-3.6-c・d）**：正解は `--output-format json` と `--json-schema` の両方を書きます。`structured_output` があるかの確認、`stream-json`、`format`、再試行の上限には触れません。解説は「スキーマに照らして確かめた出力」と書き、「毎回必ず返る」とは書きません。
  - **再レビュー（3、G-3.6-j）**：正解は前回の指摘を渡し、「新しいものか、まだ直っていないものだけ」を報告させます。「すでにコメントした PR を飛ばす」「前回のレビューのセッションを `--resume` で続ける」は、正解にも誤りにも出しません。解説は、この方法をドキュメントの記述として引きません。
  - **既存のテスト（4、G-3.6-k）**：「`-p` の実行ではファイルを読めない」とは書きません。権限の選択肢は出しません。
  - **セッションの分離（5、G-3.6-h・i）**：分離を扱うのはこの1問だけです。自己レビューの指示、拡張思考、生成の実行の中のレビュー用サブエージェント（4.6）は出しません。セッションは名前ではなく、JSON の出力から取った ID で書きます。原因を問題文に書きません。
  - **6 の架空のもの**は、計画どおり `.claude/review-criteria.md` を自動で読み込むという振る舞いだけです。`.claude/rules/` は、正解にも誤りにも出しません。
  - **3 と 4 は、問題文がなければいちばんよく見える選択肢が、問題文の事実で誤りになる問題です。** 3 の「投稿のスクリプトで同じ文面を除く」は、毎回言い回しが少し違うことで誤りになります。4 の「CLAUDE.md に基準を詳しく書く」は、CLAUDE.md がすでに基準を書いていて、提案されたテストもそれに従っていることで誤りになります。これらの事実を問題文から落とさないでください。4 の問いの文は中立にします。
  - 計画の `avoid` に "Sound in principle, wrong for this stem" と書いた選択肢は、問題文の事実で退けるものです。その事実を問題文に必ず残し、`note` は問題文のどの事実で退けるのかが分かるように書きます。
  - CI の仕組みは「CI システム」と一般的に書きます。GitHub Action の入力、Code Review、`mcp__github_inline_comment__...` は出しません。権限のフラグ、`--max-turns`、plan モード、スキル、フック、MCP の設定、Batches API も出しません。

## 作業メモ（Codex が書く）

