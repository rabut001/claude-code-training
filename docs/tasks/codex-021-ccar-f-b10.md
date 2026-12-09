# codex-021：CCAR-F の問題を作る（b10：TS 2.4 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-020 が完了していること（`content/ccar-f-author` にいて、b09 の7問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-2.4-001` | `plan/d2/ccarf-og-2.4-001.json` | S4 | `direct` | 2 | `select-n（2つ選ぶ）` |
| 2 | `ccarf-og-2.4-002` | `plan/d2/ccarf-og-2.4-002.json` | S4 | `direct` | 2 | `first-step` |
| 3 | `ccarf-og-2.4-003` | `plan/d2/ccarf-og-2.4-003.json` | S4 | `symptom` | 3 | `most-effective` |
| 4 | `ccarf-og-2.4-004` | `plan/d2/ccarf-og-2.4-004.json` | S4 | `knowledge` | 2 | `evaluate-proposal` |
| 5 | `ccarf-og-2.4-005` | `plan/d2/ccarf-og-2.4-005.json` | S4 | `tradeoff` | 3 | `best-approach` |
| 6 | `ccarf-og-2.4-006` | `plan/d2/ccarf-og-2.4-006.json` | S4 | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d2/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s4.md`、`notes/ts/2.4.md`
- このバッチで特に気をつけること：
  - **G-2.4-b の方針（2026-12-08 に決定）**：個人用・試用のサーバーの正解は「その人の `~/.claude.json`（user スコープ）」です。local スコープ（`--scope local` を含む）は、正解にも誤りにも出しません。個人用のサーバーを1つのプロジェクトだけで使うとは書きません（6 は「自分のすべてのリポジトリで使いたい」）。`claude mcp add` の既定のスコープで正誤が決まる選択肢は作りません。
  - 2（MCP ツールの説明を詳しくする）は、問題文で「そのツールは呼べる状態で、ときどき呼ばれている」ことを示し、許可が足りないという別の原因を消します（G-2.4-g）。
  - `allowedTools` は出しません（G-1.3-b）。`.claude/settings.json` に MCP サーバーを書く選択肢も作りません（資料で確かめられないため）。
  - resources は、一覧もツールの呼び出しで取ります。「呼び出しが0回になる」「自動で読み込まれる」とは書きません（G-2.4-i）。
  - 6 の誤りの選択肢「リポジトリ直下の `.claude.json`」は、「ほかのリポジトリには届かない」という理由で誤りにします。「そのファイルは読まれない」とは書きません（資料に書いていないため）。
  - 4 と 6 は、どちらも個人のサーバーが出てきます。4 は「設定したすべてのサーバーのツールを同時に使える」で決まり、6 は「どこに置くか」で決まります。切り口を混ぜません。
  - 1 は2つ選ぶ問題で、"Which TWO …?" と書きます。選択肢は5つです。
  - `tradeoff` の 5 は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - 試験ガイドの用語や項目（`.mcp.json`、`~/.claude.json`、`${…}`、resources など）が、正解の選択肢にだけ出ることがないようにします。計画の誤りの選択肢がそのように作ってあるので、計画どおりに書けば足ります。

## 作業メモ（Codex が書く）
