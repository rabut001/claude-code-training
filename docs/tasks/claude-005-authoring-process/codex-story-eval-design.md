# Codex の筋を作る力の評価：設計（了承をいただく前の案）

- 書いた日：2026-12-20
- ねらい：見直し案の流れ（Claude は観点カードだけ、Codex が計画（筋・選択肢）と問題を作る）で、問題の質が Claude の計画から作った問題と比べて落ちないかを確かめる

## 1. 対象の問題（6問）

D4〜D7 から、スキル・型・問い方・現場がばらけるように選びました。どれも、計画が 2026-12-14 17:27〜12-15 06:25 に書かれたもので、その間に計画の確認項目（`plan/README.md`）と作問ガイドは変わっていません。

| # | Claude 側（最初の版） | スキル | 型 | 問題の形・問い方 | 現場・材料 | その後の直し（参考） |
|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-4.6-003` | 4.6 コストと遅延 | tradeoff | 1つ選ぶ・best-approach | eng-platform・cost-telemetry | 1回目で合格 |
| 2 | `ccarp2612-og-7.1-004` | 7.1 Claude Code の配布 | tradeoff | 1つ選ぶ・evaluate-proposal | logistics・proposal | 1回目で合格 |
| 3 | `ccarp2612-og-5.2-004` | 5.2 プロンプトインジェクション | symptom | 1つ選ぶ・root-cause | fin-services・incident | 作風の確認と現場の確認役で筋を直した |
| 4 | `ccarp2612-og-7.3-001` | 7.3 AI が書いたコードの責任 | symptom | 1つ選ぶ・most-effective | retail・incident | 現場の確認役で筋を直した |
| 5 | `ccarp2612-og-6.1-005` | 6.1 要件と SLA の約束 | direct | 1つ選ぶ・evaluate-proposal | education・proposal | 1回目で合格 |
| 6 | `ccarp2612-og-5.4-001` | 5.4 人の承認の関門 | direct | **ドロップダウン**・actor | retail・process | 作風の確認で筋を作り直した |

- 型の内訳は、全体の配分（tradeoff 70・symptom 60・direct 40）に近くなるようにしました。knowledge は数が少ない（10問）ので入れていません。
- あとで直した問題（3問）と、直さなかった問題（3問）を半々にしました。どちらの問題も、**同じ確認をいまの時点で伏せて通す**ので、直しの有無は比べる結果に入りません（参考として最後に並べます）。

## 2. 比較の相手と、条件をそろえる方法

- **Claude 側**：上の6問の**最初のコミットの版**（`git log --diff-filter=A`）と、そのときの計画。
- **Codex 側**：同じ6問を、観点カードから Codex が作ったもの（新しい ID：`ccarp2612-og-<スキル>-901`）。
- **Codex に渡す資料は、Claude が計画を書いた時点の版にします**（2026-12-15 08:17 の `ba06d79f`）。作問ガイド、`plan/README.md`、`notes/00-exam.md`、`notes/ts/<スキル>.md` がそれです。
  - いまの `plan/README.md` には、12-18・12-19 に足した「現場の話として無理がないか」の6〜13の項目があります。これは、Claude 側の最初の版の欠陥（5.4-001、7.3-001 など）から作った教訓です。いまの版を渡すと、Codex 側だけが答えの一部を知った状態になります。
  - そのため、**同じ知識で筋を作る力**を比べます。Codex が同じ程度なら、いまの確認項目を使う見直し後の流れでは、それ以上が見込めます。
- **まとめ資料の「Question angles」の表は、Codex に渡す版から消します。** 表の1行が、ほぼそのまま計画の筋になっているためです（例：4.6 の3行目が 4.6-003 の筋と選択肢）。表の上の「Do not reuse」の行は、カードの「使わない切り口」に移します。「Typical traps」（誤りの手口の一般的な一覧）は残します。
  - 見直し案の「A」ではまとめ資料も Codex が書きますが、今回はまとめ資料を Claude のものにします（案の「B：筋だけ Codex」と同じ条件）。まとめ資料の質の評価は、今回の範囲の外です。

## 3. 観点カード

スキルごとに1枚、上の計画から次の項目だけを取り出して書きます（`docs/eval-codex-story/cards/<スキル>.md`）。

- 問うこと：計画の `tests` を、原則の1行に縮めたもの（数字・出来事・どの選択肢を何で退けるかは書かない）
- `pattern`、`ask`、`type`（`single`／`dropdown`）、`setting`・`material`
- 使いたい誤りの手口（計画の `wrong[].trap`、ドロップダウンは行の `trap`）
- 守る方針（計画の `avoid` に出てくる G の行の番号）
- 使わない切り口（公式サンプル、同じスキルのほかの問題、CCAR-F・CCDV-F 2612 の題材）

`situation`、選択肢の要点、`avoid` の具体的な事実、`difficulty` は入れません。

## 4. Codex の作業場所と、答えを見せない工夫

- Claude：`~/repos/claude-code-training.claude-eval`（`app/eval-codex-story`、`main` から）
- Codex：`~/repos/claude-code-training.codex-eval`（`content/eval-codex-story`、`app/eval-codex-story` から）。`.env` は `COMPOSE_PROJECT_NAME=claude-cert-quiz-codex-eval`、`WEB_PORT=8011`（Claude 側は `-claude-eval`、`8010`）
- `app/eval-codex-story` で、次を消してコミットします（どちらのブランチも `main` にマージせず、push もしません）。
  - 6問の問題（`data/questions/ccar-p-2612/...`）と計画（`plan/...`）
  - 6問の ID が出てくるレビューの記録・作業メモ（`docs/ccar-p-2612/review/` の該当ファイル、`verdicts.json`・`realism.json` の該当項目、ロードマップ、指示書の該当ファイルなど。消す前に一覧を作ります）
- 作問ガイド・確認項目・まとめ資料を、上の時点の版に置き換えます。
- 指示書には「git の履歴やほかのブランチ（`git log`、`git show main:`）を見ない」と書き、終わったあとにログで、消したファイルや履歴を読んでいないかを確かめます。
- 起動：`CODEX_WORKTREE=~/repos/claude-code-training.codex-eval APP_REF=app/eval-codex-story ./dev codex docs/tasks/codex-eval-001-ccar-p-2612-story.md`（今は動いている Codex はありません）

### Codex への指示書の要点

- 材料：カード、`notes/ts/<スキル>.md`、`notes/00-exam.md`、作問ガイド、`plan/README.md`
- 1問ずつ、まず計画の JSON（今と同じ形。`plan/<分野>/<ID>.json`）を書き、`plan/README.md` の確認項目を上から見る。次に問題を書く。計画と問題を1つのコミットにする
- 新しい ID（`-901`）を使う。同じスキルのほかの問題は読んでよい（題材を重ねないため）
- 大きなファイルは、節ごとに分けて読む（`sed -n` で行の範囲を指定、または `grep -n` で見出しや G の行を探してから読む）。`notes/00-exam.md`（148KB）は丸ごと `cat` しない。Codex はコマンドの長い出力を切り詰めるので、方針（G の行）を読み落とすおそれがあるため（説明のセッションの指摘。`feedback-from-explain.md`）
- 終わったあとにログで、読ませたファイルが切り詰められていないか（`truncated` などの表示や、読んだ行の範囲）も確かめる

## 5. 比べる指標（両方を混ぜ、どちらが作ったかを伏せる）

| 指標 | 方法 |
|---|---|
| 機械的な確認 | `check_ccar_f.py` のエラー・警告の数 |
| 正解を隠して解く役 | 12問を1枚の用紙に混ぜる（`--blind`）。正解率、確信度、`also_defensible` の数 |
| 選択肢だけの解答役 | 同じ12問（`options-only.md`）。当たった数と、当てた理由（表面か原則か） |
| 現場の確認役 | 12問を1枚に混ぜる（`--realism`）。指摘が出た問題は2回目。2回とも出た指摘（`confirmed`）の数と中身 |
| 2問を並べての比較 | 新しいサブエージェント1つに、同じスキルの2問を A／B（無作為）で6組渡す。筋の自然さ、問題文の事実で選択肢が決まるか、難しさ、作風を、組ごとにどちらがよいか（同程度も可）と理由で答えさせる |
| 作風のレビュー（Claude） | `review/README.md` の「6」の観点で12問を見る。Claude は作った側を知っているので、参考の扱いにする |
| 利用量 | Codex：ログの "tokens used"。Claude：サブエージェントのトークン数 |

- `review/realism.json` などの本番の記録には書きません（作業用のフォルダ `.cache/ccar-p-2612/eval-codex-story/` に置く）。
- サブエージェントのモデルは指定せず、重いものは一度に1つ動かします。

## 6. 費用の見込み

| 作業 | 見込み |
|---|---|
| Codex（6問の計画と問題） | 約30万〜60万トークン（今の作問は1バッチ約12万。筋を考えて計画を書く分が増える） |
| Claude のサブエージェント | 解く役・選択肢だけ・現場の確認役（1〜2回）・並べての比較で、合わせて約30万〜50万トークン |
| Claude の本体の会話 | カード6枚、準備、レビュー、報告。CCAR-P の1バッチのレビューより少し多いくらい |

## 7. 報告

`~/repos/handoff-authoring-review/codex-story-eval.md` に、指標ごとの比較、問題ごとの所見、Codex の筋に多かった欠点（カードや確認項目で防げそうか）、利用量、見直し案の「A」で進めてよいか、「B（筋だけ Codex）」にすべきかの判断の材料を書きます。
