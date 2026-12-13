# codex-070：CCDV-F 2612 の問題を作る（b16：スキル 6.1 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b16 は、スキル 6.1（Context Management for Long-Running Sessions）の7問です。長いセッションやエージェントで文脈が膨らむ・ずれる問題を見て、それを直す文脈の管理の手法（圧縮、ツール結果の削除・削減、サブエージェントへの切り離し、新しいセッションを始める基準）を選ぶ力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- **問題文の数字どうしが合うかを確かめます。** 合わないときや、誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください（b14 の 5.2-007 で見送ってくれたのは正しい判断でした）。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-6.1-001` | `plan/d6/ccdvf2612-og-6.1-001.json` | `coding-agent` | `usage-data` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccdvf2612-og-6.1-002` | `plan/d6/ccdvf2612-og-6.1-002.json` | `support-chat` | `trace` | `symptom` | 3 | `most-effective` |
| 3 | `ccdvf2612-og-6.1-003` | `plan/d6/ccdvf2612-og-6.1-003.json` | `fintech-ops` | `trace` | `tradeoff` | 3 | `best-approach` |
| 4 | `ccdvf2612-og-6.1-004` | `plan/d6/ccdvf2612-og-6.1-004.json` | `health-notes` | `config` | `symptom` | 3 | `most-effective` |
| 5 | `ccdvf2612-og-6.1-005` | `plan/d6/ccdvf2612-og-6.1-005.json` | `saas-feature` | `usage-data` | `knowledge` | 3 | `root-cause` |
| 6 | `ccdvf2612-og-6.1-006` | `plan/d6/ccdvf2612-og-6.1-006.json` | `ops-agent` | `trace` | `direct` | 2 | `best-approach` |
| 7 | `ccdvf2612-og-6.1-007` | `plan/d6/ccdvf2612-og-6.1-007.json` | `data-pipeline` | `config` | `direct` | 3 | `best-approach` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d6/`。どれも1つ選ぶ問題で、`subdomain` は `6.1 Context Management for Long-Running Sessions` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/6.1.md`
- 正解の位置（a〜d）は、7問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - モデル名を書きません。答えが頼るモデルの振る舞いは問題文に書きます（G-2.1-c）。
  - **どの選択肢も、文脈の手法かその調整にします**（6.1 は、原因が文脈の膨張やずれだとわかってからのスキルです。症状の切り分けは 1.3）。
  - ベータのヘッダー、パラメタの名前、しきい値、バージョンで正誤が決まらないようにします（G-6.1-d）。「ツールを除外する」「1回に消す最小の量」などは、言葉で書きます。
  - 1 は、フェーズ1の決定が会話の中にしかないことを問題文に書きます（1.3-010 の対になる問題です）。
  - 3 は、要約のプロンプトがすでにあって、それでもずれることを問題文に書きます（2 との違い）。
  - 7 は、状態がファイルにあり、それを読めば現状がわかることを問題文に書きます。

## 作業メモ（Codex が書く）

