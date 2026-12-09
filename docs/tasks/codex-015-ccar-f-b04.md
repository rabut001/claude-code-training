# codex-015：b03 の3問を直し、CCAR-F の問題を作る（b04：TS 1.5 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」
- 前提：codex-014 が完了していること（`content/ccar-f-author` にいて、b03 の7問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## 0. 先に、b03 の3問を直す（レビュー1回目）

`docs/ccar-f/review/b03.md` の「公式サンプル Q1 との言い回しの重なり」と、各問の「直すこと」のとおりです。

| 順 | 問題ID | 直すところ |
|---|---|---|
| 0-1 | `ccarf-og-1.4-001` | 正解 d |
| 0-2 | `ccarf-og-1.4-004` | 問題文の Rule 1 と同僚の案 |
| 0-3 | `ccarf-og-1.4-007` | 問題文の要件と誤り e |

- 公式サンプル Q1 の正解の言い回し "until get_customer has returned a verified customer ID" と、それに近い形（"after/until `get_customer` returns a verified customer ID"）を使わず、意味を変えずに言い換える。
- 計画（`plan/d1/ccarf-og-1.4-001.json` など）も同じ理由で言い換えてあるので、言い回しは計画に合わせてよい。
- 言い換えで正解だけが長くならないようにする。問題文は100語を超えないようにする。
- 指摘のないところは変えない。1問ずつ確認を通してコミットする（例：「CCAR-F b03：ccarf-og-1.4-001 を直す（レビュー1回目）」）。

## やること（b04）

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-1.5-001` | `plan/d1/ccarf-og-1.5-001.json` | S1 | `direct` | 2 | `most-effective` |
| 2 | `ccarf-og-1.5-002` | `plan/d1/ccarf-og-1.5-002.json` | S1 | `tradeoff` | 3 | `evaluate-proposal` |
| 3 | `ccarf-og-1.5-003` | `plan/d1/ccarf-og-1.5-003.json` | S1 | `symptom` | 2 | `root-cause` |
| 4 | `ccarf-og-1.5-004` | `plan/d1/ccarf-og-1.5-004.json` | S1 | `symptom` | 2 | `most-effective` |
| 5 | `ccarf-og-1.5-005` | `plan/d1/ccarf-og-1.5-005.json` | S1 | `knowledge` | 2 | `select-n（2つ選ぶ）` |
| 6 | `ccarf-og-1.5-006` | `plan/d1/ccarf-og-1.5-006.json` | S4 | `direct` | 2 | `best-approach` |
| 7 | `ccarf-og-1.5-007` | `plan/d1/ccarf-og-1.5-007.json` | S4 | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-f/d1/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/scenarios/s1.md`、`notes/scenarios/s4.md`、`notes/ts/1.5.md`
- このバッチで特に気をつけること：
  - 1〜3 は、どれも返金の上限（$500）の題材です。切り口は、1 がプロンプトから仕組みへ移すこと、2 が金額を書き換える案の評価、3 がフックを置く時点です。計画の `avoid` のとおり、切り口を混ぜません。
  - 5 は2つ選ぶ問題で、"Which TWO …?" と書きます。選択肢は5つです。名前は計画の `avoid` に挙げたものだけを使います。1.4-007（記録と拒否の組み合わせ）と同じ形にしません。
  - `tradeoff` の2問（2・7）は、問いの文を中立にします。決め手の条件を問いの文で言い直しません。
  - 公式サンプル Q1 の正解の言い回しを使いません（上の「0」と同じ）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 0-1 | `ccarf-og-1.4-001`（直し） | | |
| 0-2 | `ccarf-og-1.4-004`（直し） | | |
| 0-3 | `ccarf-og-1.4-007`（直し） | | |
| 1 | `ccarf-og-1.5-001` | | |
| 2 | `ccarf-og-1.5-002` | | |
| 3 | `ccarf-og-1.5-003` | | |
| 4 | `ccarf-og-1.5-004` | | |
| 5 | `ccarf-og-1.5-005` | | |
| 6 | `ccarf-og-1.5-006` | | |
| 7 | `ccarf-og-1.5-007` | | |
