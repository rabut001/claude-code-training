# codex-023：CCAR-F の問題を作る（b12：TS 3.1 の5問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-022 が完了していること（`content/ccar-f-author` にいて、b11 の6問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-3.1-002` | `plan/d3/ccarf-og-3.1-002.json` | S2 | `direct` | 2 | `first-step` |
| 2 | `ccarf-og-3.1-003` | `plan/d3/ccarf-og-3.1-003.json` | S2 | `direct` | 2 | `best-approach` |
| 3 | `ccarf-og-3.1-004` | `plan/d3/ccarf-og-3.1-004.json` | S4 | `symptom` | 2 | `root-cause` |
| 4 | `ccarf-og-3.1-005` | `plan/d3/ccarf-og-3.1-005.json` | S5 | `knowledge` | 2 | `most-effective` |
| 5 | `ccarf-og-3.1-006` | `plan/d3/ccarf-og-3.1-006.json` | S5 | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-f/d3/`（パイロットの 3.1-001 と 3.2-001 がすでにある）
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s2.md`・`s4.md`・`s5.md`、`notes/ts/3.1.md`
- 分野3の最初のバッチです。分野3の方針は、ロードマップ（`docs/tasks/claude-001-ccar-f-roadmap.md`）の表「ガイドと現行ドキュメントの差への方針（分野3、本番）」と、`notes/ts/3.1.md` の「Guide vs current docs」にあります。
- このバッチで特に気をつけること：
  - **G-3.1-a（2026-12-08 に決定）**：`/memory` が正解なのは 1 だけです。`/memory` は「ユーザーとプロジェクトのメモリファイルを一覧して開き、指示がどこに書いてあるかを探す」手段として書きます。「読み込まれたファイルを確かめる」「どれが読み込まれたかを示す」とは、問題文・選択肢・`note`・`explanation` のどこにも書きません。`/context`、`/doctor`、`/status`、`InstructionsLoaded` は出しません。2〜5 には、確かめるためのコマンドを出しません。
  - **G-3.1-d（2026-12-08 に決定）**：2 の正解は「自分の `~/.claude/CLAUDE.md`（ユーザーレベル）」です。問題文に「自分のどのプロジェクトでも使いたい好み」を書き、このリポジトリに結びつけません。`CLAUDE.local.md` は、どの問題にも出しません。
  - **G-3.1-i**：3 の問題文には「ツールがリポジトリの CLAUDE.md を読み込む」、4・5 の問題文には「CI のジョブがリポジトリのチェックアウトで `claude -p` を動かし、リポジトリの CLAUDE.md を読み込む」を書きます。`--bare`、`settingSources`、`--append-system-prompt` などの読み込みの設定は出しません。
  - **G-3.2-e**：4・5 の誤りの選択肢にあるスキルは `.claude/skills/` で書きます。`.claude/commands/` は出しません。
  - 階層の読み込みは「上書きではなく足し合わされる」と書きます（G-3.1-e）。`.claude/rules/` に分ける理由は保守のしやすさで、「読み込む量が減る」とは書きません（G-3.1-g）。
  - 3 は原因（規約がユーザーレベルのファイルにあり、共有されていないこと）を問題文に書きません。計画の数字（38/40 と、ほかの人の実行）が、問題文で比べられる形になるようにします。
  - 3・5 は、どちらも「ユーザーレベルのファイルはほかの実行に届かない」に触れますが、3 は原因を当てる問題、5 は1つの正本をどこに置くかを選ぶ問題です。計画の `avoid` のとおり、切り口を混ぜません。
  - `tradeoff` の 5 は、問いの文を中立にします。決め手の条件（ローカルと CI で同じ版を使う、PR でレビューする）を問いの文で言い直しません。
  - 計画の誤りの選択肢には、資料の根拠がなく問題文の事実で退ける「判断の誤り」（`basis` が空）があります。その `note` は、問題文の事実だけを理由にします。

## 作業メモ（Codex が書く）
