# AGENTS.md

このファイルがリポジトリの**正本**です。Claude Code も Codex もここに従います。
（`CLAUDE.md` は `@AGENTS.md` を読み込むだけのファイルです。ルールは必ずここに書いてください。）

## 1. このリポジトリは何か

Anthropic の Claude 認定試験の練習問題を日本語に訳し、
スマホの空き時間に解ける **PWA（静的Webアプリ）** として GitHub Pages で公開するプロジェクトです。
対象の試験は「3. 試験の一覧と、問題の出典」の表にあります。

- 本番の試験は英語なので、アプリでは英語の原文も表示できるようにします。
- 問題には、MIT ライセンスの問題集から**取り込んだ問題**（「3」）と、公式資料をもとに**自作した問題**（「3-1」）があります。
- **「最新の〇〇の問題を作って」と頼まれたとき、新しい試験や改訂に対応するときは、`docs/authoring/README.md` から始めます。** 作成中の試験の続きは、「3」の表の「見るもの」から始めます。

## 2. 分担（並行開発）

| 担当 | 主な作業 | 編集してよい場所 |
|---|---|---|
| **Claude Code** | アプリ本体、データ仕様、検証・ビルドの仕組み、開発環境。自作の問題の資料・まとめ資料・計画・**英文・直し**と、レビューの指揮・判定・記録（「3-1」）。和訳の確認 | `app/`、`schema/`、`tools/`（`import_*.py` を除く）、`tests/`、`.github/`、`.claude/`、`.agents/`、`Dockerfile`、`compose.yaml`、`dev`、`requirements-dev.txt`、`docs/authoring/`、`docs/<試験ID>/`、`docs/tasks/`、自作の問題の `ja` 以外（`data/questions/<試験ID>/`、`data/doc-gaps/`）、`ja.status`（`checked`・`reviewed` を付けるときだけ。`docs/data-format.md` の「2-2」） |
| **Codex** | 問題の取り込みと**和訳**。自作の問題のレビューの一部（「3-1」。**答えを返すだけで、ファイルは書かない**） | `data/questions/` と `data/doc-gaps/` の `ja`、取り込んだ問題、`tools/import_*.py`、`docs/glossary.md`、`docs/tasks/` の自分の作業メモ |
| **ユーザー** | 方針の決定、`main` へのマージ | すべて |

- この分担は、次に作る試験（CCDV-P）からのものです。**過去の3試験（`ccar-f`、`ccdv-f-2612`、`ccar-p-2612`）の問題を直すときは、その試験の `docs/<試験ID>/batches.md` の分担に従います**（英文を書いて直すのは Codex）。
- **担当外のファイルは編集しない**でください。必要なら `docs/tasks/` に依頼を書くか、ユーザーに相談します。
- 次のファイルは**共通の取り決め**です。変える場合は、先にユーザーの承認を得てください（Claude が案を書きます）。
  - `AGENTS.md`、`docs/data-format.md`、`docs/translation-guide.md`、`docs/authoring/authoring-guide.md`、`docs/<試験ID>/authoring-guide.md`（過去の3試験だけにある）、`schema/`、`data/exams/`、`data/editions.json`
  - 試験を足すときの `data/exams/<試験ID>.json` と「3」の表の1行は、その試験の取り決めの承認（`docs/authoring/README.md` の関門①）にまとめて含めます。「3」の表の「状態」と「見るもの」は、承認なしで直してかまいません。
- `docs/authoring/` のほかの手順書とひな形、スキル（本体は `docs/authoring/skills/`。`.claude/skills/` と `.agents/skills/` はそこへのリンク）、サブエージェントの定義（`.claude/agents/`）は、Claude Code が直してかまいません。Codex は読むだけです。

### ブランチ

