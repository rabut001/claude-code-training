# claude-003：CCDV-F（2026/12/07 以降）の英語問題を作る（資料の取得からレビュー完了まで）

- 状態：作業中（工程0。取り決めの変更はユーザーが承認した。`main` へのマージ待ち）
- 担当：Claude Code（この表の更新）。各工程の担当は「2. 工程」の表のとおり
- ブランチ：`app/ccdv-f-2612-setup`（工程0とこの指示書）。各工程は、それぞれのブランチで行う
- 範囲：公式資料を取得してから、**英語の問題180問のレビューが終わるまで**。和訳は範囲の外（「6. この後」）

CCDV-F の試験ガイドは 2026/12/07 から v1.1 に改訂されました。古い版の問題集（Breeganzo）は v1.0 向けで、新しい版に合う MIT ライセンスの問題集はありません。
そこで、CCAR-F（`claude-001`）と同じ方法で、**公式資料をもとに自分たちで英語の問題を作り**、そのあとは今までと同じルールで和訳します。
古い版の試験（`ccdv-f`、180問）はそのまま残します（`docs/data-format.md` の「4-1」）。

## 1. 決めたこと

### 決定済み（ユーザーとの相談。2026-12-10）

| 項目 | 決めたこと |
|---|---|
| 進める順番 | CCDV-F（2026/12/07 以降）を先に作り、CCAR-P（2026/12/07 以降）はそのあと。CCDV-F は CCAR-F と範囲が重なり、正解を公式ドキュメントで裏付けやすいため |
| 進め方 | CCAR-F と同じ流れ（取り決め → 資料 → まとめ資料 → 差への方針 → 計画 → 試作 → 作風の確認 → 量産 → レビュー）。CCAR-F で決めたこと（使う資料・使わない資料、担当、レビューの方法、問題の型、長さの目安、計画の確認）は引き継ぐ |
| シナリオ | **持たせない**。新しいガイドには固定のシナリオがなく、1問ごとに独立した状況が書かれる形式のため。問題データに `scenario` は書かず、試験ファイルにも `scenarios` を書かない |
| ばらつきの作り方 | シナリオの代わりに、計画の中で **スキル × 材料 × 現場** の3つの軸で配分する（「3」）。材料と現場は計画の項目で、問題データには持たせない |

### 工程0で決めたこと（ユーザーが承認。2026-12-11）

| 項目 | 案 |
|---|---|
| 正にする資料 | 公式の試験ガイド **v1.1**（2026/12/07 から有効）。正解はガイドに合わせる。現行ドキュメントとの差は記録し、答えが変わりうる差（CHANGED／INVERTED）の扱いはユーザーが決める |
| 試験ID | `ccdv-f-2612`、問題IDの略号は `ccdvf2612`、`edition` は `{ "from": "2026-12-07", "until": null }`（`data/exams/ccdv-f-2612.json`） |
| 模試の問題数 | 本番と同じ **70問**（採点される60問と、採点されない10問を合わせた数）を、分野の配分で割る：D1 12・D2 14・D3 6・D4 7・D5 8・D6 10・D7 6・D8 7 |
| 作る問題数 | **180問**（採点される60問の3倍）。分野ごとに D1 31・D2 36・D3 14・D4 18・D5 22・D6 27・D7 14・D8 18（配分 × 180 を四捨五入） |
| 問題ID | `ccdvf2612-og-<スキルの番号>-<3桁の連番>`（例：`ccdvf2612-og-2.1-001`）。ガイドのスキルには番号がないので、分野ごとにガイドに載っている順で番号を振る（「2-1」） |
| 資料の置き場所 | `docs/ccdv-f-2612/`（`docs/ccar-f/` と同じ構成。ただし `notes/scenarios/` は作らない）。公式資料は `.cache/ccdv-f-2612/sources/` に取得する |
| ツール | `tools/check_ccar_f.py` と `tools/fetch_sources.py` を、試験を指定して使えるように直す（工程1・4で行う。名前を変えるかどうかもそのときに決める） |
| 試作 | 分野を1つに絞って、6問くらいを1回だけ作る（D2 か D5。ガイドのサンプル問題と比べやすいため） |
| 公開 | CCAR-F と同じく、**問題はレビューが終わるまで `main` にマージしない**。`data/exams/ccdv-f-2612.json` は問題が0問のまま `main` に入れてよい（アプリに空の試験が出るのは構わない） |
| ブランチ | 量産では、`app/ccdv-f-2612-batches`（Claude）と `content/ccdv-f-2612-author`（Codex）を長く使う |

