# codex-013：CCAR-F の問題を作る（b02：TS 1.1 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-012 が完了していること（`content/ccar-f-author` にいて、b01 の4問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-1.1-001` | `plan/s1.json` | S1 | `symptom` | 2 | `most-effective` |
| 2 | `ccarf-og-1.1-002` | `plan/s1.json` | S1 | `direct` | 2 | `most-effective` |
| 3 | `ccarf-og-1.1-003` | `plan/s1.json` | S1 | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarf-og-1.1-004` | `plan/s3.json` | S3 | `symptom` | 2 | `most-effective` |
| 5 | `ccarf-og-1.1-005` | `plan/s3.json` | S3 | `knowledge` | 2 | `select-n`（2つ選ぶ） |
| 6 | `ccarf-og-1.1-006` | `plan/s4.json` | S4 | `tradeoff` | 2 | `best-approach` |
| 7 | `ccarf-og-1.1-007` | `plan/s4.json` | S4 | `direct` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d1/`。
- 材料：計画と、まとめ資料（`notes/00-exam.md`、`notes/d1.md` の 1.1）。
- このバッチで特に気をつけること：
  - 1〜3 は、初めての **S1**（Customer Support Resolution Agent）の問題です。設定は `notes/00-exam.md` の「2」にあります。
  - **`tradeoff` の2問（3・6）は、問いの文を中立にします。** 決め手の条件を問いの文で言い直しません（b01 の 1.2-007 がこれで「直す」になりました。`review/b01.md`）。
  - 5 は2つ選ぶ問題です。問いの中で "Which TWO …?" と書きます。選択肢は5つ（正解2、誤り3）です。
  - 4・5 は、S3 のサブエージェントが「Claude API を直接呼ぶ部品」だという設定です（G-1.1-b の方針）。計画の `situation` のとおりに書き、`query()` の利用者がループを書くとは書きません。
  - `stop_reason` の値は `"tool_use"` と `"end_turn"` だけを使います（G-1.1-a）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarf-og-1.1-001` | | |
| 2 | `ccarf-og-1.1-002` | | |
| 3 | `ccarf-og-1.1-003` | | |
| 4 | `ccarf-og-1.1-004` | | |
| 5 | `ccarf-og-1.1-005` | | |
| 6 | `ccarf-og-1.1-006` | | |
| 7 | `ccarf-og-1.1-007` | | |