- Claude Code は `app/<内容>`、Codex は `content/<内容>` というブランチで作業します。
- `main` に直接コミットしません。`main` へのマージはユーザーが行います。
- 1つのブランチでは1つの作業だけを行います（例：`content/import-ccdv-f`、`content/translate-ccdv-f-d2`）。
  例外は自作の問題の量産で、試験ごとに `app/<試験ID>-batches` と `content/<試験ID>-translate` を長く使います（「3-1」）。

### 作業フォルダ（git worktree）

Claude Code と Codex は、**git worktree で分けたそれぞれのフォルダ**で作業します。
1つのフォルダでブランチを切り替えると、相手が編集中のファイルが入れ替わってしまうためです。

| フォルダ | ブランチ | 使う人 |
|---|---|---|
| `~/repos/claude-code-training` | `main` | 統合・マージ用（ユーザー） |
| `~/repos/claude-code-training.claude` | `app/*` | Claude Code |
| `~/repos/claude-code-training.codex` | `content/*` | Codex |
| `~/repos/claude-code-training.claude-<分野>`、`~/repos/claude-code-training.codex-<分野>` | `app/<試験ID>-<分野>`、`content/<試験ID>-translate-<分野>` | 自作の問題を分野ごとに並行して作るとき（「3-1」） |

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

## 3. 試験の一覧と、問題の出典（ユーザーが決定済み。勝手に増やさない）

試験を足したら、この表に1行足します。`AGENTS.md` のほかの所は直さずに済むように書いてあります。

| 試験（試験ID） | 対応する試験ガイド | 状態 | 問題 | 見るもの |
|---|---|---|---|---|
| CCAR-F（`ccar-f`） | v1.1 | 公開済み | 自作180問 | `docs/ccar-f/`、`docs/tasks/claude-001-ccar-f-roadmap.md` |
| CCDV-F（`ccdv-f-2612`） | v1.1（2026/12/07 以降） | 公開済み | 自作180問 | `docs/ccdv-f-2612/`、`docs/tasks/claude-003-ccdv-f-2612-roadmap.md` |
| CCAR-P（`ccar-p-2612`） | v1.1（2026/12/07 以降） | 公開済み | 自作180問 | `docs/ccar-p-2612/`、`docs/tasks/claude-004-ccar-p-2612-roadmap.md` |
| CCDV-F（`ccdv-f`） | 2026/12/06 以前 | 旧版 | 取り込み180問 | 下の出典の表 |
| CCAR-P（`ccar-p`） | 2026/12/06 以前 | 旧版 | 取り込み228問 | 下の出典の表 |

- 状態は、作成中・公開済み・旧版のどれかです。新しい自作の試験の「見るもの」には、`docs/<試験ID>/README.md`（流れと進み具合）を書きます。
- 試験ガイドが改訂されたら、**版ごとに別の試験**として扱います（試験IDも問題データも別。`docs/data-format.md` の「4-1」）。
  いまある試験の ID と問題 ID は変えません。範囲・配分・形式が変わらない改訂では、版の情報だけを直します（`docs/authoring/README.md` の「1-1」）。

**取り込んだ問題の出典**は、MIT ライセンスで公開されている次の2つの問題集**だけ**です。