## 2. 試験ガイドの要点（v1.1）

- 出典：Claude Certified Developer – Foundations Exam Guide, Version 1.1, Effective December 7, 2026（`https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf`）
- 70問（採点は60問）、120分、合格はスケールスコア 720（100〜1,000）、受験料 $125
- 問題の形式：シナリオ形式の多肢選択。選ぶ数は問題ごとに書かれる
- 分野は8つ、スキルは24個。スキルごとの配分は書かれていない（v1.0 にはあった）

### 2-1. スキルの番号

ガイドのスキルには番号がないため、分野ごとに、ガイドに載っている順で番号を振ります。問題IDとまとめ資料はこの番号を使います。**一度決めたら変えません。**

| 番号 | スキル | 動詞（主な型の目安） |
|---|---|---|
| 1.1 | Architecture and Runtime Selection | Evaluating（tradeoff） |
| 1.2 | Agent SDK Construction and Hooks | Building and correcting |
| 1.3 | Agent Pattern Diagnosis | Analyzing（symptom） |
| 2.1 | Messages API Mechanics | Applying |
| 2.2 | Application Boundary and Surface Behavior | Evaluating（tradeoff） |
| 2.3 | Configuration and SDLC Integration | Determining |
| 2.4 | Integration Resilience | Analyzing（symptom） |
| 3.1 | Claude Code Operation | Operating |
| 3.2 | Claude Code Customization and Extension | Analyzing … to choose |
| 4.1 | Evaluation Design | Constructing |
| 4.2 | Failure-Mode Diagnosis | Analyzing（symptom） |
| 5.1 | Generation Mechanics and Model Options | Applying |
| 5.2 | Model Tier Selection and Release Planning | Evaluating（tradeoff） |
| 5.3 | Cost Diagnosis and Optimization | Analyzing（symptom） |
| 6.1 | Context Management for Long-Running Sessions | Analyzing（symptom） |
| 6.2 | Prompt Revision | Revising |
| 6.3 | Structured Output and Defensive Parsing | Applying |
| 6.4 | Grounding and Source Citation | Constructing |
| 7.1 | Prompt Injection and Jailbreak Defense | Analyzing（symptom） |
| 7.2 | Deterministic Guardrails and Least Privilege | Applying |
| 7.3 | API Key and Credential Handling | Handling |
| 8.1 | Tool Design and Response Shaping | Implementing |
| 8.2 | MCP Server Development and Integration | Building |
| 8.3 | Capability Mechanism Selection | Evaluating（tradeoff） |

### 2-2. 古い版（v1.0）との違い

