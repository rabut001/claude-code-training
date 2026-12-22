# AGENTS.md

このファイルがリポジトリの**正本**です。Claude Code も Codex もここに従います。
（`CLAUDE.md` は `@AGENTS.md` を読み込むだけのファイルです。ルールは必ずここに書いてください。）

## 1. このリポジトリは何か

Anthropic の Claude 認定試験（**CCDV-F**、**CCAR-P**、**CCAR-F**）の練習問題を日本語に訳し、
スマホの空き時間に解ける **PWA（静的Webアプリ）** として GitHub Pages で公開するプロジェクトです。

- 本番の試験は英語なので、アプリでは英語の原文も表示できるようにします。
- CCDV-F と CCAR-P（2026/12/06 以前の試験ガイド）の問題の出典は、MIT ライセンスで公開されている2つの問題集**だけ**です（「3. 問題の出典」を参照）。
- CCAR-F と、CCDV-F・CCAR-P（2026/12/07 以降の試験ガイド）の問題は、公式資料をもとに**このプロジェクトで自作**します（「3-1. 自作の問題」を参照）。

## 2. 分担（並行開発）

| 担当 | 主な作業 | 編集してよい場所 |
|---|---|---|
| **Claude Code** | アプリ本体、データ仕様、検証・ビルドの仕組み、開発環境。自作の問題（「3-1」）の資料の取得・まとめ資料・出題計画・レビュー。和訳の確認 | `app/`、`schema/`、`tools/validate.py`、`tools/build.py`、`tools/fetch_sources.py`、`tools/check_ccar_f.py`、`tests/`、`.github/`、`.claude/`、`Dockerfile`、`compose.yaml`、`dev`、`requirements-dev.txt`、`docs/ccar-f/`・`docs/ccdv-f-2612/`・`docs/ccar-p-2612/`（`authoring-guide.md` を除く）、`data/questions/` の `ja.status`（`checked`・`reviewed` を付けるときだけ。`docs/data-format.md` の「2-2」） |
| **Codex** | 問題の取り込みと和訳。自作の問題の作問 | `data/questions/`、`tools/import_*.py`、`docs/glossary.md`、`docs/tasks/` の自分の作業メモ |
| **ユーザー** | 方針の決定、`main` へのマージ | すべて |