| 試験ID | 出典 | commit | 問題数 | ライセンス | IDの略号 |
|---|---|---|---|---|---|
| `ccdv-f` | [Breeganzo/CCDV-F-Preparation](https://github.com/Breeganzo/CCDV-F-Preparation) | `f3f7759c4fff3244ff88ae9bafeb1a2a72890180` | 180 | MIT | `bz` |
| `ccar-p` | [bajor/claude-architect-professional-quiz](https://github.com/bajor/claude-architect-professional-quiz) | `05b068db2529b69ea76a2104dae0fd4c197d4d98` | 228 | MIT | `bj` |

- 取り込むときは、必ず上の commit を使ってください（`git checkout <commit>`）。
- clone 先は `.cache/upstream/`（git の管理対象外）にします。
- 問題の著作権表示は `NOTICE.md` にあります。出典を増やしたら `NOTICE.md` も更新が必要です。

### 3-1. 自作の問題

条件を満たす既存の問題集がない試験は、**公式資料をもとに英語の問題を自作**し、そのあとは他の試験と同じルールで和訳します。IDの略号は `og` です。

**どの試験でも守ること**

- 根拠にしてよいのは**公式資料だけ**です：その試験の試験ガイド（「3」の表の版）、Anthropic の公式ドキュメント（Claude Code、Agent SDK、Claude API）、MCP の仕様、Anthropic のエンジニアリング記事と研究記事（anthropic.com の engineering と research）。
  使う資料は `docs/<試験ID>/sources.md` の台帳に載せ、`tools/fetch_sources.py` で `.cache/<試験ID>/sources/` に取得します。資料は、同時に作られる `chunks/` のファイルを索引（`index/`）から選んで読みます。
- 正解は**試験ガイドに合わせます**。今の資料がガイドと違うことを言うときは、**まず、どちらの資料でも正しい問題にし、できないときだけガイドに沿って問い、「注意」（`docs/data-format.md` の「2-6」）で違いを伝えます。** 今の資料の答えは選択肢に出しません（過去の3試験では、違いを `docs/<試験ID>/notes/` に記録しただけで、「注意」は付けません）。
- 試験ガイドのサンプル問題は、作風を調べるためだけに使います。アプリには入れず、言い回しが似た問題も作りません。
- 第三者の問題集・対策サイト・wiki（ライセンスが MIT 以外のものを含む）は、作問の材料にしません。参考にするのは作り方だけで、文章は持ち込みません。
  古い版の試験の問題（取り込んだ問題集）も、新しい版の作問の材料にしません。

**進め方（CCDV-P から）**

- 手順は `docs/authoring/`、作問の決まりは `docs/authoring/authoring-guide.md`（共通の取り決め）、その試験だけの決まりは `docs/<試験ID>/exam.md` にあります。

| 工程 | 担当 |
|---|---|
| 資料、まとめ資料、計画、英文、「注意」の英文、直し | Claude Code（計画を書いたサブエージェントが、続けて英文を書く） |
| 現場の確認役 | Claude Code（書いた役とは別のサブエージェント） |
| 正解を隠して解く役、選択肢だけの役、設計の筋の確認、計画や資料との突き合わせ | Codex（読むだけ） |
| 機械的な確認（ツール。コミットの前に動かす）、レビューの判定と記録 | Claude Code |
| 和訳／その確認 | Codex／Claude Code |

- **問題は `app/<試験ID>-batches` に置きます。** Codex は、合格したバッチを取り込んで（取り込むのは、指示書に書いてあるブランチだけ）`content/<試験ID>-translate` で `ja` だけを書き、Claude Code がそれを `app/<試験ID>-batches` に取り込みます。`app/<試験ID>-batches` は、公開まで `main` にマージしません。
- **同じファイルを書くのは、一度にどちらか1人です。** 問題と「注意」のファイルは、英文などを Claude Code、`ja` を Codex が書くので、次の順で受け渡します。
  1. Claude Code が、和訳の指示書に渡すファイルの一覧を書き、コミットしてから Codex を起動する。**渡したファイルと指示書は、戻るまで Claude Code は直さない**（直すところに気づいたら、控えておいて戻ってから直す）。
  2. Codex は、一覧にあるファイルの `ja` と、指示書の「状態」「作業メモ」だけを書く。
  3. Claude Code が、Codex の側で `ja` 以外が変わっていないことと、自分の側で**渡したときから英文が変わっていないこと**を確かめて取り込む（git は、英文と `ja` の変更を衝突なしに合わせるので、訳が古くなっても気づけない）。`checked` を付けるのも、英文を直すのも、このあと。英文を直した問題は、`ja` を直しに出す。
- **正解を隠す役の Codex には、用紙の中身だけを渡し、リポジトリの外の空のフォルダで動かします。** 計画や資料との突き合わせでは、Claude Code の worktree を読むだけにします。
- 計画・英文・判定は1問ずつコミットします。利用枠の上限で止まっても、続きから再開できるようにするためです。
- 分野ごとに並行して作るときは、Claude Code が `app/<試験ID>-<分野>`、Codex が `content/<試験ID>-translate-<分野>` を、それぞれ別の worktree で使います。分野が終わったら、Claude Code が `app/<試験ID>-batches` にマージします。

**過去の3試験**は、前の分担（英文と直しは Codex、レビューは Claude Code）で作りました。手順は `docs/<試験ID>/batches.md`、作問の決まりは `docs/<試験ID>/authoring-guide.md`（共通の取り決め）にあります。新しい試験では使いません。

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
  authoring/           自作の問題を作る共通の手順（入口は README.md。CCDV-P から使う）
    authoring-guide.md 作問の決まり（共通の取り決め）
    templates/         試験フォルダなどのひな形
    skills/            役割ごとのスキルの本体
  <試験ID>/            自作の試験ごとの資料（台帳、まとめ資料、計画、レビューの記録など。中身は docs/authoring/README.md の「4」。過去の3試験は、手順書もここにある）
  data-format.md       問題データの仕様（共通の取り決め）
  translation-guide.md 和訳のルール（共通の取り決め）
  glossary.md          訳語の対応表（Codex が育てる）
  tasks/               作業指示書と作業メモ
schema/                JSON Schema（仕様をまとめた参考資料。検証の正本は tools/validate.py）
data/
  exams/<exam>.json    試験の情報（問題数、時間、分野と配分）
  editions.json        試験の版を確かめた日（全試験で1つ。docs/data-format.md の「4-3」）
  questions/<exam>/<domain>/<id>.json   1問1ファイル
  doc-gaps/<exam>/<差のID>.json  試験ガイドと今の資料の違いを伝える「注意」の文。1件1ファイル（docs/data-format.md の「2-6」。要る試験だけ）
tools/
  validate.py          データの検証
  build.py             data/ から app/data/ を生成
  import_*.py          元リポジトリからの取り込み
  fetch_sources.py     自作の問題の公式資料の取得（docs/<試験ID>/sources.md の台帳から。--exam で試験を指定）
  check_ccar_f.py      自作の問題の計画と問題の確認、進み具合の集計（--exam で試験を指定）
tests/fixtures/        アプリ開発用のサンプル問題
app/                   PWA 本体（app/data/ は生成物。手で編集しない）
.github/workflows/     GitHub Pages への公開
.claude/、.agents/     Claude Code と Codex のスキルの入口（本体は docs/authoring/skills/）、サブエージェントの定義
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
./dev py tools/check_ccar_f.py --exam <試験ID>     # 自作の問題の計画と問題を確かめる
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
- 試験ガイドと今の資料の違いを伝える「注意」（`data/doc-gaps/`）は、次の条件をすべて満たせば、**ユーザーの確認なしで**書けます：公式資料の番号のある事実だけを書く、意見や勧めを書かない、確かめた日を付ける（`docs/data-format.md` の「2-6」）。
- 和訳（`ja`）は `docs/translation-guide.md` に従います。
- 和訳の状態（`ja.status`）は `todo` → `draft` → `checked` → `reviewed` の順に進みます。アプリに和訳を出すのは `checked` と `reviewed` だけです（`docs/data-format.md` の「2-2」）。
- 本番の試験問題を思い出して書いたものや、他の問題集から持ってきた問題を混ぜてはいけません。
- 外部に公開・送信する操作（push、リポジトリの設定変更など）は、ユーザーの指示があるときだけ行います。

## 7. 作業の受け渡し

- 作業指示は `docs/tasks/<担当>-<番号>-<内容>.md` に書きます（例：`codex-001-import.md`）。
- 指示書の冒頭にある「状態」を、作業の進み具合に合わせて更新してください（`未着手` → `作業中` → `完了`）。
- 終わったら、指示書の末尾の「作業メモ」に、やったこと、問題数、気づいたこと（元データの誤りなど）を書きます。
