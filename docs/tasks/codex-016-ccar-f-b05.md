# codex-016：CCAR-F の問題を作る（b05：TS 1.6 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-015 が完了していること（`content/ccar-f-author` にいて、b04 の7問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-1.6-001` | `plan/d1/ccarf-og-1.6-001.json` | S3 | `symptom` | 2 | `most-effective` |
| 2 | `ccarf-og-1.6-002` | `plan/d1/ccarf-og-1.6-002.json` | S3 | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarf-og-1.6-003` | `plan/d1/ccarf-og-1.6-003.json` | S3 | `direct` | 2 | `most-effective` |
| 4 | `ccarf-og-1.6-004` | `plan/d1/ccarf-og-1.6-004.json` | S3 | `tradeoff` | 3 | `evaluate-proposal` |
| 5 | `ccarf-og-1.6-005` | `plan/d1/ccarf-og-1.6-005.json` | S4 | `symptom` | 2 | `root-cause` |
| 6 | `ccarf-og-1.6-006` | `plan/d1/ccarf-og-1.6-006.json` | S4 | `direct` | 2 | `first-step` |
| 7 | `ccarf-og-1.6-007` | `plan/d1/ccarf-og-1.6-007.json` | S4 | `tradeoff` | 2 | `select-n（2つ選ぶ）` |

- 置き場所：`data/questions/ccar-f/d1/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s3.md`、`notes/scenarios/s4.md`、`notes/ts/1.6.md`
- このバッチで特に気をつけること：
  - 2・4・7 は、どれも「予測できる仕事は決まった手順にする」が正解の一部です。切り口は、2 が依頼の種類まるごと、4 が1つの依頼の中の工程ごと、7 が S4 の機能ごとです。計画の `avoid` のとおり、切り口を混ぜません。
  - 1 は、問題文に「計画した章は十分に裏付けられていた」「その要因は質問に出てこず、最初の段階の結果に初めて現れた」の2つの事実を必ず入れます。どちらかが落ちると、1.2-006・1.2-003 と区別できず、正解が割れます。
  - 3 は、正解の選択肢でパスを順番に流すか同時に流すかに触れません（計画の `avoid`）。
  - 7 は2つ選ぶ問題で、"Which TWO …?" と書きます。選択肢は5つです。1.1-003 と違って、ツールを選ぶ話として書きません。
  - `tradeoff` の3問（2・4・7）は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - 計画の `avoid` にある言葉（routing、gate、`/batch` など）は使いません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarf-og-1.6-001` | | |
| 2 | `ccarf-og-1.6-002` | | |
| 3 | `ccarf-og-1.6-003` | | |
| 4 | `ccarf-og-1.6-004` | | |
| 5 | `ccarf-og-1.6-005` | | |
| 6 | `ccarf-og-1.6-006` | | |
| 7 | `ccarf-og-1.6-007` | | |