- **担当外のファイルは編集しない**でください。必要なら `docs/tasks/` に依頼を書くか、ユーザーに相談します。
- 次のファイルは**共通の取り決め**です。変える場合は、先にユーザーの承認を得てください。
  - `AGENTS.md`、`docs/data-format.md`、`docs/translation-guide.md`、`docs/ccar-f/authoring-guide.md`、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccar-p-2612/authoring-guide.md`、`schema/`、`data/exams/`、`data/editions.json`

### ブランチ

- Claude Code は `app/<内容>`、Codex は `content/<内容>` というブランチで作業します。
- `main` に直接コミットしません。`main` へのマージはユーザーが行います。
- 1つのブランチでは1つの作業だけを行います（例：`content/import-ccdv-f`、`content/translate-ccdv-f-d2`）。
  例外は自作の問題の量産で、試験ごとに `app/<試験ID>-batches` と `content/<試験ID>-author` を長く使います（「3-1」）。

### 作業フォルダ（git worktree）

Claude Code と Codex は、**git worktree で分けたそれぞれのフォルダ**で作業します。
1つのフォルダでブランチを切り替えると、相手が編集中のファイルが入れ替わってしまうためです。

| フォルダ | ブランチ | 使う人 |
|---|---|---|
| `~/repos/claude-code-training` | `main` | 統合・マージ用（ユーザー） |
| `~/repos/claude-code-training.claude` | `app/*` | Claude Code |
| `~/repos/claude-code-training.codex` | `content/*` | Codex |
| `~/repos/claude-code-training.claude-<分野>`、`~/repos/claude-code-training.codex-<分野>` | `app/<試験ID>-<分野>`、`content/<試験ID>-author-<分野>` | 自作の問題を分野ごとに並行して作るとき（「3-1」） |

worktree は、統合用のフォルダで次のように作ります。

```bash
git worktree add ../claude-code-training.claude -b app/<内容> main
git worktree add ../claude-code-training.codex -b content/<内容> main
```

- **自分の worktree の中だけで作業します。** 統合用のフォルダや相手の worktree のファイルは編集しません。統合用のフォルダでブランチを切り替えることもしません。
- 1つのブランチは、1つの worktree でしかチェックアウトできません。新しい作業を始めるときは、自分の worktree の中で新しいブランチを作ります（`git switch -c content/<内容> main`）。
- 作業を始めるとき、また `main` が更新されたときは、自分のブランチに `main` を取り込みます（`git merge main`）。
- 作業が一段落したら `docs/tasks/` の指示書に状況を書き、ユーザーにマージを依頼します。マージは統合用のフォルダで行います。
- `.cache/`（元リポジトリの clone、PDF など）と `app/data/` は worktree ごとに別々です。必要な worktree の中に置きます。
- 不要になった worktree は `git worktree remove <フォルダ>` で削除します（フォルダを直接消さない）。

#### Docker を worktree ごとに分ける

`./dev serve` を複数の worktree で同時に動かすと、コンテナの名前とポートがぶつかります。
そこで、各 worktree の直下に `.env`（git の管理対象外）を置いて分けます。コンテナのイメージは共通なので、作り直す必要はありません。

| worktree | `.env` の中身 |
|---|---|
| `.claude` | `COMPOSE_PROJECT_NAME=claude-cert-quiz-claude` と `WEB_PORT=8000` |
| `.codex` | `COMPOSE_PROJECT_NAME=claude-cert-quiz-codex` と `WEB_PORT=8001` |
| 分野ごとの worktree | `COMPOSE_PROJECT_NAME=claude-cert-quiz-<フォルダ名の末尾>` と、ほかと重ならない `WEB_PORT` |
| 統合用 | 置かない（既定の `claude-cert-quiz`、8000番。`.claude` と同時に serve しない） |

#### Codex の設定（実行制限）

worktree でコミットすると、git は統合用フォルダの `.git`（`~/repos/claude-code-training/.git`）に書き込みます。
Codex の実行制限で書き込める場所が起動フォルダの中だけになっていると、コミットが失敗します。
その場合は、Codex の設定で書き込み可能な場所に `~/repos/claude-code-training/.git` を追加してください。

## 3. 問題の出典（ユーザーが決定済み。勝手に増やさない）

| 試験（試験ID） | 対応する試験ガイド | 出典 | commit | 問題数 | ライセンス | IDの略号 |
|---|---|---|---|---|---|---|
| CCDV-F（`ccdv-f`） | 2026/12/06 以前 | [Breeganzo/CCDV-F-Preparation](https://github.com/Breeganzo/CCDV-F-Preparation) | `f3f7759c4fff3244ff88ae9bafeb1a2a72890180` | 180 | MIT | `bz` |
| CCAR-P（`ccar-p`） | 2026/12/06 以前 | [bajor/claude-architect-professional-quiz](https://github.com/bajor/claude-architect-professional-quiz) | `05b068db2529b69ea76a2104dae0fd4c197d4d98` | 228 | MIT | `bj` |

- 試験ガイドが改訂されたら、**版ごとに別の試験**として扱います（試験IDも問題データも別。`docs/data-format.md` の「4-1」）。
  いまある試験の ID と問題 ID は変えません。新しい版の出典は、ユーザーが決めてからこの表（自作の場合は「3-1」の表）に足します。

- 取り込むときは、必ず上の commit を使ってください（`git checkout <commit>`）。
- clone 先は `.cache/upstream/`（git の管理対象外）にします。
- 問題の著作権表示は `NOTICE.md` にあります。出典を増やしたら `NOTICE.md` も更新が必要です。

### 3-1. 自作の問題（CCAR-F、CCDV-F・CCAR-P 2026/12/07 以降）

次の試験には、条件を満たす既存の問題集がないため、**公式資料をもとに英語の問題を自作**し、そのあとは他の試験と同じルールで和訳します。

| 試験（試験ID） | 対応する試験ガイド | 問題数 | IDの略号 | 資料のフォルダ | 流れと進み具合 |
|---|---|---|---|---|---|
| CCAR-F（`ccar-f`） | v1.2（次の改訂は未定。問題は v1.1 をもとに作成。`docs/tasks/claude-006-ccar-f-v1.2.md`） | 180 | `og` | `docs/ccar-f/` | `docs/tasks/claude-001-ccar-f-roadmap.md` |
| CCDV-F（`ccdv-f-2612`） | v1.1（2026/12/07 以降） | 180 | `og` | `docs/ccdv-f-2612/` | `docs/tasks/claude-003-ccdv-f-2612-roadmap.md` |
| CCAR-P（`ccar-p-2612`） | v1.1（2026/12/07 以降） | 180 | `og` | `docs/ccar-p-2612/` | `docs/tasks/claude-004-ccar-p-2612-roadmap.md` |

以下の `<資料のフォルダ>` は、上の表の「資料のフォルダ」です。

- 根拠にしてよいのは**公式資料だけ**です：その試験の試験ガイド（上の表の版）、Anthropic の公式ドキュメント（Claude Code、Agent SDK、Claude API）、MCP の仕様、Anthropic のエンジニアリング記事と研究記事（anthropic.com の engineering と research）。
  使う資料は `<資料のフォルダ>/sources.md` の台帳に載せ、`.cache/<試験ID>/sources/` に取得します。
  取得は `tools/fetch_sources.py` で行い、資料は同時に作られる `chunks/` のファイルを索引（`index/`）から選んで読みます（読み方の決まりは `docs/ccar-f/batches.md` の「7」）。
- 正解は**試験ガイドに合わせます**。現行のドキュメントとの違いは、書き換えずに `<資料のフォルダ>/notes/` に記録します。
- 試験ガイドのサンプル問題は、作風を調べるためだけに使います。アプリには入れず、言い回しが似た問題も作りません。
- 第三者の問題集・対策サイト・wiki（ライセンスが MIT 以外のものを含む）は、作問の材料にしません。参考にするのは作り方だけで、文章は持ち込みません。
  古い版の試験の問題（取り込んだ問題集）も、新しい版の作問の材料にしません。
- 作業の分担：資料の取得・まとめ資料・出題計画・レビューは Claude Code、作問は Codex です。作問の決まりは `<資料のフォルダ>/authoring-guide.md`（共通の取り決め）に従います。
- Claude Code は、レビューのために Codex の worktree を**読むだけ**です。レビューの結果は `<資料のフォルダ>/review/` に書きます。
- 試作のあとの量産は、`docs/ccar-f/batches.md` の手順で、TS（またはスキル）ごとのバッチに分けて進めます。
  - Claude Code が指揮役になり、Codex を `./dev codex <指示書>` で起動します（ユーザーを介さずに受け渡す）。
  - 計画・作問・判定は1問ずつコミットします。利用枠の上限で止まっても、続きから再開できるようにするためです。
  - Codex は `content/<試験ID>-author` で作業し、各バッチの最初に `app/<試験ID>-batches` を取り込みます（ほかの `app/*` は取り込みません）。
  - 分野ごとに並行して作るときは、Claude が `app/<試験ID>-<分野>`、Codex が `content/<試験ID>-author-<分野>`（または `content/<試験ID>-author`）を、それぞれ別の worktree で使います。Codex が取り込むのは、指示書の「取り込むブランチ」に書いた1つの `app/*` だけです。分野が終わったら、Claude が `app/<試験ID>-<分野>` を `app/<試験ID>-batches` にマージします（手順は `<資料のフォルダ>/batches.md`）。

### 使ってはいけないもの

- **Udemy などの有料教材**：利用規約で複製・改変が禁止されています。
- **「dumps」「real exam questions」をうたう教材**：本番問題の流出物であれば、受験者の秘密保持契約（NDA）に違反します。
- **ライセンス表記のない問題集**：アプリを公開するので使えません。
- 品質の基準（正解の選択肢の長さや位置に偏りがないことなど）を満たさない問題集は使いません。

## 4. フォルダ構成

```
AGENTS.md              正本（このファイル）
CLAUDE.md              @AGENTS.md の1行だけ
LICENSE                このアプリの MIT ライセンス（コード・ドキュメント・自作の問題（「3-1」）の英文・和訳・補足）
NOTICE.md              このアプリと元の問題集の著作権表示とライセンス文（自作の問題（「3-1」）は、このアプリのライセンス）
docs/
  data-format.md       問題データの仕様（共通の取り決め）
  translation-guide.md 和訳のルール（共通の取り決め）
  glossary.md          訳語の対応表（Codex が育てる）
  tasks/               作業指示書と作業メモ
  ccar-f/              CCAR-F の自作の問題を作るための資料（「3-1」）
    authoring-guide.md 作問の決まり（共通の取り決め）
    sources.md         公式資料の台帳
    notes/             まとめ資料（試験全体の 00-exam.md、シナリオごとの scenarios/s<N>.md、TS ごとの ts/<TS>.md）
    plan/              出題計画（1問1ファイルの <分野>/<問題ID>.json と、TS ごとの目標の targets.json）
    batches.md         量産の手順（バッチ、Codex の起動、止まったときの再開）
    review/            レビューの記録（判定の一覧は verdicts.json）
  ccdv-f-2612/         CCDV-F（2026/12/07 以降）の自作の問題を作るための資料（「3-1」）。ccar-f/ と同じ構成（シナリオの資料はない）
  ccar-p-2612/         CCAR-P（2026/12/07 以降）の自作の問題を作るための資料（「3-1」）。ccdv-f-2612/ と同じ構成
schema/                JSON Schema（仕様をまとめた参考資料。検証の正本は tools/validate.py）
data/
  exams/<exam>.json    試験の情報（問題数、時間、分野と配分）
  editions.json        試験の版を確かめた日（全試験で1つ。docs/data-format.md の「4-3」）
  questions/<exam>/<domain>/<id>.json   1問1ファイル
tools/
  validate.py          データの検証
  build.py             data/ から app/data/ を生成
  import_*.py          元リポジトリからの取り込み
  fetch_sources.py     自作の問題の公式資料の取得（docs/<資料のフォルダ>/sources.md の台帳から。--exam で試験を指定）
  check_ccar_f.py      CCAR-F の出題計画と自作の問題の確認、進み具合の集計
tests/fixtures/        アプリ開発用のサンプル問題
app/                   PWA 本体（app/data/ は生成物。手で編集しない）
.github/workflows/     GitHub Pages への公開
Dockerfile、compose.yaml、dev、requirements-dev.txt   開発用コンテナ（「5. 開発環境とコマンド」）
.cache/                作業用ファイル（元リポジトリの clone、PDF など。git の管理対象外）
.env                   worktree ごとの Docker の設定（git の管理対象外。「作業フォルダ（git worktree）」）
```

## 5. 開発環境とコマンド

**作業は Linux（WSL）上で行い、Python・PDF の処理・開発サーバーは Docker コンテナの中で動かします。**
コンテナは `./dev` から使います。git・gh・Claude Code・Codex は Linux 側のものを使います。

| ツール | 置き場所 |
|---|---|
| Python 3.12、poppler-utils（PDF の読み取り）、Playwright + Chromium（ブラウザでのテスト） | コンテナ（`Dockerfile`） |
| Docker / Docker Compose、git、gh、Claude Code、Codex | Linux |

```bash
./dev check                                        # テスト → 検証 → ビルド（コミット前に必ず実行。CI と同じ内容）
./dev validate                                     # data/ を検証する
./dev validate --questions tests/fixtures/questions   # サンプル問題を検証する
./dev validate --strict-counts                     # 問題数が出典どおりかも確認する
./dev build                                        # app/data/ を生成する
./dev build --questions tests/fixtures/questions   # サンプル問題でビルドする
./dev test                                         # validate.py / build.py のテスト
./dev serve                                        # http://localhost:8000 でアプリを確認する
./dev pdf .cache/guide.pdf .cache/guide.txt        # PDF をテキストにする
./dev py tools/check_ccar_f.py                     # CCAR-F の出題計画と自作の問題を確かめる
./dev py tools/import_bajor.py                     # 任意の Python スクリプトを実行する
./dev help                                         # すべてのコマンド
```

- コンテナからはリポジトリの中しか見えません。PDF などの作業用ファイルは `.cache/`（git の管理対象外）に置きます。
- 初回は、イメージを作るのに数分かかります（`./dev image` で作り直せます）。
- Python のパッケージを Linux 側に `pip install` しないでください。必要なら `requirements-dev.txt` に追加します（Claude Code の担当）。
- **`docker` が使えない環境の場合**（Codex の実行制限など）に限って、`tools/` のスクリプトを Linux 側の `python3` で直接実行してかまいません（標準ライブラリだけで動き、Python 3.10 以上が対象です）。
  例：`python3 tools/validate.py`、`python3 -m unittest discover -s tests`。ブラウザでのテストはコンテナでしか動きません。

## 6. 守ること

- コミットする前に `./dev check` を通してください。エラーが残ったままコミットしません。
- `app/data/` は生成物です。git で管理せず、GitHub Actions が公開のたびに作ります。
- 問題の **ID は一度決めたら変えません**（アプリの学習記録のキーになっているため）。
- 英語の原文（`en`）は**元の問題集のまま**にします。誤りを見つけても書き換えず、`docs/tasks/` に報告してください。
  ただし、自作の問題（「3-1」）の `en` はこのプロジェクトで書いた文章なので、レビューを通して直してかまいません。
- 原文の説明が足りない・紛らわしい問題には、`supplement`（このアプリの作成者による補足）を書けます。原文や和訳の中には補足を混ぜません。補足の文面は、ユーザーの確認を得てから書きます（`docs/data-format.md` の「2-4」）。
- 和訳（`ja`）は `docs/translation-guide.md` に従います。
- 和訳の状態（`ja.status`）は `todo` → `draft` → `checked` → `reviewed` の順に進みます。アプリに和訳を出すのは `checked` と `reviewed` だけです（`docs/data-format.md` の「2-2」）。
- 本番の試験問題を思い出して書いたものや、他の問題集から持ってきた問題を混ぜてはいけません。
- 外部に公開・送信する操作（push、リポジトリの設定変更など）は、ユーザーの指示があるときだけ行います。

## 7. 作業の受け渡し

- 作業指示は `docs/tasks/<担当>-<番号>-<内容>.md` に書きます（例：`codex-001-import.md`）。
- 指示書の冒頭にある「状態」を、作業の進み具合に合わせて更新してください（`未着手` → `作業中` → `完了`）。
- 終わったら、指示書の末尾の「作業メモ」に、やったこと、問題数、気づいたこと（元データの誤りなど）を書きます。