- 分野の配分：D2 33.1%→20%、D3 3.1%→8%、D4 2.6%→10%、D6 11.0%→15% など。分野の名前は D8 が「Tools and MCPs」→「Tools and MCP」に変わっただけ
- スキル：知識の領域を名詞で書く形から、何をする力かを動詞で書く形に変わった。一般的なソフトウェア開発のスキル（Understanding Requirements、Systems Life Cycle、Software Engineering Foundations、Technical Fundamentals）と、フレームワーク（Strands、LangGraph、PydanticAI）がなくなった。Managed Agents、Files API、エラーの種類ごとの扱い、LLM-as-judge を人のラベルで調整すること、資料に基づく回答と出典の付け方、ワークスペース単位の API キー、Rules ファイルなどが加わった
- サンプル問題（3問）：v1.0 は要件に合う機能を選ぶ問題で、誤りの選択肢は明らかに誤りだった。v1.1 は3問とも、症状と実装の詳しい情報（イベントの扱い、使用量のデータ、トレースとツールの説明）から原因を見つけて直す問題で、誤りの選択肢はどれも本物の技術。CCAR-F の `symptom` の型に近い
- サンプル問題は、作風を調べるためだけに使う。アプリには入れず、言い回しが似た問題も作らない（AGENTS.md の「3-1」）

## 3. ばらつきの作り方（スキル × 材料 × 現場）

CCAR-F では「シナリオ × 分野」で問題の状況をばらけさせました。新しいガイドには固定のシナリオがないため、次の3つの軸で配分します。一覧と配分は、工程4で `docs/ccdv-f-2612/plan/` に作ります。

| 軸 | 中身 | もとにするもの |
|---|---|---|
| スキル | 24個（「2-1」）。CCAR-F の TS にあたる。動詞から問題の型の配分を決める | ガイドの「Detailed objectives by domain」 |
| 材料 | 問題文で見せるもの。トレース、エラーの出力、連携のコード、設定ファイル（CLAUDE.md、settings.json）、使用量とコストのデータ、評価の結果、プロンプト、ツールのスキーマなど。**1つのスキルの中で材料が重ならないように**する | スキルの説明に書かれている材料 |
| 現場 | アプリの種類。8個くらいの一覧を作る（サポートのチャット、文書のレビュー、コード生成のエージェント、データの抽出、CI のパイプラインなど） | ガイドの「Intended Audience」の業界と働く環境、サンプル問題の場面 |

- 現場は計画の中だけで使い、問題データの項目にはしない。問題文は1問ごとに完結させる
- 確認ツールで、1つの現場や材料に問題が偏っていないかを確かめる

## 4. 工程

CCAR-F（`claude-001` の「2」）と同じです。違うところだけ書きます。

| # | 工程 | 担当 | CCAR-F との違い |
|---|---|---|---|
| 0 | 取り決めの変更 | Claude（承認はユーザー） | `AGENTS.md`、`docs/data-format.md`、`data/exams/ccdv-f-2612.json`、アプリのテスト。検証ツールは今の作りのままで使える |
| 1 | 資料の取得 | Claude | 台帳は `docs/ccdv-f-2612/sources.md`。CCAR-F の台帳と重なる資料は、番号を振り直して写す |
| 2 | まとめ資料 | Claude | シナリオごとの資料はない。スキルの説明が1段落しかないので、覚えること・理解することは資料から書き起こす |
| 3 | 差への方針 | ユーザー | 同じ |
| 4 | 出題計画 | Claude | シナリオの代わりに、材料と現場を計画に書く。作問ガイドは `docs/ccdv-f-2612/authoring-guide.md`（CCAR-F のものをもとにする） |
| 5・6 | 試作と作風の確認 | Codex／ユーザー | 1回だけ（6問くらい） |
| 7・8 | 作問とレビュー | Codex／Claude | 同じ（スキルごとのバッチ） |

## 5. 進み具合

