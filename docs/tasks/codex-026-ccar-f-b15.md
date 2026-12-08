# codex-026：CCAR-F の問題を作る（b15：TS 3.4 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-025 が完了していること（`content/ccar-f-author` にいて、b14 の6問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-3.4-001` | `plan/d3/ccarf-og-3.4-001.json` | S2 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-3.4-002` | `plan/d3/ccarf-og-3.4-002.json` | S2 | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarf-og-3.4-003` | `plan/d3/ccarf-og-3.4-003.json` | S2 | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarf-og-3.4-004` | `plan/d3/ccarf-og-3.4-004.json` | S2 | `direct` | 2 | `most-effective` |
| 5 | `ccarf-og-3.4-005` | `plan/d3/ccarf-og-3.4-005.json` | S4 | `symptom` | 2 | `root-cause` |
| 6 | `ccarf-og-3.4-006` | `plan/d3/ccarf-og-3.4-006.json` | S4 | `knowledge` | 2 | `best-approach` |

- 置き場所：`data/questions/ccar-f/d3/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s2.md`・`s4.md`、`notes/ts/3.4.md`
- 分野3の方針は、ロードマップ（`docs/tasks/claude-001-ccar-f-roadmap.md`）の表「ガイドと現行ドキュメントの差への方針（分野3、本番）」と、`notes/ts/3.4.md` の「Guide vs current docs」にあります。3.4 の差は、どれも書き方の決まりで足ります（ユーザーの決定は要りません）。
- このバッチで特に気をつけること：
  - **plan モードの書き方（G-3.4-c・d・f）**：「plan モードに切り替える（switch to plan mode）」「直接変更する（make the change directly / work directly）」と書きます。plan モードは「Claude が調べて計画を示し、計画が承認されるまでファイルを編集しない」と書き、「読み取り専用」「コマンドを実行できない」「何も変わらないことを保証する」「安全」とは書きません。キー操作（`Shift+Tab` など）や、「direct execution モード」という名前の設定は出しません。
  - **あとから plan モードに入れないとは書きません（G-3.4-e）。** 直接始める選択肢が誤りになる理由は、いつも問題文に書いた事実（やり方が決まっていない、など）です。
  - **Explore サブエージェントは 4 だけ（G-3.4-h・i・j）。** 「自分の文脈で調べて読み、要約を返す」と書きます。4 には plan モードの選択肢を出さず、plan モードが Explore を使うとはどこにも書きません。Plan サブエージェントは出しません。Explore を「読み取り専用」「コマンドを実行できない」とは書かず、「ファイルを編集する道具を持たない」と書きます。症状は「遅くなる」「前の報告とずれる」で、文脈があふれる・トークン数は書きません。
  - **6 は Agent SDK の問題（G-3.4-m）。** 承認は「アプリが扱う」とだけ書き、計画がどう技術者に届くか、`can_use_tool`、`ExitPlanMode`、plan モードで編集しようとしたときの動きには触れません。「plan モードでは編集がブロックされる」とも書きません。
  - `/batch`、`/compact`、スクラッチパッド、セッションの fork、fork したスキル、`-p` や CI の場面は出しません。
  - **公式サンプル Q5 を避けます。** モノリスからマイクロサービスへの分割、「サービスの境界とモジュールの依存」という言い回し、Q5 の選択肢の組（plan モード／少しずつ直接／詳しい指示を最初に書いて直接／意外な複雑さが出たら切り替える）、問いの文 "Which approach should you take?" は使いません。
  - **2 は、問題文がなければいちばんよく見える選択肢（支払いのコードだから plan モードで慎重に）が、問題文の事実で誤りになる問題です。** はっきりしたスタックトレース、15行の関数が1つ、呼び出し元が1つ、ファイルの中の決まり、プルリクエストでのレビュー、のどれも問題文から落とさないでください。問いの文は中立にします。
  - 計画の `avoid` に "Sound in principle, wrong for this stem" と書いた選択肢は、問題文の事実で退けるものです。その事実を問題文に必ず残し、選択肢の `note` は、問題文のどの事実で退けるのかが分かるように書きます。
  - `tradeoff` の 2・3 は、問いの文を中立にします（計画の `situation` にある問いの文を使う）。
  - 5 は原因を問題文に書きません。

## 作業メモ（Codex が書く）

