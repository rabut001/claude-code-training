# CCAR-P（2026/12/07 以降）の量産の手順（バッチ）

試作と、そのあと残りの問題を作るときの進め方です（`docs/tasks/claude-004-ccar-p-2612-roadmap.md` の工程4〜8）。
計画の作り方は `plan/README.md`、作問の決まりは `authoring-guide.md` にあります。レビューは、CCAR-F の手順（`docs/ccar-f/review/README.md`）を使い、記録はこの試験の `review/` に置きます。
この手順は CCDV-F 2612 の量産の手順（`docs/ccdv-f-2612/batches.md`）をそのまま使い、試験IDと分野の順番、ドロップダウンの問題の扱い（「2」）だけを変えています。もとは CCAR-F の量産の手順（`docs/ccar-f/batches.md`）です。CCAR-F で起きたことを理由に書いた項目は、そのまま残しています。
ここには、**それらをどの単位で、どの順に、誰が動かすか**を書きます。

ねらいは2つです。

- **利用枠が上限に達しても、やり直しを作業中の1問に収める。** 進み具合はすべて git に置き、会話の記憶に頼らない。
- **Claude と Codex が、ユーザーを介さずに作業を受け渡す。** Claude が指揮役になり、Codex を `./dev codex` で起動する。

## 1. 単位

| 単位 | 中身 | 目安 |
|---|---|---|
| **バッチ** | 1つのスキル（TS）の問題（足りない分）。名前は `b01`、`b02` … と通し番号 | 4〜7問 |
| **コミット** | 1問の計画、1問の作問、1問の判定 | 1問 |

- 計画・作問・判定は、**1問終わるたびにコミット**します。上限で止まっても、失うのはそのとき書いていた1問だけです。
- 進み具合は `./dev author-status ccar-p-2612` で見ます（「3」）。会話や作業メモから推し量りません。

## 2. 配分と順番

- スキルごとの問題数は `plan/targets.json` にあります。シナリオはなく、計画の1問ごとに現場（`setting`）と材料（`material`）を決めます。偏りは `check_ccar_f.py --exam ccar-p-2612` が警告します（`plan/README.md`）。
- 分野ごとに進めます。順番は、試作をした D3 のあと、D1 → D2 → D4 → D5 → D6 → D7 です（D3 の残りのスキルは D3 のまとめ資料を書いたあと、試作のすぐ後に進める）。
  1. Claude が、その分野のまとめ資料（`notes/ts/<スキル>.md`）を書く。
  2. ガイドと現行ドキュメントの差への方針を決める（工程3）。CHANGED と INVERTED はユーザーが決める。EXTENDED と GUIDE-ONLY は、Claude が作問ガイドの「3-2」に沿って決めて記録し、ユーザーには聞かない（2026-12-12 にユーザーと決めた）。
  3. スキルごとにバッチを回す（「3」）。Codex が作問している間に、Claude は次のスキルの計画やレビュー、次の分野のまとめ資料を進める。
- **ドロップダウンの問題**（作問ガイドの「4-6」）は、全体で約13問です（`targets.json` の `dropdown`）。段階・主体の問題は、処理の流れと受け持ちを扱うスキル（1.1、1.2、1.3、1.4、5.1、5.4 など）に集まってよく、1つのスキルに置く数は制限しません（`plan/README.md` の「ドロップダウンの問題」）。計画を書くときに `./dev py tools/check_ccar_f.py --exam ccar-p-2612 -q` の「ドロップダウン」の行を見て、形ごとの数と6行の問題の数を確かめます。
- 型（`pattern`）の配分は、全体で `targets.json` の `patterns` に合わせます。`./dev author-status ccar-p-2612` の前に `./dev py tools/check_ccar_f.py --exam ccar-p-2612 -q` で「型」の行を見て、足りない型を優先します。

## 3. 流れ

```
Claude: [b01 計画] [b02 計画]   [b01 レビュー] [b03 計画]   [b02 レビュー] ...
Codex :            [b01 作問]   [b02 作問]     [b01 直し]   [b03 作問] ...
```

### ブランチ

| ブランチ | worktree | 中身 | 使い方 |
|---|---|---|---|
| `app/ccar-p-2612-batches` | `.claude` | まとめ資料、計画、Codex への指示書、レビューの記録、`review/verdicts.json` | Claude がコミットする。問題は入らないので、いつ `main` にマージしてもよい |
| `content/ccar-p-2612-author` | `.codex` | 問題（`data/questions/ccar-p-2612/`）と、指示書の作業メモ | Codex がコミットする。**レビューが終わるまで `main` にマージしない** |

