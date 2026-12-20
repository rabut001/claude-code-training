# claude-005 作問の流れの見直し

- 状態：作業中（見直し案を検討中。リポジトリの手順や取り決めは、まだ何も変えていない）
- 担当：Claude Code
- ブランチ：`app/authoring-process`
- 始めた日：2026-12-20

## 目的

CCDV-P の作問を始める前に、作問（和訳を含む）の流れを見直す。問題の品質を保ちながら、とくに Claude の利用量を下げる。
見直した流れは、試験ガイドが改訂されたときにも、そのまま使えるようにする。

## 資料（`claude-005-authoring-process/`）

| ファイル | 中身 |
|---|---|
| `proposal.md` | 見直し案（2026-12-20 の最初の版）。**「A：まとめ資料の下書きも筋も Codex」は、あとで取り下げた**（下の「決まったこと」） |
| `context.md` | 調べたことの要約（AsIs の工程とファイル、利用量の数字、ToBe の要約） |
| `feedback-from-explain.md` | AsIs・ToBe の説明のセッションで出た、事実と決定（大きなファイルの切り詰め、差の扱いの既定、「注意」の欄の設計、ToBe への影響） |
| `codex-story-eval-design.md` | Codex の筋を作る力の評価の設計 |
| `codex-story-eval.md` | その評価の結果（-901〜-904 の3回の作り直し、ユーザーの判断） |
| `english-flow-rules.md` | 評価で足した「英文の流れ」の決まりの案と、決まりの書き方の注意 |
| `scripts/` | Claude の利用量を集計したスクリプト（Claude のセッション記録を読む。`python3 -I <スクリプト>`） |

これらは、リポジトリの外の `~/repos/handoff-authoring-review/` から写した（2026-12-20）。説明のセッションは、あちらの `feedback-from-explain.md` に書き足すことがある。続きは、こちらに写してから進める。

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
- 差の扱い（`feedback-from-explain.md` の「4」「5」）：
  - CHANGED・INVERTED は、既定で「ガイドを正」とする。
  - 今のドキュメントとの違いは、回答を確認する画面の「注意」の欄で伝える。

## 残っていること

- 問題の英文をだれが書くか（Claude か、今と同じ Codex か）。
  - Claude が書く場合、利用量の増え方は書き方で変わる。計画を書くサブエージェントがそのまま英文まで書けば約2%、英文を書く工程を別に立てれば約8〜9%増える見込み。
  - どちらもまだ試していない。
- ToBe の流れへの影響の整理（`feedback-from-explain.md` の「6」）を、ユーザーが確かめる。
- 上の決定を見直し案（`proposal.md`）に反映する。
- 見直し案の「8」の決定：
  - 分野ごとの並行作業をやめるか。
  - 合格したバッチごとに訳すか。
