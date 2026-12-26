# claude-005 作問の流れの見直し

- 状態：作業中（段階6まで完了。2026-12-26 に `main` へマージした。次は段階7-1。共通の取り決めは 2026-12-24 に承認・反映。**順番と進み具合は `claude-005-authoring-process/roadmap.md` が正**）
- 担当：Claude Code
- ブランチ：`app/authoring-docs`（`~/repos/claude-code-training.claude-docs`）。ほかのブランチの成果も、2026-12-25 にここへ集約した。段階5-2の `app/authoring-tools` も、2026-12-26 に取り込んだ
- 始めた日：2026-12-20

## 目的

CCDV-P の作問を始める前に、作問（和訳を含む）の流れを見直す。問題の品質を保ちながら、とくに Claude の利用量を下げる。
見直した流れは、試験ガイドが改訂されたときにも、そのまま使えるようにする。

## 資料（`claude-005-authoring-process/`）

**続きを進めるときに読むもの**

| ファイル | 中身 |
|---|---|
| `roadmap.md` | **全体の計画と進み具合（正）。** 担当の変更と、その影響 |
| `approval-3-2.md` | 段階3-2で承認された変更、計画・`exam.json`・`targets.json` の形、段階4・5への申し送り |
| `stage4-1.md`、`plan-check-eval.md` | 段階4-1の記録と申し送り、計画の確認の用紙と誤りの作り方の試し |
| `stage4-2.md` | 段階4-2の記録、**段階5-2への注文の表**、申し送り |
| `stage5-1.md` | 段階5-1（試験の設定、作成コマンド）の記録と申し送り |
| `stage5-2.md` | 段階5-2（レビュー・和訳・確認用のページのツール）の記録 |
| `stage6.md` | 段階6（通しの確認）の記録、測った量、**7-1〜7-3 への申し送り** |
| `handover-stage3-5.md` | 段階ごとの細かい作業の一覧 |
| `handbook-items.md` | 手順書に入れる項目（「6」「7」は、前の担当で書いてある） |
| `inheritance/`、`inheritance-trial/` | 試験の単位で引き継ぐものと、その試し |
| `translation-guide-candidates.md` | 和訳のルールの候補（反映済み）。「3」の訳語は、次の和訳の指示書で Codex に渡す |
| `update-flow-memo.md` | 公開した問題を直すときの流れのメモ（あとで検討する） |
| `../claude-006-ccar-f-v1.2.md` | CCAR-F v1.2 の調査の記録（段階7-2で使う） |

**検討と試しの記録**

| ファイル | 中身 |
|---|---|
| `situation-eval.md` | 段階3-1：計画の新しい書き方の見比べ |
| `writer-eval.md` | 段階3-1：英文の書き手の比較 |
| `review-eval.md` | 段階3-1：レビューの担当の試し |
| `plan-merge.md` | 計画と英文を一度に書く案の試し（採らなかった） |
| `rules-inventory.md` | 段階2：決まりと教訓の仕分け |
| `flow-redesign.md` | 流れの組み直しの検討。品質の確かめ方（「9」） |
| `context.md` | 調べたことの要約（AsIs の工程とファイル、利用量の数字、ToBe の要約） |
| `scripts/` | Claude の利用量を集計したスクリプト（Claude のセッション記録を読む。`python3 -I <スクリプト>`） |

### 消した記録（2026-12-26、ユーザーが承認）

役目を終えた次の記録は消した。**ほかの文書に名前が残っていても、作問や手順書の直しで開く必要はない。** 中身を見たいときは `git show e00fea46:docs/tasks/claude-005-authoring-process/<ファイル>`。

| 消したもの | 今の決まりがある所 |
|---|---|
| `proposal.md`、`feedback-from-explain.md`、`codex-role.md` | `docs/authoring/`、`AGENTS.md` の「2」「3-1」 |
| `codex-story-eval-design.md`、`codex-story-eval.md` | 下の「決まったこと」（Codex に筋を任せない） |
| `doc-gap-policy.md`、`doc-gap-changes.md` | `docs/authoring/authoring-guide.md` の「3」、`docs/data-format.md` の「2-6」 |
| `english-flow-rules.md` | `docs/authoring/authoring-guide.md` の「5-2」 |
| `agents-slim.md`、`skills-plan.md` | `AGENTS.md`、`docs/authoring/README.md` の「6-1」 |
| 試しの生データ（`situation-eval/`、`writer-eval/`、`plan-merge/`、`review-eval/`、`plan-check-eval/` のフォルダ） | 結果は、同じ名前の `.md` |
| `scripts/plan_sheet.py` | `./dev review plan-sheets` |

### 評価の記録の控え（git の管理外）

評価用の worktree とブランチは消した。中身は `~/repos/handoff-authoring-review/archive/` に控えてある。

- `eval-branches.bundle`：消した4つのブランチ（`app/eval-codex-story`、`content/eval-codex-story`、`content/eval-codex-story-2`、`content/eval-codex-story-3`）。`git fetch <bundle> <ブランチ>:<ブランチ>` で戻せる。**main にマージしてはいけない**（Codex に答えを見せないため、既存の問題と計画のファイルを消してある）
- `eval-records.tgz`：中間の記録（用紙、鍵、答え、確認役の返事、比較の結果、Codex のログ）。消した `codex-story-eval.md` が指す `~/repos/claude-code-training.claude-eval/.cache/ccar-p-2612/eval-codex-story/` の中身（リポジトリの写しの `root/` などを除く）
- `codex-eval-902-user-check.html`、`codex-eval-903-user-check.html`、`plans-903/`：ユーザーが見た確認用のページと、903 の計画

## 決まったこと（2026-12-20）

- まとめ資料の下書きと筋（計画）を Codex に任せる案は、**取り下げた**。カードに制約を足しても、同じ計画から Claude が英文を書いても、ユーザーが筋を読み取れなかった。
- レビューの資料との突き合わせは、絞る。
- 和訳は、Claude による全問のクロスレビューを続ける。確認用のページのために、Claude が訳すのはやめる。
- 過去の3試験の資料は、書き直さずに記録として残す。
- 差の扱い。**このあと、「まず両立させ、できないときだけガイドに沿って問い、「注意」を付ける」に決まった**（`docs/authoring/authoring-guide.md` の「3」）：
  - CHANGED・INVERTED は、既定で「ガイドを正」とする。
  - 今のドキュメントとの違いは、回答を確認する画面の「注意」の欄で伝える。

## 決まったこと（2026-12-22〜24）

- 問題の英文と直しは Claude（計画を書いたサブエージェントが続けて書く）。解く役・選択肢だけの役・設計の筋の確認・計画や資料との突き合わせは Codex。和訳は Codex で、確認は Claude。
- 計画と英文は、1つにまとめない。
- 共通の取り決めとデータの形を承認・反映した（2026-12-24。`approval-3-2.md`）。問題文の長さは、CCDV-P で目安80〜120語、上限140語（関門②で確定）。計画の段階でも、現場の確認役を通す。

## 残っていること

- 段階7（CCDV-P と CCAR-F v1.2）。中身と順番は `roadmap.md` の「1」「2」。
- まだ決まっていないこと：`roadmap.md` の「5」。
- 訳語を `docs/glossary.md` に足すこと（Codex。`approval-3-2.md` の「5」。次の和訳の指示書で渡す）。