- worktree は同じ `.git` を共有しているので、push しなくても互いのブランチが見えます。受け渡しは、このブランチとコミットだけで行います。
- Codex は、各バッチの最初に `git merge app/ccar-p-2612-batches` をします（ほかの `app/*` は取り込みません）。指示書に「取り込むブランチ」があれば、`app/ccar-p-2612-batches` の代わりにそのブランチを取り込みます（「分野ごとに並行して作るとき」）。

### 分野ごとに並行して作るとき

ユーザーの指示で、分野ごとに別のブランチと worktree を使って並行して進めることがあります（D4 と D5 から。D6 と D7 も同じ。2026-12-14）。

| 分野 | Claude のブランチ（worktree） | Codex のブランチ（worktree） | 指示書の番号 | バッチの名前 |
|---|---|---|---|---|
| D4 | `app/ccar-p-2612-d4`（`~/repos/claude-code-training.claude-d4`） | `content/ccar-p-2612-author`（`~/repos/claude-code-training.codex`） | `codex-170`〜`199` | `b50`〜`b69` |
| D5 | `app/ccar-p-2612-d5`（`~/repos/claude-code-training.claude-d5`） | `content/ccar-p-2612-author-d5`（`~/repos/claude-code-training.codex-d5`） | `codex-200`〜`229` | `b70`〜`b89` |
| D6 | `app/ccar-p-2612-d6`（`~/repos/claude-code-training.claude-d6`） | `content/ccar-p-2612-author`（`~/repos/claude-code-training.codex`） | `codex-230`〜`249` | `b90`〜`b99` |
| D7 | `app/ccar-p-2612-d7`（`~/repos/claude-code-training.claude-d7`） | `content/ccar-p-2612-author-d7`（`~/repos/claude-code-training.codex-d7`） | `codex-250`〜`269` | `b100`〜`b109` |

- 指示書には「ブランチ」「作業フォルダ」をその分野のものにし、「取り込むブランチ：`app/ccar-p-2612-d<N>`」の行を足します。
- Claude は、Codex を `APP_REF=app/ccar-p-2612-d<N> CODEX_WORKTREE=<Codex の worktree> ./dev codex <指示書>` で起動し、進み具合を `AUTHOR_REF=<Codex のブランチ> ./dev author-status ccar-p-2612` で見ます（Codex が `.codex` の分野（D4・D6）は `AUTHOR_REF` を付けなくてよい）。
- Codex は、それぞれの worktree で**一度に1つ**です。D4 と D5、D6 と D7 の Codex は同時に動いてかまいません。`content/ccar-p-2612-author`（`.codex`）は、作風の確認の直しにも使うので、`pgrep -af "codex exec"` で同じ worktree の Codex が動いていないことを確かめてから起動します。
- 共有のファイル（`notes/00-exam.md` の「7」、`notes/README.md`、`review/verdicts.json`、`plan/README.md`、ロードマップ）は、それぞれのブランチで編集してかまいません。分野が終わったら、Claude が `app/ccar-p-2612-d<N>` を `app/ccar-p-2612-batches` にマージし、ぶつかった行は両方を残します（`verdicts.json` は両方の判定を合わせ、JSON として読めることを確かめる）。
- `plan/README.md` の確認項目は、両方の分野に効くので、足したらもう一方のセッションにも伝えます。
- 2つの content ブランチは、レビューが終わったあとにユーザーが `main` にマージします（同じ問題ファイルは触らないので、ぶつかるのは作業メモくらいです）。
- Claude は Codex の worktree を**読むだけ**です。問題は `git archive` で取り出して見ます（`./dev author-status ccar-p-2612` とレビューの手順が行います）。
- 指示書（`docs/tasks/codex-*.md`）は Claude が `app/ccar-p-2612-batches` で作り、Codex が `content/ccar-p-2612-author` で状態と作業メモを書きます。**Claude は、出したあとの指示書を書き換えません**（取り込みでぶつからないように）。直すことがあれば、新しい指示書を出します。

### Claude の手順（指揮役）

1回ごとに `./dev author-status ccar-p-2612` を見て、次のどれかを行います。Codex を動かすのは**一度に1つ**、Claude の重いサブエージェントも**一度に1つ**です（並べても上限までに進む量は増えず、止まったときに失う作業が増えるため）。