| # | 工程 | 状態 | ブランチ | 終わった日 | メモ |
|---|---|---|---|---|---|
| 0 | 取り決めの変更 | 作業中 | `app/ccdv-f-2612-setup` | | ユーザーが承認した（2026-12-11）。`main` へのマージ待ち |
| 1 | 資料の取得 | 完了 | `app/ccdv-f-2612-notes` | 2026-12-11 | 89件を台帳（`docs/ccdv-f-2612/sources.md`）に載せ、すべて取得した。スキル24個すべてに資料がある。「Prompt versioning」（2.3）だけは、公式ドキュメントに直接の記述が見つからない |
| 2 | まとめ資料 | 作業中 | `app/ccdv-f-2612-notes` | | 試作の範囲（2.1・2.4）と `00-exam.md` を書いた。ほかのスキルは、分野ごとにバッチの前に書く |
| 3 | 差への方針 | 作業中 | `app/ccdv-f-2612-notes` | | 試作の範囲（2.1・2.4）の7件は、ユーザーが案のとおりに決めた（2026-12-11。下の「ガイドと現行ドキュメントの差への方針」）。ほかの分野は、まとめ資料を書いたときに決める |
| 4 | 出題計画 | 作業中 | `app/ccdv-f-2612-plan` | | 目標（`plan/targets.json`）、現場10個と材料10個の一覧、試作の6問（2.1・2.4 を3問ずつ）を作った。作問ガイド（`docs/ccdv-f-2612/authoring-guide.md`）はユーザーが承認した（2026-12-11）。ほかのスキルの計画は、バッチごとに作る |
| 5 | 作問の試作 | 完了 | `content/ccdv-f-2612-author` | 2026-12-11 | Codex が6問を作った（`18d31d2`）。レビュー（`docs/ccdv-f-2612/review/pilot.md`）は合格5問、直す1問。作風の確認で方針が増え（名前や値で正誤を決めない。knowledge を15問に）、直すのは3問（2.1-002、2.4-001、2.4-003）。`codex-051` で直し、2回目のレビューで3問とも合格。6問とも合格 |
| 6 | 作風の確認 | 完了 | | 2026-12-11 | ユーザーが6問を英文と仮の和訳の対照表で確かめ、了承した（`verdicts.json` の `user` を `ok`）。途中で、名前や値で正誤を決めない方針（作問ガイドの「3-2」）と、so that の訳し方（和訳のルールの「2-1」、`app/translation-so-that`）が決まった |
| 7 | 作問 | 作業中 | `app/ccdv-f-2612-batches`、`content/ccdv-f-2612-author` | | D2：b01（2.1 の残り6問）と b02（2.4 の残り6問）を作り、レビューで12問とも合格（18/180問）。2.2・2.3 はまとめ資料ができ、差の方針（G-2.2-a〜h、G-2.3-a〜j）がユーザーの決定待ち |
| 8 | レビュー | 未着手 | | | |

### ガイドと現行ドキュメントの差への方針

ユーザーが決めた方針です。英語の記録は `docs/ccdv-f-2612/notes/00-exam.md` の「6」と、各スキルのファイルの「Guide vs current docs」にあります。

| ID | 中身 | 決めた方針 | 決めた日 |
|---|---|---|---|
| G-2.1-a | リアルタイムとバッチ：ドキュメントに具体的な仕様がある（料金は50%、多くは1時間以内、24時間で期限切れ、`custom_id`） | 特になし（答えは変わらない） | 2026-12-11 |
| G-2.1-b | 停止理由：ドキュメントには7種類ある | 使うのは `end_turn`・`max_tokens`・`stop_sequence`・`tool_use`・`refusal` を中心にする。ほかは、必要な事実を問題文に書いたときだけ使う | 2026-12-11 |
| G-2.1-c | モデルによって違う仕様（思考の既定、受け付ける `thinking` の種類、サンプリングのパラメータ、キャッシュの最小の長さ、会話の途中の `system`、画像の上限） | 正解が特定のモデルの仕様で決まる問題は作らない。作るのは、問題文にモデル名とその仕様を書いたときだけ | 2026-12-11 |
| G-2.1-d | プリフィル：Claude 4.6 以降は 400 エラー | プリフィルは正解にしない。誤りの選択肢にするのは、問題文に現行のモデル名があるときだけ | 2026-12-11 |
| G-2.4-a | エラーの種類：ドキュメントにはガイドより多くの種類と細かい情報がある（支払い上限の 429、急増の 429、`x-should-retry` など） | 必要な事実を問題文に書けば使ってよい | 2026-12-11 |
| G-2.4-b | フォールバック：ドキュメントでは、拒否（HTTP 200）に対して別のモデルで再送する仕組み | フォールバックの問題では、失敗がエラーなのか拒否なのかを問題文に書く | 2026-12-11 |
| G-2.4-c | Files API はベータを終えた（ベータのヘッダーは不要） | 「ベータのヘッダーを足す」が正解になる問題は作らない | 2026-12-11 |

