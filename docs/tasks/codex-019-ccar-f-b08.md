# codex-019：CCAR-F の問題を作る（b08：TS 2.2 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-018 が完了していること（`content/ccar-f-author` にいて、b07 の7問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-2.2-001` | `plan/d2/ccarf-og-2.2-001.json` | S1 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-2.2-002` | `plan/d2/ccarf-og-2.2-002.json` | S1 | `symptom` | 2 | `root-cause` |
| 3 | `ccarf-og-2.2-003` | `plan/d2/ccarf-og-2.2-003.json` | S1 | `knowledge` | 2 | `select-n（2つ選ぶ）` |
| 4 | `ccarf-og-2.2-004` | `plan/d2/ccarf-og-2.2-004.json` | S3 | `direct` | 2 | `first-step` |
| 5 | `ccarf-og-2.2-005` | `plan/d2/ccarf-og-2.2-005.json` | S3 | `tradeoff` | 2 | `best-approach` |
| 6 | `ccarf-og-2.2-006` | `plan/d2/ccarf-og-2.2-006.json` | S3 | `tradeoff` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-f/d2/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s1.md`・`s3.md`、`notes/ts/2.2.md`
- このバッチで特に気をつけること：
  - **G-2.2-c の書き方**：`errorCategory` と `isRetryable` は、ツールが自分で決めてエラーの結果の内容に入れる項目です。MCP・SDK・`tool_result` の項目としては書きません。綴りはこの2つにそろえ、`retriable` は使いません。区分は transient・validation・business・permission の4つです。
  - 失敗は、ツールが呼ぶ裏側のサービスから来るものとして書きます。MCP サーバーのプロセスが落ちる話は書きません（G-2.2-d）。再試行の回数、`strict: true`、サーバー側ツールのエラーは選択肢にしません（G-2.2-f）。
  - **公式サンプル Q8（TS 5.3、S3 の検索サブエージェントのタイムアウト）の切り口と言い回しを使いません。** S3 の 4・5・6 は、ツールが返す内容とサブエージェント自身の判断に絞ります。"structured error context"、"partial results"、"what was attempted"、"alternative approaches" などの言い回しは使わず、6 の正解も平易な言葉で書きます。
  - 1・4・5 は、どれも正解が「種類・再試行できるか・説明を返す」に行き着きます。切り口は、1 が客向けの説明、4 が1つの文に2種類の失敗が混ざること、5 が拒否されたときに代わりに取れるものです。計画の `avoid` のとおり、切り口を混ぜません。
  - 3 は2つ選ぶ問題で、"Which TWO …?" と書きます。選択肢は5つです。問題文に "validation"・"category"・"retryable" の語を使いません（計画のとおり）。
  - `tradeoff` の 5・6 は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - S1 の4つのツールの名前は変えません。

## 作業メモ（Codex が書く）
