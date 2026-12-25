# claude-005 作問の流れの見直し

- 状態：作業中（段階6の確認と準備まで完了。次は、ユーザーの `main` へのマージと、段階7-1。共通の取り決めは 2026-12-24 に承認・反映。**順番と進み具合は `claude-005-authoring-process/roadmap.md` が正**）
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
| `agents-slim.md` | `AGENTS.md` を小さくした案（承認・反映済み） |
| `stage5-1.md` | 段階5-1（試験の設定、作成コマンド）の記録と申し送り |
| `stage5-2.md` | 段階5-2（レビュー・和訳・確認用のページのツール）の記録 |
| `stage6.md` | 段階6（通しの確認）の記録、測った量、**7-1〜7-3 への申し送り** |
| `handover-stage3-5.md` | 段階ごとの細かい作業の一覧 |
| `handbook-items.md` | 手順書に入れる項目（「6」「7」は、前の担当で書いてある） |
| `skills-plan.md` | 役割ごとのスキルの置き場所と形 |
| `doc-gap-changes.md` | 差の扱いの決定（「注意」のファイルは、1件1ファイルに変わった） |
| `inheritance/`、`inheritance-trial/` | 試験の単位で引き継ぐものと、その試し |
| `translation-guide-candidates.md` | 和訳のルールの候補（反映済み）。「3」の訳語は、次の和訳の指示書で Codex に渡す |
| `update-flow-memo.md` | 公開した問題を直すときの流れのメモ（あとで検討する） |
| `../claude-006-ccar-f-v1.2.md` | CCAR-F v1.2 の調査の記録（段階7-2で使う） |

**検討と試しの記録**

| ファイル | 中身 |
|---|---|
| `situation-eval.md`、`situation-eval/` | 段階3-1：計画の新しい書き方の見比べ |
| `writer-eval.md`、`writer-eval/` | 段階3-1：英文の書き手の比較。計画の指示のもと |
| `review-eval.md`、`review-eval/` | 段階3-1：レビューの担当の試し |
| `plan-merge.md`、`plan-merge/` | 計画と英文を一度に書く案の試し（採らなかった） |
| `rules-inventory.md` | 段階2：決まりと教訓の仕分け |
| `flow-redesign.md` | 流れの組み直しの検討。品質の確かめ方（「9」） |
| `codex-role.md` | 英文をだれが書くかの、前の検討（置き換え済み） |
| `doc-gap-policy.md` | 差の扱いの検討 |
| `proposal.md` | 見直し案（2026-12-20 の最初の版）。**「A：まとめ資料の下書きも筋も Codex」は、あとで取り下げた**（下の「決まったこと」） |
| `context.md` | 調べたことの要約（AsIs の工程とファイル、利用量の数字、ToBe の要約） |
| `feedback-from-explain.md` | AsIs・ToBe の説明のセッションで出た、事実と決定 |
| `codex-story-eval-design.md`、`codex-story-eval.md` | Codex の筋を作る力の評価の設計と結果 |
| `english-flow-rules.md` | 「英文の流れ」の決まりの案（作問ガイドの「5-2」に反映済み） |
| `scripts/` | Claude の利用量を集計したスクリプト（Claude のセッション記録を読む。`python3 -I <スクリプト>`）と、計画の確認の用紙を作る `plan_sheet.py`（`./dev review plan-sheets` ができたので、もう使わない） |

`proposal.md` などの最初の資料は、リポジトリの外の `~/repos/handoff-authoring-review/` から写した（2026-12-20）。説明のセッションは、あちらの `feedback-from-explain.md` に書き足すことがある。続きは、こちらに写してから進める。

### 評価の記録の控え（git の管理外）

評価用の worktree とブランチは消した。中身は `~/repos/handoff-authoring-review/archive/` に控えてある。

- `eval-branches.bundle`：消した4つのブランチ（`app/eval-codex-story`、`content/eval-codex-story`、`content/eval-codex-story-2`、`content/eval-codex-story-3`）。`git fetch <bundle> <ブランチ>:<ブランチ>` で戻せる。**main にマージしてはいけない**（Codex に答えを見せないため、既存の問題と計画のファイルを消してある）
- `eval-records.tgz`：中間の記録（用紙、鍵、答え、確認役の返事、比較の結果、Codex のログ）。`codex-story-eval.md` が指す `~/repos/claude-code-training.claude-eval/.cache/ccar-p-2612/eval-codex-story/` の中身（リポジトリの写しの `root/` などを除く）
- `codex-eval-902-user-check.html`、`codex-eval-903-user-check.html`、`plans-903/`：ユーザーが見た確認用のページと、903 の計画

## 決まったこと（2026-12-20）

- まとめ資料の下書きと筋（計画）を Codex に任せる案は、**取り下げた**。カードに制約を足しても、同じ計画から Claude が英文を書いても、ユーザーが筋を読み取れなかった（`codex-story-eval.md` の「1」「11-5」）。
- レビューの資料との突き合わせは、絞る。
- 和訳は、Claude による全問のクロスレビューを続ける。確認用のページのために、Claude が訳すのはやめる。
- 過去の3試験の資料は、書き直さずに記録として残す。
- 差の扱い（`feedback-from-explain.md` の「4」「5」）。**このあと、「まず両立させ、できないときだけガイドに沿って問い、「注意」を付ける」に決まった**（`docs/authoring/authoring-guide.md` の「3」）：
  - CHANGED・INVERTED は、既定で「ガイドを正」とする。
  - 今のドキュメントとの違いは、回答を確認する画面の「注意」の欄で伝える。

## 決まったこと（2026-12-22〜24）

- 問題の英文と直しは Claude（計画を書いたサブエージェントが続けて書く）。解く役・選択肢だけの役・設計の筋の確認・計画や資料との突き合わせは Codex。和訳は Codex で、確認は Claude。
- 計画と英文は、1つにまとめない。
- 共通の取り決めとデータの形を承認・反映した（2026-12-24。`approval-3-2.md`）。問題文の長さは、CCDV-P で目安80〜120語、上限140語（関門②で確定）。計画の段階でも、現場の確認役を通す。

## 残っていること

- 段階6（通しの確認と `main` へのマージ）、段階7（CCDV-P と CCAR-F v1.2）。中身と順番は `roadmap.md` の「1」「2」。
- まだ決まっていないこと：`roadmap.md` の「5」。
- 訳語を `docs/glossary.md` に足すこと（Codex。`approval-3-2.md` の「5」。次の和訳の指示書で渡す）。
