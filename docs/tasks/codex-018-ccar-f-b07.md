# codex-018：CCAR-F の問題を作る（b07：TS 2.1 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-017 が完了していること（`content/ccar-f-author` にいて、b06 の7問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-2.1-001` | `plan/d2/ccarf-og-2.1-001.json` | S1 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-2.1-002` | `plan/d2/ccarf-og-2.1-002.json` | S1 | `symptom` | 2 | `root-cause` |
| 3 | `ccarf-og-2.1-003` | `plan/d2/ccarf-og-2.1-003.json` | S1 | `symptom` | 3 | `most-effective` |
| 4 | `ccarf-og-2.1-004` | `plan/d2/ccarf-og-2.1-004.json` | S3 | `tradeoff` | 3 | `best-approach` |
| 5 | `ccarf-og-2.1-005` | `plan/d2/ccarf-og-2.1-005.json` | S3 | `direct` | 2 | `evaluate-proposal` |
| 6 | `ccarf-og-2.1-006` | `plan/d2/ccarf-og-2.1-006.json` | S4 | `direct` | 2 | `best-approach` |
| 7 | `ccarf-og-2.1-007` | `plan/d2/ccarf-og-2.1-007.json` | S4 | `knowledge` | 2 | `select-n（2つ選ぶ）` |

- 置き場所：`data/questions/ccar-f/d2/`（分野2の最初のバッチなので、フォルダがなければ作る）
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s1.md`・`s3.md`・`s4.md`、`notes/ts/2.1.md`
- このバッチで特に気をつけること：
  - **G-2.1-c の方針（2026-12-08 に決定）**：「ツールを分ける」が正解になるのは、1つのツールが入出力の違う別々の仕事をしていて、それが症状の原因だと問題文で分かるときだけです。「1つにまとめる」（`action`・`mode` などの引数を持つ1つのツール）を選択肢に入れません。計画の `avoid` のとおりです。
  - **公式サンプル Q2（S1、2つの検索ツールの取り違え → 説明を詳しくする）の切り口と言い回しを使いません。** 3 がいちばん近いので、計画の `avoid` を守ります（取り違えるのは `get_customer` とチームが足したツール、説明が「短い」とは書かない、プロンプトに例を足す選択肢やキーワードで振り分ける選択肢は出さない）。
  - 3 と 6 は、どちらも正解が「名前と説明を変える」です。3 は2つのツールが同じデータを返して役割が重なっている話、6 は役割の違う2つのツールが汎用の名前のせいで見分けられない話です。計画の `avoid` のとおり、切り口を混ぜません。
  - S1 の4つのツール（`get_customer`、`lookup_order`、`process_refund`、`escalate_to_human`）の名前は変えません。足したツールは、チームが足したと問題文に書きます。
  - 7 は2つ選ぶ問題で、"Which TWO …?" と書きます。選択肢は5つです。名前は計画にあるものだけを使います（`when_to_use` は実在しない引数として、誤りの選択肢にだけ使う）。
  - `tradeoff` の 4 は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。

## 作業メモ（Codex が書く）