## 6. この後（この指示書の範囲の外）

- 和訳（Codex。今までと同じ流れ）
- レビューが終わった問題を `main` にマージして公開する（ユーザー）。そのときに、ライセンス表示（`NOTICE.md`、`README.md`）を、CCDV-F（2026/12/07 以降）の英文が自作であることに合わせて直す
- CCAR-P（2026/12/07 以降）を、同じ方法で作る

## 作業メモ

- 2026-12-11：試作の6問をレビューした（`review/pilot.md`、`review/verdicts.json`）。
  - 正解を隠して解かせると6問とも正解。選択肢だけでも6問とも当たった（理由はどれも原則）。量産の計画では、CCAR-F の `plan/README.md` の「問題文の事実で正誤を決める」確認を、はじめから当てはめる。
  - 2.4-001 は、リクエスト数の上限が問題文になく「上限を上げてもらう」も正解と読めた。計画に上限（1分あたり 4,000 リクエスト）を足した。
- 2026-12-11：工程5の準備をした（`app/ccdv-f-2612-batches`。工程4のブランチから作った、長く使うブランチ）。
  - `docs/ccdv-f-2612/batches.md`：CCAR-F の量産の手順をもとにした。レビューは CCAR-F の手順を使う。
  - `./dev codex` は、指示書のファイル名に `ccdv-f-2612` があればこの試験の手順書とブランチを Codex に渡す。進み具合は `./dev author-status ccdv-f-2612`（`ccarf-status` はそのまま使える）。
  - Codex の実行ルールでは新しいブランチを作れないので、`content/ccdv-f-2612-author` はユーザーが作る。
- 2026-12-11：工程4を始めた（`app/ccdv-f-2612-plan`）。
  - `plan/targets.json`：問題数は、分野ごとに 180問×配分 を丸め、分野の中のスキルに均等に分けた（ガイドにスキルごとの配分がないため。D1 と D5 の1問多いスキルは仮）。型は direct 55・symptom 55・tradeoff 40・knowledge 30 を目安にした（今の版のサンプル3問がどれも symptom なので、CCAR-F より symptom を多くした）。
  - 現場は、ガイドの「Intended Audience」の業界（医療、小売、テクノロジー、フィンテック、企業向け SaaS）と働く場面から10個。材料は、スキルの説明に出てくるものから10個。どちらも問題ファイルには入れない。
  - `tools/check_ccar_f.py` に `--exam` を足し、CCDV-F 2612 でも使えるようにした（現場と材料の確認、偏りの警告、v1.1 のサンプル問題との言い回しの重なり）。ファイル名は `AGENTS.md` に載っているので変えていない。
  - 試作の6問：2.1 は direct・knowledge・tradeoff、2.4 は symptom 2問・knowledge。現場は6問とも別、材料は error-log だけ2問。
  - 作問ガイドの案を、ユーザーが承認した（2026-12-11）。
