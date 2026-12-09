# codex-022：CCAR-F の問題を作る（b11：TS 2.5 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-021 が完了していること（`content/ccar-f-author` にいて、b10 の6問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-2.5-001` | `plan/d2/ccarf-og-2.5-001.json` | S4 | `symptom` | 3 | `root-cause` |
| 2 | `ccarf-og-2.5-002` | `plan/d2/ccarf-og-2.5-002.json` | S4 | `direct` | 2 | `most-effective` |
| 3 | `ccarf-og-2.5-003` | `plan/d2/ccarf-og-2.5-003.json` | S4 | `knowledge` | 2 | `evaluate-proposal` |
| 4 | `ccarf-og-2.5-004` | `plan/d2/ccarf-og-2.5-004.json` | S4 | `tradeoff` | 3 | `best-approach` |
| 5 | `ccarf-og-2.5-005` | `plan/d2/ccarf-og-2.5-005.json` | S4 | `tradeoff` | 2 | `best-approach` |
| 6 | `ccarf-og-2.5-006` | `plan/d2/ccarf-og-2.5-006.json` | S4 | `direct` | 2 | `first-step` |

- 置き場所：`data/questions/ccar-f/d2/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s4.md`、`notes/ts/2.5.md`
- このバッチで特に気をつけること：
  - **G-2.5-a の方針（2026-12-08 に決定）**：どの問題文にも「エージェントのツールは Read、Write、Edit、Bash、Grep、Glob」と書き、どうやって使えるようにしたかは書きません。既定のツール、OS、`--tools`、`allowedTools` は、問題文にも選択肢にも出しません。Grep・Glob ツールと、Bash で動かす `grep`・`find` の違いで正誤が決まる選択肢は作りません。解説で「Grep と Glob はいつでもある」とも書きません。
  - **G-2.5-d の方針（2026-12-08 に決定）**：4 だけがこの切り口です。正解は「ファイル全体を Read してから Write」で、問題文に「周りの行ごと同じ文面が繰り返され、変えるのはその一部だけ」を書きます。「`old_string` に周りの文脈を足す」は、正解にも誤りにも出しません。`replace_all` は誤りの選択肢としてだけ使います。`sed -i` などの Bash での書き換えは出しません。4 の「キーを足して一意にする」選択肢は、計画の `avoid` のとおり、文脈を足す選択肢とは別のものとして書きます。
  - 3 と 4 は対になっています（3 は一意な目印があるので Edit、4 はないので Read → Write）。決め手の条件を、それぞれの問題文にはっきり書きます。
  - 3 の誤りの選択肢で、存在しない Edit の入力（行番号）は、架空の引数名を書かずに言葉で書きます（計画のとおり）。
  - `tradeoff` の 4・5 は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - ツールの名前（Grep、Glob、Edit、Read、Write）が、正解の選択肢にだけ出ることがないようにします。計画の誤りの選択肢がそのように作ってあるので、計画どおりに書けば足ります。

## 作業メモ（Codex が書く）
