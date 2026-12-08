# codex-017：CCAR-F の問題を作る（b06：TS 1.7 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-016 が完了していること（`content/ccar-f-author` にいて、b05 の7問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-1.7-001` | `plan/d1/ccarf-og-1.7-001.json` | S4 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-1.7-002` | `plan/d1/ccarf-og-1.7-002.json` | S4 | `knowledge` | 2 | `best-approach` |
| 3 | `ccarf-og-1.7-003` | `plan/d1/ccarf-og-1.7-003.json` | S4 | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarf-og-1.7-004` | `plan/d1/ccarf-og-1.7-004.json` | S4 | `symptom` | 2 | `first-step` |
| 5 | `ccarf-og-1.7-005` | `plan/d1/ccarf-og-1.7-005.json` | S4 | `knowledge` | 3 | `evaluate-proposal` |
| 6 | `ccarf-og-1.7-006` | `plan/d1/ccarf-og-1.7-006.json` | S4 | `direct` | 2 | `select-n（2つ選ぶ）` |
| 7 | `ccarf-og-1.7-007` | `plan/d1/ccarf-og-1.7-007.json` | S4 | `symptom` | 2 | `root-cause` |

- 置き場所：`data/questions/ccar-f/d1/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s4.md`、`notes/ts/1.7.md`
- このバッチで特に気をつけること：
  - **G-1.7-a の方針（2026-12-08 に決定）**：Claude Code の CLI の場面（`claude -n`、`claude --resume <name>`、`/rename`）を書きません。セッションの名前や題名も使いません。再開するときは、ツールがセッション ID を `resume` に渡します。
  - 2・4・5 は、どれも正解が「保存したセッション ID で `resume` する」です。切り口は、2 がどの手がかりで正しい調査に戻るか、4 がそもそも再開すべきか、5 が上限で止まったあとの再開です。計画の `avoid` のとおり、切り口を混ぜません。
  - 1・3・6・7 は、「再開したセッションのツールの結果は、読んだ時点のファイルの中身のまま」という事実に頼ります。問題文に、ファイルが変わったこと（数や中身）を計画どおりに書きます。
  - 6 は2つ選ぶ問題で、"Which TWO …?" と書きます。選択肢は5つです。
  - `tradeoff` の 3 は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - 計画の `avoid` にある名前（`ClaudeSDKClient`、`fork_session` など）は、計画で許したところ以外では使いません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarf-og-1.7-001` | | |
| 2 | `ccarf-og-1.7-002` | | |
| 3 | `ccarf-og-1.7-003` | | |
| 4 | `ccarf-og-1.7-004` | | |
| 5 | `ccarf-og-1.7-005` | | |
| 6 | `ccarf-og-1.7-006` | | |
| 7 | `ccarf-og-1.7-007` | | |
