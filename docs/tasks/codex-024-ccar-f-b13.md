# codex-024：CCAR-F の問題を作る（b13：TS 3.2 の5問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-023 が完了していること（`content/ccar-f-author` にいて、b12 の5問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-3.2-002` | `plan/d3/ccarf-og-3.2-002.json` | S2 | `direct` | 2 | `best-approach` |
| 2 | `ccarf-og-3.2-003` | `plan/d3/ccarf-og-3.2-003.json` | S2 | `symptom` | 3 | `root-cause` |
| 3 | `ccarf-og-3.2-004` | `plan/d3/ccarf-og-3.2-004.json` | S2 | `knowledge` | 2 | `most-effective` |
| 4 | `ccarf-og-3.2-005` | `plan/d3/ccarf-og-3.2-005.json` | S4 | `direct` | 2 | `most-effective` |
| 5 | `ccarf-og-3.2-006` | `plan/d3/ccarf-og-3.2-006.json` | S4 | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-f/d3/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s2.md`・`s4.md`、`notes/ts/3.2.md`
- 分野3の方針は、ロードマップ（`docs/tasks/claude-001-ccar-f-roadmap.md`）の表「ガイドと現行ドキュメントの差への方針（分野3、本番）」と、`notes/ts/3.2.md` の「Guide vs current docs」にあります。
- このバッチで特に気をつけること：
  - **G-3.2-e（2026-12-08 に決定）**：5問とも、スキル（`.claude/skills/<名前>/SKILL.md`、`~/.claude/skills/<名前>/SKILL.md`）で書きます。`.claude/commands/`・`~/.claude/commands/` は、問題文・選択肢・`note`・`explanation` のどこにも出しません。「コマンドかスキルか」で比べません。
  - **G-3.2-a（2026-12-08 に決定）**：`allowed-tools` と `disallowed-tools` は、どこにも出しません。スキルのツールを絞る話もしません。
  - **G-3.2-b（2026-12-08 に決定）**：`argument-hint` が正解なのは 3 だけです。「何を入力すればよいかが見える」とだけ書き、「入力を求める」「尋ねる」「足りない値を集める」とは書きません。引数がないときの動きにも触れません。
  - **G-3.2-f（2026-12-08 に決定）**：1 の正解は「`~/.claude/skills/` に別の名前で個人用のコピーを作る」です。問題文に「チームのスキルも手元で使い続けたい」を書きます。同じ名前で個人用にコピーする選択肢は出しません。
  - 2 は `context: fork` のスキルが会話を見られないことを原因にする問題です。誤りの選択肢「要約で細部が落ちた」を退けられるように、計画にある問題文の事実（却下した案が最初に出てくる、など）を必ず残します。
  - 4 と 5 は、どちらも「スキルか CLAUDE.md か」の問題ですが、向きが逆です。4 は全体の規約がスキルにあって届かない（CLAUDE.md へ移す）、5 は CLAUDE.md にある手順をめったに使わない（スキルへ移す）です。計画の `avoid` のとおり、数字や言い回しを使い回しません。4 は原因（スキルは呼ばれたときだけ読み込まれる）を問題文に書きません。
  - 4・5 の問題文には「ツールがリポジトリの CLAUDE.md とプロジェクトのスキルを読み込む」を書き、`settingSources` などの読み込みの設定は出しません（G-3.2-j）。
  - `tradeoff` の 5 は、問いの文を中立にします。
  - 公式サンプル Q4（共有のコマンドをどこに置けば、clone した全員が使えるか）の切り口・言い回しは使いません。`.claude/config.json` や `commands` の配列も出しません。
  - CLAUDE.md が何かを強制するとは書きません（毎回読み込まれる文脈です）。

## 作業メモ（Codex が書く）
