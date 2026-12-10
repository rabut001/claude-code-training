# codex-043：CCAR-F の問題を作る（b27：TS 5.4 の5問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-042 が完了していること（`content/ccar-f-author` にいて、5.3-001〜004 がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-5.4-001` | `plan/d5/ccarf-og-5.4-001.json` | S2 | `symptom` | 2 | `most-effective` |
| 2 | `ccarf-og-5.4-002` | `plan/d5/ccarf-og-5.4-002.json` | S2 | `knowledge` | 2 | `most-effective` |
| 3 | `ccarf-og-5.4-003` | `plan/d5/ccarf-og-5.4-003.json` | S2 | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarf-og-5.4-004` | `plan/d5/ccarf-og-5.4-004.json` | S3 | `direct` | 2 | `most-effective` |
| 5 | `ccarf-og-5.4-005` | `plan/d5/ccarf-og-5.4-005.json` | S3 | `symptom` | 3 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d5/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s2.md`、`notes/scenarios/s3.md`、`notes/ts/5.4.md`（新しい）、`notes/ts/3.4.md`、`notes/ts/5.3.md`
- 方針は、ロードマップ（`docs/tasks/claude-001-ccar-f-roadmap.md`）の表「ガイドと現行ドキュメントの差への方針」（分野1・3・5、本番）と、`notes/ts/5.4.md` の「Guide vs current docs」にあります。
- このバッチで特に気をつけること：
  - **問題文の書き方**：問題文はふつうの英語の文で書き、約90語に収めます。スラッシュ、動詞のかわりのコロン、「versus」、記号で詰めません。入りきらないときは、計画の `situation` に挙げた事実ではなく、背景の説明を短くします。選択肢も、長すぎるもの（4 の正解など）は意味を保って短くし、ほかの選択肢と長さをそろえます。
  - **S2 の書き方（5.4）**：メモはふつうのファイルです。auto memory・CLAUDE.md・サブエージェントの `memory` は出しません。サブエージェントは「サブエージェント」とだけ書き、Explore・fork・`/subtask` は出しません。`/context`・`/rewind`・`/autocompact`・`/btw`、より大きいウィンドウやモデル、「コンテキストがあふれた」は出しません。解説で「サブエージェントはコンテキストを使い切らないためにある」とは書きません。
  - **S3 の書き方（5.4）**：止まるのは研究を動かすプロセス（ホストの再起動やデプロイ）で、サブエージェントやツールの失敗ではありません。SDK のセッションの再開・`continue_conversation`・`resume`・`SessionStore`・サブエージェントの再開・fork・ファイルのチェックポイント・外部の保存場所への参照は、正解にも誤りにも出しません。
  - **公式サンプル**：Q5（モノリスの分割と plan mode）、Q12 の「大きいコンテキストウィンドウ」の言い回し、Q8（タイムアウト）、Q7・Q9 の場面は使いません。
  - **2**：`/prune` は実在しないコマンドの誤りとして使います（[S12] にないことを確かめ済み）。`/clear`・`/memory` の `note` は、[S12] に書かれた働きで退けます。
  - **問題文の事実で退ける誤り**：1（質問どうしが前の答えに積み上がっている）、3（数百のファイル、設計に要るのはパッケージごとのテストの一覧だけ、設計の会話には決定済みの2つと未解決の問いがある）、4（再起動は実行の途中で起き、終わったタスクも全部やり直しになる）、5（調べ直した情報源、調査で決着済みの問いを未解決と報告、手がかりの見落とし、小分野の選び方は正しい）。これらの事実を問題文から落とさず、`note` には、問題文のどの事実で退けるのかが分かるように書きます。
  - **問題文がなければいちばんよく見える選択肢が、問題文の事実で誤りになる問題**：1 の「質問ごとに新しいセッションにする」、3 の「メインの会話で調べる」。

## 作業メモ（Codex が書く）

