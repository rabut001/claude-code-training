# codex-027：CCAR-F の問題を作る（b16：TS 3.5 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-026 が完了していること（`content/ccar-f-author` にいて、b15 の6問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-3.5-001` | `plan/d3/ccarf-og-3.5-001.json` | S2 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-3.5-002` | `plan/d3/ccarf-og-3.5-002.json` | S2 | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarf-og-3.5-003` | `plan/d3/ccarf-og-3.5-003.json` | S2 | `direct` | 2 | `first-step` |
| 4 | `ccarf-og-3.5-004` | `plan/d3/ccarf-og-3.5-004.json` | S2 | `tradeoff` | 3 | `best-approach` |
| 5 | `ccarf-og-3.5-005` | `plan/d3/ccarf-og-3.5-005.json` | S4 | `symptom` | 2 | `most-effective` |
| 6 | `ccarf-og-3.5-006` | `plan/d3/ccarf-og-3.5-006.json` | S4 | `knowledge` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d3/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s2.md`・`s4.md`、`notes/ts/3.5.md`
- 分野3の方針は、ロードマップ（`docs/tasks/claude-001-ccar-f-roadmap.md`）の表「ガイドと現行ドキュメントの差への方針（分野3、本番）」と、`notes/ts/3.5.md` の「Guide vs current docs」にあります。3.5 の差は、どれも書き方の決まりで足ります。
- このバッチで特に気をつけること：
  - **S4 の場面（2026-12-09 にユーザーが決定）**：5・6 は「技術者がツールのリポジトリで Claude Code を対話的に使う」場面です。Agent SDK の設定や、ツール自身が質問したり自分の出力を直したりする場面にはしません。
  - **出さないもの（G-3.5-d・f・h）**：`/goal`、`Stop` フック、`/verify`、`/code-review`、`/clear`、`/rewind`、`Esc`、`/compact`、新しいセッション、`AskUserQuestion` という名前、`SPEC.md` などの仕様ファイル。正解にも誤りにも出しません。直しに何回失敗したかを数える問題文にもしません。plan モード（3.4）、`-p` や CI（3.6）、本番のプロンプトや自動の再試行（分野4）も出しません。
  - **例の数（G-3.5-b）**：正解は「いくつかの（a few）」例と書きます。数で正誤が決まる選択肢は作らず、「3〜5個」とは書きません。1 の誤りの選択肢の「3組の例」は、中身（すでに一致している普通の番号だけ）で誤りになるもので、`note` も数ではなく中身を理由にします。「few-shot」「XML タグ」とは書きません。
  - **テスト（G-3.5-c）**：「Claude がテストを実行する」か「開発者が結果を貼る」かで正誤を決めません。Claude がテストを実行できないとは書きません。
  - **質問（G-3.5-i）**：6 の「Claude が分からなければ自分で聞くだろう」という誤りの選択肢は、「必ず聞くとは限らない」を理由にします。「Claude は自分からは質問しない」とは書きません。6 の架空の名前は、計画どおり `/interview` と `askBeforeImplementing` だけです。
  - **まとめて渡すか、1つずつか（G-3.5-g）**：4 では「1つの詳しいメッセージで（in one detailed message）」「1つずつ（one at a time）」と書き、「並行して（in parallel）」とは書きません。解説で、この決まりをドキュメントの記述として引きません。
  - **2 と 4 は、問題文がなければいちばんよく見える選択肢が、問題文の事実で誤りになる問題です。** 2 の「先にインタビューする」は、規則がすべて書かれて確定していることで誤りになります。4 の「1つずつ直して確かめる」は、直しどうしが影響し合うことで誤りになります。計画の `situation` にあるこれらの事実を、問題文から落とさないでください。問いの文は中立にします。
  - 計画の `avoid` に "Sound in principle, wrong for this stem" と書いた選択肢は、問題文の事実で退けるものです。その事実を問題文に必ず残し、`note` は問題文のどの事実で退けるのかが分かるように書きます。
  - 3 の誤りの選択肢「長いプロンプトに思いつく要件をすべて書く」は、公式サンプル Q5 の "comprehensive upfront instructions" の言い回しにしません。
  - 5 は、Claude がコメントの扱いを変えた理由を問題文に書きません。

## 作業メモ（Codex が書く）