- 2026-12-11：試作の範囲（2.1・2.4）の差7件の方針を、ユーザーが案のとおりに決めた。「5」の表と `notes/00-exam.md` に記録した。
- 2026-12-11：工程2を試作の範囲（D2 の 2.1・2.4）から始めた。`docs/ccdv-f-2612/notes/` に `README.md`、`00-exam.md`、`ts/2.1.md`、`ts/2.4.md` を書いた。
  - 2.4 の資料が足りなかったので、台帳に S02（エラーの扱い方）と S03（拒否とフォールバック）を足して取得した。
  - `00-exam.md` に、判断の原則8つ（P1〜P8）、新旧ガイドのサンプル問題6問の切り口（使い回さない）、v1.1 のサンプルの作風を書いた。
  - 現行ドキュメントは、モデルによって仕様が違うところが多い（思考の既定、プリフィル、サンプリングのパラメータ、キャッシュの最小の長さなど）。CCAR-F よりこの差が大きいので、方針の決定が必要（工程3）。
- 2026-12-11：工程1を `app/ccdv-f-2612-notes`（`app/ccdv-f-2612-setup` から分岐）で行った。マージは `app/ccdv-f-2612-setup` → `app/ccdv-f-2612-notes` の順にする。
  - `tools/fetch_sources.py` に `--exam` を足した（既定は `ccar-f` で、CCAR-F の使い方は変わらない）。
  - 台帳の番号は CCAR-F とは別に振った。CCAR-F と同じ資料も多いが、番号をそろえると空きが足りなくなるため（番号は2桁で、資料が増えた）。
  - 新しく足した主な資料：ストリーミング、エラー、レート制限、Files API、Vision、思考と effort、プロンプトキャッシュ、トークンの数え方、コンパクションとコンテキストの編集、モデルの選び方・ID・廃止予定、料金、API キーとワークスペース、Managed Agents、Agent SDK のホスティングと安全な運用、Claude Code の設定・権限・プラグイン・プラットフォーム、MCP のサーバーの作り方・トランスポート・認可、評価・Skills・コード実行・長く動くエージェント・コンテキスト検索・サンドボックスの記事。
  - 取得した資料に、スキルの説明の用語（`content_block_stop`、`overloaded_error`、`dontAsk`、`.claude/rules`、`file_id` など）が載っていることを確かめた。
- 2026-12-11：工程0の案（模試70問、180問と分野ごとの数、スキルの番号、資料の置き場所、空の試験を `main` に入れること など）をユーザーが承認した。`app/ccdv-f-2612-setup` にコミットした
- 2026-12-10：この指示書を作った。新旧の試験ガイドは `.cache/docs/2612/`（統合用フォルダ。git の管理対象外）に取得してある。工程1で、この worktree の `.cache/` に取得し直す
- 2026-12-11：ユーザーが試作を見て「旧版の試験より細かく、難しい」と感じた。CCDV-F の新旧のサンプル問題と、CCDV-P（Professional、v1.0）のサンプル問題を比べた（CCDV-P のガイドはユーザーが入手した公式の PDF）。どれにも、名前や値そのもので正誤が決まる問題はなかった。ユーザーの決定：knowledge を30問から15問にして symptom を増やす。名前や値そのもので正誤を決めない（作問ガイドの「3-2」を追加）。問題文の長さの目安は変えない（短くして不自然な文にしない）。確認ツールは、この試験で `nonexistent-feature` に警告を出す。CCDV-P のサンプル3問の切り口も使い回さない一覧に加えた。
- 2026-12-11：ユーザーが試作の6問の作風を了承した（工程6を完了）。次は工程7（作問）。D2 の残りのスキル（2.2・2.3）と、2.1・2.4 の残りの計画から、`docs/ccdv-f-2612/batches.md` の手順でバッチに分けて進める。
- 2026-12-11：工程7を始めた。b01（codex-052）と b02（codex-053）で12問を作り、全問合格。最初の2バッチなので、12問ともユーザーの確認待ち（`verdicts.json` の `user` が `pending`）。b01 は選択肢だけでも6問とも当たったので、b03 から、問題文の事実で教科書どおりの選択肢を誤りにする問題を1〜2問入れる（CCAR-F の計画の確認）。2.2・2.3 のまとめ資料はサブエージェントが下書きし、Claude が確かめてコミットした。
