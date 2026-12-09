# codex-020：CCAR-F の問題を直し、作る（b08 の直し2問と残り1問、b09：TS 2.3 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-019 が完了していること（`content/ccar-f-author` にいて、b08 の5問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## 1. 直す（先にやる）

レビューの記録 `docs/ccar-f/review/b08.md` の「直すこと」のとおりに直します。直した問題は1問ずつコミットします。

| 順 | 問題ID | 直すこと |
|---|---|---|
| 1 | `ccarf-og-2.2-001` | 誤りの選択肢 c（ツールの中で間隔を延ばしながら繰り返す）を、計画の `wrong[1]`（`errorCategory: "business"` と `isRetryable: false` を返すが、どの規定に当たったかの説明がない）に差し替え、その `note` を書き直す |
| 2 | `ccarf-og-2.2-005` | 誤りの選択肢 d（ツールの中で間隔を延ばしながら繰り返す）を、計画の `wrong[2]`（`errorCategory: "permission"` と `isRetryable: false` を 'Access denied' とともに返すが、要旨が取れることを伝えない）に差し替え、その `note` を書き直す |

- 理由：構造化したエラーの項目（`errorCategory`・`isRetryable`）が正解の選択肢にだけあり、選択肢だけで当てられた。
- 差し替えた選択肢は、ほかの選択肢と長さをそろえます。問題文、ほかの選択肢、`explanation` は変えません。

## 2. 作る

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-2.2-003` | `plan/d2/ccarf-og-2.2-003.json` | S1 | `knowledge` | 2 | `select-n（2つ選ぶ）` |
| 2 | `ccarf-og-2.3-001` | `plan/d2/ccarf-og-2.3-001.json` | S1 | `direct` | 2 | `first-step` |
| 3 | `ccarf-og-2.3-002` | `plan/d2/ccarf-og-2.3-002.json` | S1 | `direct` | 2 | `most-effective` |
| 4 | `ccarf-og-2.3-003` | `plan/d2/ccarf-og-2.3-003.json` | S1 | `direct` | 2 | `evaluate-proposal` |
| 5 | `ccarf-og-2.3-004` | `plan/d2/ccarf-og-2.3-004.json` | S3 | `symptom` | 2 | `root-cause` |
| 6 | `ccarf-og-2.3-005` | `plan/d2/ccarf-og-2.3-005.json` | S3 | `knowledge` | 3 | `best-approach` |
| 7 | `ccarf-og-2.3-006` | `plan/d2/ccarf-og-2.3-006.json` | S4 | `tradeoff` | 2 | `best-approach` |
| 8 | `ccarf-og-2.3-007` | `plan/d2/ccarf-og-2.3-007.json` | S4 | `tradeoff` | 3 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d2/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s1.md`・`s3.md`・`s4.md`、`notes/ts/2.2.md`、`notes/ts/2.3.md`
- このバッチで特に気をつけること：
  - **2.2-003（1番）**：codex-019 で作れなかった問題です。計画を直し、`avoid` と食い違わないようにしました（誤りの選択肢は「スタックトレースを返す」になった）。2つ選ぶ問題で、"Which TWO …?" と書き、選択肢は5つです。問題文に "validation"・"category"・"retryable" の語を使いません。
  - **G-2.3-g の方針（2026-12-08 に決定）**：`tool_choice` を扱う 2.3-003（4番）と 2.3-005（6番）では、モデル名と thinking の設定を出さず、「この部品が使うモデルと設定は、ツールの強制に対応している」という意味の1文を問題文に入れます。その部品が Claude API を直接呼ぶことも書きます（G-2.3-h）。strict tool use や構造化出力を代わりの案にした選択肢、「強制はエラーになる」で誤りになる選択肢は作りません。
  - `allowedTools` は選択肢にも問題文にも出しません（G-1.3-b）。設定の項目名で正誤が決まらないようにし、「どのエージェントにどのツールを持たせるか」として書きます。
  - **公式サンプル Q9（S3、統合役に狭い確認のツールを渡す）の切り口と言い回しを使いません。** 2.3-007（8番）がこの型の唯一の問題で、S4 にしてあります。計画の `avoid` を守ります。
  - 2.3-001（2番）と 2.3-006（7番）は、どちらも「ツールが多すぎる」が起点です。001 は使わないツールを外す、006 は別の作業に要るツールを役割ごとに振り分ける、で決め手が違います。切り口を混ぜません。
  - 2.3-004（5番）は誤りの選択肢を退ける事実が多いので、問題文が事実の寄せ集めにならないよう、計画の順に自然な文章で書きます。100語を超えないようにします。
  - S1 の4つのツールの名前は変えません。足したツールは、チームが足したと問題文に書きます。
  - `tradeoff` の 2.3-006・007 は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - **新しい決まり（b08 のレビュー）**：試験ガイドの用語や項目（`errorCategory`、`isRetryable`、`tool_choice` など）が、正解の選択肢にだけ出ることがないようにします。計画の誤りの選択肢がそのように作ってあるので、計画どおりに書けば足ります。

## 作業メモ（Codex が書く）