1. **計画**：足りない TS を1つ選び、`plan/README.md` の確認をしながら計画を書く。1問書くたびに `./dev check` と `./dev py tools/check_ccar_f.py --exam ccar-p-2612 -q` を通してコミットする（`check_ccar_f.py` だけでは足りない。計画が増えるとテストが落ちることがあり、Codex の `./dev check` が止まる。CCAR-F の b01 の codex-012 で起きた）。サブエージェントに任せるときも、1つのサブエージェントは1つの TS だけを受け持ち、1問ごとにコミットさせる。
2. **作問を頼む**：計画済みで未作問の問題を1バッチにまとめ、指示書（「6」のひな形）を `docs/tasks/codex-<番号>-ccar-p-2612-<バッチ>.md` に書いてコミットする。そのあと、Codex を起動する。

   ```bash
   ./dev codex docs/tasks/codex-<番号>-ccar-p-2612-<バッチ>.md
   ```

   Bash の `run_in_background` で起動すると、終わったときに通知が来ます。待つ間は、次の計画かレビューを進めます。
3. **レビュー**：作問済みで未レビューの問題を、CCAR-F の `docs/ccar-f/review/README.md` の手順でバッチごとに見る。正解を隠して解くのはバッチでまとめて行い、判定は**1問ずつ** `review/<バッチ>.md` と `review/verdicts.json` に書いてコミットする。`verdicts.json` には、レビューした問題の sha256 を書く（`./dev py tools/check_ccar_f.py --exam ccar-p-2612 --questions <取り出したフォルダ> --sha <ID>`。`ja` と `supplement` は除いて計算する）。
   - レビューやユーザーの確認で、補足（`supplement`）があったほうがよいと決まった問題は、`review/supplements.md` に文面の案を書き、ユーザーに確かめてもらう。補足は和訳の工程で Codex が書く。
4. **直しを頼む**：「直す」の問題があれば、修正の指示書（`codex-<番号>-ccar-p-2612-<バッチ>-fix<回>.md`）を出して Codex を起動する。Codex が `en` などを直すと sha256 が変わり（和訳では変わらない）、`./dev author-status ccar-p-2612` に「再レビュー」と出る。
5. **ユーザーに見てもらう問題を選ぶ**：最初の2バッチは全問、それ以降は合格した問題の約1割（無作為）と判断が割れた問題を、`verdicts.json` で `"user": "pending"` にする。作業は止めずに続け、溜まったところでまとめて見てもらう。ユーザーが了承したら `"ok"`、指摘があれば `"ng"` にして直しに回す。

### Codex の手順

`./dev codex` で起動されたときも、ユーザーが直接頼んだときも、同じです。

1. 指示書の「作業フォルダ」（ふつうは `~/repos/claude-code-training.codex`）に `cd` し、`git status` で未コミットの変更がないかを見る。
   - **同じ指示書の前回の実行が残した変更**（その指示書の作業メモに「再開位置」などとして書いてあるもの）は、止まる理由にしません。指示書の「前提」にある「変更がないこと」は最初の実行のための条件で、再開のときは作業メモの再開位置から続けます。
   - 作業メモにない未コミットの変更があるときだけ、何も変えずに止めて、そう書きます。
   - 前の実行が途中で止まって、**コミットされていない問題ファイル**が残っていたら、それは書きかけです。新しいファイルなら削除し、コミット済みのファイルの書きかけの直しなら、指示書と計画に沿って書き直します（`git restore` は実行ルールで許可されていないので使いません）。
2. 指示書に「最初の1回だけ」があれば、それを行う。そのあと `git branch --show-current` が指示書の「ブランチ」（ふつうは `content/ccar-p-2612-author`）であることを確かめる。
3. `git merge --no-edit app/ccar-p-2612-batches` で、計画と指示書を取り込む。指示書に「取り込むブランチ」があれば、代わりにそのブランチを取り込む。
4. 指示書を読み、「状態」を `作業中` にする。
   - 指示書の「材料」に挙げたファイルを読みます（作問ガイド、`notes/00-exam.md`、スキルの `notes/ts/<TS>.md`、表にある問題の計画 `plan/<分野>/<問題ID>.json`）。
5. 指示書の表の順に、1問ずつ作る。
   - **すでにコミットされている問題は飛ばします**（止まったあとの再開）。直しの指示書では、レビューの記録で指摘された問題だけを直します。
   - 1問できたら確認を通し、**その1問だけをコミット**します（例：「CCAR-P 2612 b01：ccarp2612-og-3.2-005 を作る」）。

     ```bash
     ./dev validate
     ./dev py tools/check_ccar_f.py --exam ccar-p-2612
     ./dev check
     ```

   - **`./dev` と `git add`・`git commit`・`git merge` は、1行に1つずつ単独で実行します。** 実行ルールはコマンドの先頭で判定するので、`cp … && ./dev …` や `git add … && git commit …` のようにつなぐと、制限の中で動いて失敗します。
   - `.cache/ccar-p-2612/sources/S01.txt` がなければ、最初に `./dev py tools/fetch_sources.py --exam ccar-p-2612 S01` で取得します（公式サンプルとの言い回しの重なりを確かめるため）。
