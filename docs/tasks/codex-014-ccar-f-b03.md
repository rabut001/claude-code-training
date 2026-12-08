# codex-014：CCAR-F の問題を作る（b03：TS 1.4 の7問）と、b02 の 1.1-003 を直す

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-013 が完了していること（`content/ccar-f-author` にいて、b02 の7問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## 0. 先に、b02 の 1.1-003 を直す（レビュー1回目）

`docs/ccar-f/review/b02.md` の「ccarf-og-1.1-003」の「直すこと」のとおりです。

- 問題文の最初に、エージェントの4つの道具を示す1文を足す。例："The agent has four MCP tools: `get_customer`, `lookup_order`, `process_refund`, and `escalate_to_human`."（正解の選択肢の "all four tools" が、問題文から分かるようにするため）
- 選択肢、`note`、`explanation`、問いの文は変えない。
- 確認を通し、その1問だけをコミットする（例：「CCAR-F b02：ccarf-og-1.1-003 を直す（レビュー1回目）」）。
- 読むのは、問題ファイルとレビューの記録の該当の節だけで足ります。

## やること（b03）


| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-1.4-001` | `plan/d1/ccarf-og-1.4-001.json` | S1 | `symptom` | 3 | `most-effective` |
| 2 | `ccarf-og-1.4-002` | `plan/d1/ccarf-og-1.4-002.json` | S1 | `symptom` | 2 | `most-effective` |
| 3 | `ccarf-og-1.4-003` | `plan/d1/ccarf-og-1.4-003.json` | S1 | `direct` | 2 | `first-step` |
| 4 | `ccarf-og-1.4-004` | `plan/d1/ccarf-og-1.4-004.json` | S1 | `tradeoff` | 3 | `evaluate-proposal` |
| 5 | `ccarf-og-1.4-005` | `plan/d1/ccarf-og-1.4-005.json` | S1 | `tradeoff` | 2 | `best-approach` |
| 6 | `ccarf-og-1.4-006` | `plan/d1/ccarf-og-1.4-006.json` | S1 | `direct` | 2 | `most-effective` |
| 7 | `ccarf-og-1.4-007` | `plan/d1/ccarf-og-1.4-007.json` | S1 | `knowledge` | 2 | `select-n`（2つ選ぶ） |

- 置き場所：`data/questions/ccar-f/d1/`。
- 材料（これ以外は読まない）：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s1.md`、`notes/ts/1.4.md`。
  - まとめ資料と計画は、ファイルを分けました（`notes/d1.md` と `plan/s1.json` はもうありません）。`batches.md` の「3」の4を見てください。
- このバッチで特に気をつけること：
  - **公式サンプル Q1（本人確認を飛ばすので、注文の操作の前に仕組みで確認させる）と同じ切り口・言い回しにしません。** 1・4 は本人確認に触れますが、決め手は別のところにあります（計画の `situation` と `avoid`）。
  - 1（`symptom`）は、ゲートが「呼び出し」で開くのか「結果」で開くのかを問題文に書きません。計画の `situation` のあいまいな書き方（"based on `get_customer`"）を保ちます。
  - 3 と 5 は、どちらも複数の用件を含む問い合わせです。3 は「指示が用件を1つしか扱っていない」、5 は「用件はそろっていて、どう処理するか」です。計画の `avoid` のとおり、切り口を混ぜません。
  - `tradeoff` の2問（4・5）は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - 7 は2つ選ぶ問題で、"Which TWO …?" と書きます。名前（`PostToolUse`、`tool_response`、`PreToolUse`、`permissionDecision: "deny"`、`disallowedTools`、`Stop`、`UserPromptSubmit`）は計画のとおりにします。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 0 | `ccarf-og-1.1-003`（直し） | | |
| 1 | `ccarf-og-1.4-001` | | |
| 2 | `ccarf-og-1.4-002` | | |
| 3 | `ccarf-og-1.4-003` | | |
| 4 | `ccarf-og-1.4-004` | | |
| 5 | `ccarf-og-1.4-005` | | |
| 6 | `ccarf-og-1.4-006` | | |
| 7 | `ccarf-og-1.4-007` | | |
