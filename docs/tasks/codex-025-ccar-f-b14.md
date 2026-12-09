# codex-025：CCAR-F の問題を作る（b14：TS 3.3 の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-024 が完了していること（`content/ccar-f-author` にいて、b13 の5問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-3.3-001` | `plan/d3/ccarf-og-3.3-001.json` | S2 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-3.3-002` | `plan/d3/ccarf-og-3.3-002.json` | S2 | `symptom` | 2 | `root-cause` |
| 3 | `ccarf-og-3.3-003` | `plan/d3/ccarf-og-3.3-003.json` | S2 | `symptom` | 2 | `first-step` |
| 4 | `ccarf-og-3.3-004` | `plan/d3/ccarf-og-3.3-004.json` | S2 | `direct` | 3 | `select-n（2つ選ぶ）` |
| 5 | `ccarf-og-3.3-005` | `plan/d3/ccarf-og-3.3-005.json` | S2 | `tradeoff` | 3 | `best-approach` |
| 6 | `ccarf-og-3.3-006` | `plan/d3/ccarf-og-3.3-006.json` | S2 | `knowledge` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d3/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s2.md`、`notes/ts/3.3.md`
- 分野3の方針は、ロードマップ（`docs/tasks/claude-001-ccar-f-roadmap.md`）の表「ガイドと現行ドキュメントの差への方針（分野3、本番）」と、`notes/ts/3.3.md` の「Guide vs current docs」にあります。
- このバッチで特に気をつけること：
  - **G-3.3-a（2026-12-08 に決定）**：規則が読み込まれるのは「Claude が一致するファイルを扱うとき（works with a matching file）」と書きます。「編集したときだけ」「読んだときだけ」とは、問題文・選択肢・`note`・`explanation` のどこにも書きません。新しいファイルを作る場面や、Bash でファイルを読む場面で正誤を決めません。
  - **G-3.3-g（2026-12-08 に決定）**：スキルは、4・6 の誤りの選択肢にだけ、`paths` のない普通のスキル（名前で呼ぶもの）として出します。スキルの `paths` は書きません。スキルは `.claude/skills/` で書き、`.claude/commands/` は出しません。
  - **glob と問題文の事実を必ずそろえます。** 計画の `avoid` に、どのパスに一致するか（しないか）が書いてあります。
    - 1：リポジトリの直下に `terraform/` フォルダがないこと、`.tf` ファイルが `infra/`・`platform/`・`services/<name>/terraform/` にあることを問題文に書きます（誤りの選択肢 `terraform/**/*` が一致しない理由）。
    - 3：`src/components/*.tsx` は `src/components/` の直下だけに一致し、入れ子のフォルダには一致しません。入れ子が3階層まであり、毎月フォルダが増えることを書きます。
    - 5：リポジトリには migrations の `.sql` 以外に `.sql` ファイルがないことを書きます。
  - **2 は、原因を問題文に書きません。** 2つの規則ファイルの最初の行（`paths: [...]` と `globs: [...]`）を、計画どおり同じ書き方（角かっこの1行の並び）でそのまま見せ、「`globs` は読まれない」とは問題文に書きません。誤りの選択肢「YAML として読めなかった」を退けられるように、2つのファイルが同じ書き方であることが分かるようにします。
  - 4 は2つ選ぶ問題で、"Which TWO …?" と書きます。選択肢は5つです。
  - `tradeoff` の 5 は、問いの文を中立にします。決め手の条件（基盤チームが1つの文面を持つ、新しいサービスが増える、8回に1回しか使わない）を問いの文で言い直しません。
  - 規則が何かを「保証する」「強制する」とは書きません（自動で読み込まれる、と書く）。一度読み込まれた規則が外れるとも書きません。
  - 公式サンプル Q6（あちこちのディレクトリにあるテストファイルの規約。選択肢は「パスの規則」「root の CLAUDE.md」「種類ごとのスキル」「ディレクトリごとの CLAUDE.md」）の切り口・選択肢の組・言い回しは使いません。テストファイルを題材にしません。
  - 計画には、原則としては正しいが問題文の事実のために誤りになる選択肢が、どの問題にもあります（`avoid` に書いてある）。その選択肢の `note` は、問題文のどの事実で退けるのかが分かるように書きます。

## 作業メモ（Codex が書く）