6. 全部できたら、`./dev check`（または `python3 -m unittest discover -s tests && python3 tools/validate.py && python3 tools/build.py`）を通し、作業メモと「状態」（`完了`）を書いてコミットする。
7. push はしない。最後の返事に、作った問題、残った警告、計画への申し送りを短く書く（Claude はこれを読みます）。

- 計画どおりに作れない問題は、作らずに作業メモに書き、次の問題に進みます。
- 変更してよいのは `data/questions/ccar-p-2612/` と、指示書の「状態」と「作業メモ」だけです。

## 4. Codex の起動（`./dev codex`）

`./dev codex <指示書>` は、Linux 側の `codex exec` を Codex の worktree で動かします（コンテナは使いません）。

- 作業フォルダ：`../claude-code-training.codex`（`CODEX_WORKTREE` で変えられる）
- 実行制限：**ユーザーの Codex の設定のまま**です。`./dev codex` は実行制限のオプションを何も足しません。Claude は Codex の設定を作ったり書き換えたりしません。
  - 既定の実行制限（workspace-write）では、Codex は自分の worktree の git 領域（`.git/worktrees/claude-code-training.codex/`）に書き込めず、Docker も使えません（CCAR-F の b01 で確認。`docs/ccar-f/review/b01.md`）。
  - そこでユーザーが、Codex の実行ルールで、必要なコマンドだけを制限の外で動かせるようにしています。ルールは、全体の `~/.codex/rules/default.rules`（`./dev …`、`git add`、`git commit`、`git merge` など）と、リポジトリの `.codex/rules/default.rules`（`main` で管理。`git switch`、`git fetch`、`git pull`、`git merge`、`docker compose`、`./dev` など）の2か所にあります（2026-12-11 に確認。リポジトリの分は、ユーザーが worktree の未追跡のファイルから `main` に移した）。
  - ルールにないコマンド（`git restore`、`git reset`、`git stash` など）は失敗します。Codex の手順は、これらを使わずに済むように書きます。新しく必要になったら、ユーザーに頼みます。Claude は Codex の設定を作ったり書き換えたりしません。
- 記録：`.cache/ccar-p-2612/codex/<指示書の名前>-<日時>.log`（全体）と `.last.md`（最後の返事）
- 終了コードは `codex exec` のもの。0 以外なら、ログの末尾を見て理由（利用枠、エラー）を確かめる

## 5. 利用枠の上限で止まったとき

| 止まったもの | 残るもの | 再開のしかた |
|---|---|---|
| Claude（計画・レビューの途中） | コミット済みの計画と判定。走っている Codex はそのまま最後まで進む | `git status` で未コミットの変更を見る（書きかけの1問は捨てるか書き終える）。`pgrep -af "codex exec"` で Codex がまだ動いているかを見る。`./dev author-status ccar-p-2612` から続ける |
| Codex（作問の途中） | コミット済みの問題 | `codex exec` が 0 以外で終わり、ログに理由が出る。Claude は、時間をおいて**同じ指示書で** `./dev codex` をもう一度動かす。Codex はコミット済みの問題を飛ばして続ける |
| 両方 | コミット済みのもの | 上の2つを順に行う |

- 再開に必要なことは、すべて git と `.cache/ccar-p-2612/codex/` のログにあります。会話の履歴がなくても再開できます。
- Codex が同じ理由で2回続けて止まったら、Claude は起動をやめて、ユーザーに知らせます。

## 6. 指示書のひな形（作問）

````markdown
# codex-<番号>：CCAR-P 2612 の問題を作る（<バッチ>：スキル <TS>）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-<TS>-<連番>` | `plan/d<N>/ccarp2612-og-<TS>-<連番>.json` | `<setting>` | `<material>` | `<pattern>` | ? | `<ask>` |

- 置き場所：`data/questions/ccar-p-2612/d<N>/`
- 材料：表の計画、`authoring-guide.md`、`notes/00-exam.md`、`notes/ts/<TS>.md`
- （このバッチで特に気をつけること。なければ「なし」）

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-<TS>-<連番>` | | |
````

修正の指示書は、「やること」の表を「直す問題（問題ID と、レビューの記録 `review/<バッチ>.md` の見出し）」に変え、直す回数（1回目／2回目）を書きます。
