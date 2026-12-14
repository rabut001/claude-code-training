# claude-004：CCAR-P（2026/12/07 以降）の英語問題を作る（資料の取得からレビュー完了まで）

- 状態：作業中（工程0・1が完了。工程2〜8は D3 の38問・D1 の32問・D2 の23問まで完了：まとめ資料・差の方針・計画・作問・レビュー（2026-12-14）。次は D4。ユーザーの作風の確認がたまっている（`./dev author-status ccar-p-2612`））
- 担当：Claude Code（この表の更新）。各工程の担当は「4. 工程」の表のとおり
- ブランチ：`app/ccar-p-2612-setup`（工程0とこの指示書）。各工程は、それぞれのブランチで行う
- 範囲：公式資料を取得してから、**英語の問題180問のレビューが終わるまで**。和訳は範囲の外（「6. この後」）

CCAR-P の試験ガイドは 2026/12/07 から v1.1 に改訂されました。古い版の問題集（bajor）は古いガイド向けで、新しい版に合う MIT ライセンスの問題集はありません。
そこで、CCDV-F 2612（`claude-003`）と同じ方法で、**公式資料をもとに自分たちで英語の問題を作り**、そのあとは今までと同じルールで和訳します。
古い版の試験（`ccar-p`、228問）はそのまま残します（`docs/data-format.md` の「4-1」）。

## 1. 決めたこと

### 決定済み（以前の相談。`claude-003` の「1」と「6」）

| 項目 | 決めたこと |
|---|---|
| 進める順番 | CCDV-F 2612 を先に作り、CCAR-P 2612 はそのあと（2026-12-10） |
| 進め方 | CCDV-F 2612 と同じ流れ（取り決め → 資料 → まとめ資料 → 差への方針 → 計画 → 試作 → 作風の確認 → 量産 → レビュー）。CCAR-F・CCDV-F 2612 で決めたこと（使う資料・使わない資料、担当、レビューの方法、問題の型、計画の確認、名前や値そのもので正誤を決めないこと、差への方針の決め方）は引き継ぐ |

### 工程0で決めたこと（ユーザーが承認。2026-12-14）

| 項目 | 決めたこと |
|---|---|
| 正にする資料 | 公式の試験ガイド **v1.1**（2026/12/07 から有効）。正解はガイドに合わせる。現行ドキュメントとの差は記録し、答えが変わりうる差（CHANGED／INVERTED）の扱いはユーザーが決める |
| 試験ID | `ccar-p-2612`、問題IDの略号は `ccarp2612`、`edition` は `{ "from": "2026-12-07", "until": null }`（`data/exams/ccar-p-2612.json`） |
| シナリオ | **持たせない**（CCDV-F 2612 と同じ）。ガイドに固定のシナリオがなく、サンプル問題も1問ずつ独立した状況のため。ばらつきは計画の中で **スキル × 材料 × 現場** で作る（「3」） |
| 模試の問題数 | 本番と同じ **70問**（採点される60問と、採点されない10問）を、分野の配分で割る（最大剰余法。D1 と D7 は端数が同じなので、配分の大きい D1 に足した）：D1 13・D2 9・D3 15・D4 12・D5 11・D6 5・D7 5 |
| 作る問題数 | **180問**（採点される60問の3倍）。分野ごとに D1 32・D2 23・D3 38・D4 31・D5 29・D6 13・D7 14（配分 × 180 を四捨五入） |
| 問題ID | `ccarp2612-og-<スキルの番号>-<3桁の連番>`（例：`ccarp2612-og-3.8-001`）。ガイドのスキルには番号がないので、分野ごとにガイドに載っている順で番号を振る（「2-1」） |
| 資料の置き場所 | `docs/ccar-p-2612/`（`docs/ccdv-f-2612/` と同じ構成。`notes/scenarios/` は作らない）。公式資料は `.cache/ccar-p-2612/sources/` に取得する |
| 根拠にしてよい資料 | CCAR-F・CCDV-F 2612 と同じ公式資料に、**Anthropic の研究記事**（anthropic.com/research）を足す（ユーザーが決定）。評価の実験計画（4.4）、偏り（5.6）、判定役の偏り（4.3）のように、ドキュメントに書かれていないスキルがあるため。`AGENTS.md` の「3-1」を直した |
| ツール | `tools/fetch_sources.py --exam ccar-p-2612` と `tools/check_ccar_f.py --exam ccar-p-2612` を使う（台帳と計画を置けば使える。足りないところは工程1・4で直す） |
| 試作 | **D3** から6問くらいを1回だけ作る（ガイドのサンプル問題がある分野。3.2・3.8 を候補にする） |
| 公開 | **問題はレビューが終わるまで `main` にマージしない**。`data/exams/ccar-p-2612.json` は問題が0問のまま `main` に入れてよい（アプリに空の試験が出るのは構わない） |
| ブランチ | 工程ごとに `app/ccar-p-2612-*`。量産では `app/ccar-p-2612-batches`（Claude）と `content/ccar-p-2612-author`（Codex）を長く使う |

### 工程4で決めたこと：ドロップダウンの問題（ユーザーが決定。2026-12-14）

ユーザーが受けた本番の試験（CCAR-P、2026/12/07 以降の版）には、1つ選ぶ問題のほかに、**行ごとにドロップダウンで答えを選ぶ問題**がありました。試験ガイドの「Item format」には書かれていない形式です。
これを取り入れます。ユーザーの受験経験から使うのは**形式だけ**です。出た問題の中身（題材、行の文、選択肢の言葉）は記録せず、作問にも使いません（`AGENTS.md` の「6」と、受験者の秘密保持契約のため）。
形式の参考にした第三者のページ（aicertificates.study の format-drill）も、形の参考だけにして、文面や選択肢の一覧は持ち込みません（`AGENTS.md` の「3-1」）。

| 項目 | 決めたこと |
|---|---|
| 問題文の書き方 | 「状況 → 要件 → 指示」の順。要件（「再試行は続ける必要がある」など）は問題文の前半に短い事実の文で書き、最後の指示は決まった短い文にする（YES/NO なら「この課題に対して有効な対策には Yes、そうでないものには No を選んでください」）。指示の文に条件を入れない。選択の形は「それぞれの処理が実施される段階を選んでください。」「それぞれの作業について、担当を選んでください。」（「担当」は「ツール」などに置き換えてよい。英文は who を which ＋名詞に）で、同じ答えを何度選んでもよいことは書かない（2026-12-14。作問ガイドの「4-2」「4-6」） |
| 主体の行 | 1つの部品・人だけが行う動作として、受け持つ側の動詞で書く（「交換する」のように両方が行うと読める動詞にしない）。行の決め手が「X ではなく Y」なら X も答えの一覧に入れる（2026-12-14。試作の 3.2-004 へのユーザーの指摘。作問ガイドの「4-6」） |
| YES/NO の表示 | 訳さずに `Yes`・`No` のまま表示する（本番の試験に合わせる。2026-12-14）。`docs/data-format.md` の「2-5」と `docs/translation-guide.md` の「3」に書いた |
| 形 | 1問に共通の答えの一覧があり、行（文）ごとにその一覧からドロップダウンで1つ選ぶ。同じ答えを何度使ってもよい |
| 採点 | **すべての行が合ったときだけ1問正解**。行ごとの正誤は答え合わせのときに見せる |
| 問題数 | 本番は70問中5問ほど。180問では約13問 |
| YES/NO 型 | 答えは Yes と No。その行で述べた判断や対策が妥当かを問う。問い方は「効果があるなら Yes」「妥当なら Yes」「あなたが採用するなら Yes」など。**Yes の数は問題ごとに変え**、決まった数にしない |
| 選択型（3〜4択） | 答えの一覧は3〜4個。**処理のフェーズ（段階）を選ばせる問題**と、**処理の主体・実行者を選ばせる問題**に限る。対応方針（打つ手）を答えの一覧から選ばせる問題は作らない（本番になかったため） |
| 行の数 | **6行の問題は180問中5問まで**（本番は70問中2問まで）。ほかの問題の行の数は、作問ガイドの案で決める |
| サンプル | ユーザーとイメージを合わせるために、Claude がサンプルを3問作った。YES/NO 型（3.8、ラベルの二重発行。「採用するなら Yes」）と、選択型のフェーズ（3.2、認可サーバー・MCP サーバー・予約の API のどこで守るか）は OK。選択型の「症状 → 打つ手」（3.8）は NG（上の「選択型」の決まり） |

### これから決めること

| 項目 | 決める工程 | 案 |
|---|---|---|
| ほかの自作の試験の資料の使い方 | 工程1・2 | CCAR-F は CCAR-P の前提の範囲（ガイドの「6」）。CCAR-F・CCDV-F 2612 のまとめ資料（自分たちの文章）は、資料を探す手がかりとして読んでよい。問題そのものと、その切り口は使い回さない |
| 選ぶ数 | 工程4 | 1つ選ぶ（`single`）とドロップダウン（上の「工程4で決めたこと：ドロップダウンの問題」）。複数選ぶ（`multi`）は使わない（ガイドのサンプル3問はすべて1つ選ぶ） |
| ドロップダウンのデータの形 | 工程4 | `docs/data-format.md` に型を足す（共通の取り決め。ユーザーの承認が要る）。行を `options`、答えの一覧を `choices`、正解を「行 → 答え」の対応で持つ。アプリ・`tools/validate.py`・`tools/check_ccar_f.py` も対応させる |
| 問題の型の配分 | 工程4 | 前例の direct・symptom・tradeoff・knowledge を使う。Professional のガイドは「渡された成果物（ログ、設定、評価の結果、設計記録など）から考える」ことを求めるので、knowledge はさらに少なくし、成果物を問題文に見せる問題を多くする |
| 成果物の見せ方 | 工程4 | 問題文は改行できない（`docs/data-format.md` の「2」）ので、成果物は文で説明するか、短い抜き出しをバッククォートで見せる（ガイドのサンプル問題も、ログは文で説明している） |
| Codex の予定 | 工程5 の前 | いま Codex の worktree は CCDV-F 2612 の和訳（`codex-086`）の作業中。試作は和訳が終わってから始める。工程0〜4 は Claude の作業なので、並行して進められる |

## 2. 試験ガイドの要点（v1.1）

- 出典：Claude Certified Architect – Professional Exam Guide, Version 1.1, Effective December 7, 2026（台帳の S01。`https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf`。日本語版は統合用フォルダの `.cache/docs/2612/` にある）
- 古い版のガイド（台帳の S02）も、表紙は「Version 1.1 · Effective November 2026」となっている。このプロジェクトでは、版の番号ではなく有効になる日（2026/12/07）で新旧を区別する
- 70問（採点は60問）、120分、合格はスケールスコア 720（100〜1,000）、受験料 $175、有効期間12か月
- 問題の形式：シナリオ形式の多肢選択。選ぶ数は問題ごとに書かれる
- 分野は7つ、スキルは39個。スキルごとの配分は書かれていない
- CCAR-F の範囲は前提の知識（ガイドの「6」）。受験者は、Developer Platform、Agent Skills、Claude Code、Agent SDK、MCP、Managed Agents を日常的に使い、Anthropic API と Bedrock・Vertex AI・Foundry の違いを分かっている人
- 準備の勧め（ガイドの「6」）に「他人が作った成果物（設計図、設定ファイル、ログとトレース、評価の結果、コード）を読んで考える」がある

### 2-1. スキルの番号

ガイドのスキルには番号がないため、分野ごとに、ガイドに載っている順で番号を振ります。問題IDとまとめ資料はこの番号を使います。**一度決めたら変えません。**

| 番号 | スキル | 動詞（主な型の目安） |
|---|---|---|
| 1.1 | Task Delegation Between Claude and Humans | Determining（tradeoff） |
| 1.2 | End-to-End Architecture Evaluation | Evaluating（symptom：最初に壊れる部分） |
| 1.3 | Architectural Pattern Selection | Selecting（tradeoff） |
| 1.4 | Orchestrator and Subagent Decomposition | Evaluating（symptom） |
| 1.5 | Value-Based Architectural Decisions | Selecting（tradeoff） |
| 1.6 | Deployment Surface and Agent Runtime Selection | Selecting（tradeoff） |
| 2.1 | Model Tier Selection | Selecting（tradeoff） |
| 2.2 | System Prompt Diagnosis and Revision | Diagnosing（symptom） |
| 2.3 | Prompting Technique Selection | Applying（symptom） |
| 2.4 | Context Composition and Token Economics | Analyzing（成果物：トークンの内訳） |
| 2.5 | Cache Breakpoints and Reusable Packaging | Applying（direct） |
| 2.6 | Reasoning Effort and Context Lifecycle | Allocating（tradeoff） |
| 3.1 | Least-Privilege Tool Configuration | Evaluating（direct） |
| 3.2 | Authentication and Authorization Posture | Analyzing（symptom） |
| 3.3 | Relieving the Binding Performance Constraint | Evaluating（tradeoff） |
| 3.4 | Instrumentation and Monitoring Gaps | Analyzing（symptom） |
| 3.5 | Retrieval Architecture Selection | Selecting（tradeoff） |
| 3.6 | Connection Mechanism Selection | Evaluating（tradeoff） |
| 3.7 | Progressive Discovery vs. Monolithic Context Loading | Evaluating（tradeoff） |
| 3.8 | Production Reliability Controls | Analyzing（symptom：エラーのトレース） |
| 4.1 | Evaluation Coverage Gaps | Analyzing（symptom） |
| 4.2 | Deriving Evaluations from Business Processes | Determining（direct） |
| 4.3 | LLM-as-Judge Design and Bias | Evaluating（symptom） |
| 4.4 | Experimental Design for Configuration Comparison | Applying（direct） |
| 4.5 | Root-Cause Isolation from Logs and Traces | Isolating（symptom：ログとトレース） |
| 4.6 | Cost and Latency Optimization | Analyzing（成果物：費用と遅延の計測値） |
| 4.7 | Model Version Migration | Evaluating（tradeoff） |
| 5.1 | Guardrail Placement | Analyzing（symptom） |
| 5.2 | Prompt Injection Surface and Controls | Analyzing（direct） |
| 5.3 | Risk Assessment and Ranking | Analyzing（tradeoff：順位づけ） |
| 5.4 | Human-in-the-Loop Checkpoints | Analyzing（tradeoff） |
| 5.5 | Architectural Controls for Compliance Obligations | Evaluating（direct） |
| 5.6 | Bias Source Identification and Mitigation | Evaluating（symptom） |
| 6.1 | Unsupportable Commitments in Requirements and SLAs | Identifying（成果物：要件のメモ、SLA の案） |
| 6.2 | Architecture Decision Records | Evaluating（成果物：設計記録の案） |
| 6.3 | Operational Handoff Completeness | Identifying（成果物：引き継ぎの資料） |
| 7.1 | Packaging and Distributing Claude Code Workflows | Evaluating（tradeoff） |
| 7.2 | Agent SDK and Claude Code Configuration | Configuring（direct） |
| 7.3 | Accountability for AI-Generated Code | Analyzing（symptom） |

分野ごとの問題数をスキルに分けると、1スキルあたり4〜6問です（D1 32/6、D2 23/6、D3 38/8、D4 31/7、D5 29/6、D6 13/3、D7 14/3）。分け方は工程4で決めます。

### 2-2. 古い版との違い

| 分野 | 古い版の配分 | v1.1 の配分 |
|---|---|---|
| D1 Solution Design and Architecture | 17% | 18% |
| D2 Claude Models, Prompting, and Context Engineering | 13% | 13% |
| D3 Integration | 19% | 21% |
| D4 Evaluation, Testing, and Optimization | 16% | 17% |
| D5 Governance, Safety, and Risk Management | 14% | 16% |
| D6 Stakeholder Communication and Lifecycle Management | 14% | 7% |
| D7 Developer Productivity and Operational Enablement | 7% | 8% |

- 本番の問題数は 63問 → 70問（採点されない10問を含む）。分野の名前は、記号（&）が言葉（and）になっただけ。
- スキルの中身の比べ合わせは工程2の `notes/00-exam.md` に書く（古い版のガイドは台帳の S02）。古い版の問題集の問題は、作問の材料にしない（`AGENTS.md` の「3-1」）。

## 3. ばらつきの作り方（スキル × 材料 × 現場）

CCDV-F 2612 の「3」と同じです。材料と現場は計画の項目で、問題データには持たせません。

- 現場：ガイドの「Intended Audience」の業界（金融、医療、小売、テクノロジー、教育、行政）と、働く場面（データの所在と監査の義務がある規制業種、マルチテナントの SaaS、CI/CD）から、工程4で10個ほど選ぶ。
- 材料：ガイドの「6」が挙げる成果物（設計図、設定ファイル、ログとトレース、評価の結果、コード）と、スキルの説明に出てくるもの（要件のメモ、SLA の案、設計記録、引き継ぎの資料、費用と遅延の計測値、モデルの廃止予定 など）から、工程4で10個ほど選ぶ。

## 4. 工程

CCDV-F 2612（`claude-003` の「4」）と同じです。違うところだけ書きます。

| # | 工程 | 担当 | CCDV-F 2612 との違い |
|---|---|---|---|
| 0 | 取り決めの変更 | Claude（承認はユーザー） | `AGENTS.md`（研究記事を足す）、`docs/data-format.md`、`data/exams/ccar-p-2612.json`、アプリのテスト |
| 1 | 資料の取得 | Claude | 台帳は `docs/ccar-p-2612/sources.md`。Bedrock・Vertex AI・Foundry の違い、データの扱い（保持、ZDR、所在）、Managed Agents、評価、研究記事を足す |
| 2 | まとめ資料 | Claude | 同じ（スキルが39個と多い） |
| 3 | 差への方針 | ユーザー | 同じ（CHANGED と INVERTED はユーザー、EXTENDED と GUIDE-ONLY は Claude） |
| 4 | 出題計画 | Claude | 成果物を問題文に見せる問題を多くする。作問ガイドは `docs/ccar-p-2612/authoring-guide.md`（CCDV-F 2612 のものをもとにする）。D2 の23問を計画した（2026-12-14） |
| 5・6 | 試作と作風の確認 | Codex／ユーザー | 1回だけ（D3 の6問くらい） |
| 7・8 | 作問とレビュー | Codex／Claude | 同じ（スキルごとのバッチ） |

## 5. 進み具合

| # | 工程 | 状態 | ブランチ | 終わった日 | メモ |
|---|---|---|---|---|---|
| 0 | 取り決めの変更 | 完了 | `app/ccar-p-2612-setup` | 2026-12-14 | ユーザーが承認した（2026-12-14）。`main` へのマージ待ち |
| 1 | 資料の取得 | 完了 | `app/ccar-p-2612-notes` | 2026-12-14 | 137件を台帳（`docs/ccar-p-2612/sources.md`）に載せ、すべて取得した。スキル39個のうち37個に資料がある。6.2（設計記録）と 6.3（引き継ぎの資料）は公式資料に直接の記述がなく、ガイドだけが根拠になる見込み |
| 2 | まとめ資料 | 作業中 | `app/ccar-p-2612-notes`、`app/ccar-p-2612-batches` | | `notes/README.md`、`00-exam.md`、D3 の8スキル（`ts/3.1.md`〜`ts/3.8.md`）を書いた（2026-12-14）。ほかの分野は、分野ごとにバッチの前に書く。D1 の6スキル（`ts/1.1.md`〜`ts/1.6.md`）を書いた（2026-12-14）。D2 の6スキル（`ts/2.1.md`〜`ts/2.6.md`）を書いた（2026-12-14） |
| 3 | 差への方針 | 作業中 | `app/ccar-p-2612-notes`、`app/ccar-p-2612-batches` | | D3 は全スキルで CHANGED・INVERTED の差がなく、Claude が決めた（`00-exam.md` の「7」）。CCDV-F と違う方針の G-3.2-b はユーザーが決定（2026-12-14）。D1 も全スキルで CHANGED・INVERTED の差がなく、Claude が決めた（G-1.1-a〜G-1.6-e。G-1.5-a は G-3.3-g と違い、ドルの費用で決めてよいとした）。D2 も全スキルで CHANGED・INVERTED の差がなく、Claude が決めた（G-2.1-a〜G-2.6-e。CCAR-F と違う方針は G-2.3-a（思考を正解にしてよい）と G-2.6-d（memory tool を選択肢にしてよい）。ガイドがその言葉を挙げるため） |
| 4 | 出題計画 | 完了（試作の範囲） | `app/ccar-p-2612-plan`、`app/ccar-p-2612-batches` | 2026-12-14 | 作問ガイドの案（`docs/ccar-p-2612/authoring-guide.md`）、`plan/README.md`、`plan/targets.json`、試作の8問（3.2・3.8 を4問ずつ。うちドロップダウン2問）。ユーザーの「試作に進んで」で試作に使う（2026-12-14）。D1 の32問を計画した（2026-12-14）。D2 の23問を計画した（2026-12-14） |
| 5 | 作問の試作 | 完了 | `content/ccar-p-2612-author` | 2026-12-14 | 8問（ドロップダウン2問を含む）。指示書 `codex-088`、直しは `codex-089`〜`091`。レビューは `review/pilot.md`。`main` へのマージ待ち |
| 6 | 作風の確認 | 完了 | | 2026-12-14 | ユーザーの指摘2件で直した：3.8-004 の解説に1分60回の上限の例を足す、3.2-004 の答えの一覧にエージェントを加える（作問ガイドの「4-6」に主体の行の決まりを足した）。8問とも「問題なし」 |
| 7 | 作問 | 作業中 | `content/ccar-p-2612-author` | | D3 の残り30問（b01〜b07。指示書 `codex-092`〜`099`。直しは `codex-093` と `codex-099` の一部）。`main` へのマージ待ち。D1 の32問（b08〜b13。指示書 `codex-100`〜`105`）。D2 の23問（b30〜b35。指示書 `codex-130`〜`136`。直しは `codex-133`） |
| 8 | レビュー | 作業中 | `app/ccar-p-2612-batches` | | D3 の38問が合格（`review/b01.md`〜`b07.md`、`review/verdicts.json`）。直したのは2問（3.1-003 は計画の誤り、3.7-002 は正解の選択肢の書き方）。捨てた問題はない。D1 の32問が合格（`review/b08.md`〜`b13.md`）。直した問題・捨てた問題はない。D2 の23問が合格（`review/b30.md`〜`b35.md`）。直したのは1問（2.2-003：Yes の行にだけ理由を書いていた）。捨てた問題はない |

### ガイドと現行ドキュメントの差への方針

ユーザーが決めた方針（CHANGED と INVERTED）を、決めたときにここに書きます。CCAR-F・CCDV-F 2612 で決めた方針と同じ差は、同じ方針に揃えることを基本にします。

| ID | 中身 | 決めた方針 | 決めた日 |
|---|---|---|---|
| G-3.2-b | 期限の短い連携の資格情報（workload identity federation）：CCDV-F の G-7.3-g は選択肢に出さない | 「保存した長期のキーの代わりに、ワークロード自身の ID から発行される期限の短いトークンを使う」を、選択肢として普通の言葉で書いてよい。正解にするのは、ID プロバイダーがワークロードの ID を発行していることと、一番の危険がキーの期限の長さや保存場所であることを問題文が書くときだけ。範囲の広さが危険のときは正解にしない。機能の名前・期限の長さ・優先順位・対応するプロバイダーで正誤を決めない | 2026-12-14（CCDV-F と違う方針。3.2 が長期の資格情報の対策を求めるため） |

## 6. この後（この指示書の範囲の外）

- 和訳（Codex。今までと同じ流れ）。和訳の指示書には、`docs/ccar-p-2612/review/supplements.md` の「確認済み」の補足を `supplement` に書くことを入れる
- レビューが終わった問題を `main` にマージして公開する（ユーザー）。そのときに、ライセンス表示（`NOTICE.md`、`README.md`）を、CCAR-P（2026/12/07 以降）の英文が自作であることに合わせて直す

## 作業メモ

- 2026-12-14：D1・D2 の作風の確認（ユーザー、11問）が終わった（確認用の HTML は `.cache/ccar-p-2612/user-check/user-check-d1d2.html`。git の管理対象外）。
  - `ok` は6問（1.1-001、1.2-005、1.5-002、1.6-004、2.1-003、2.6-004）。
  - `ng` は5問。2.2-002 と 1.3-002 は題材や選択肢から計画し直した（`review/b31.md`、`review/b10.md`）。1.4-002（`review/b11.md`）、2.3-001（`review/b32.md`。"combined accuracy" を全体の正答率と読むと正解が2つになる）、1.6-006（`review/b13.md`。vendor を問題文で紹介していない）は、英文の決まった箇所を置き換える。
  - 学んだこと（`plan/README.md` の「この試験で足すこと」に足した）：現場の話として無理がないか（人が当然確かめる値を誰も確かめない筋にしない、決まった必須の項目ならフォームが対策になる）。答えの判断に使わない事実を問題文に入れない（所有や承認の話で型を決めない）。
  - 次：5問の直しを1つの指示書で Codex に頼む（D3 の直しの `codex-160` に続けて `codex-161`）。D4 のセッションが `.codex` の worktree を使っているので、起動は D4 の Codex が動いていないときにする。

- 2026-12-14：引き継ぎ（2回目）。D4 と D5 を、分野ごとのブランチと worktree で並行して進める（ユーザーの指示）。決まりは `docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」。
  - D4：Claude は `app/ccar-p-2612-d4`（`~/repos/claude-code-training.claude-d4`）、Codex は `content/ccar-p-2612-author`（`.codex`）、指示書 `codex-170`〜`199`、バッチ `b50`〜`b69`。
  - D5：Claude は `app/ccar-p-2612-d5`（`~/repos/claude-code-training.claude-d5`）、Codex は `content/ccar-p-2612-author-d5`（`~/repos/claude-code-training.codex-d5`）、指示書 `codex-200`〜`229`、バッチ `b70`〜`b89`。
  - 入力のまとめ（`.cache/ccar-p-2612/notes-input/`）は D4・D5 の分がまだない。各セッションが D2 と同じ作り方で作る。`_brief.md` と取得済みの資料は、それぞれの worktree の `.cache/` に写してある。
  - ドロップダウンの残り（6問）：D4 に YES/NO を1〜2問、D5 に段階（5.1）と主体（5.4）を1問ずつと YES/NO を1問まで。残りは D6・D7。
  - 各分野の記録は、ぶつからないように、この作業メモの下の「D4 の作業メモ」「D5 の作業メモ」に書く。分野が終わったら、その分野のセッションが `app/ccar-p-2612-batches` へのマージをユーザーに頼まずに報告し、マージは元のセッション（または Claude）が行う。

### D4 の作業メモ

- 2026-12-14：D4 の31問を終えた（`app/ccar-p-2612-d4`、`content/ccar-p-2612-author`。D5 のセッションと並行）。D4 は31問すべてが計画・作問・レビュー済みで、31問とも合格（直しは3問、捨てはなし）。`app/ccar-p-2612-batches` へのマージと push はしていない。
  - 入力のまとめ：`.cache/ccar-p-2612/notes-input/4.1.md`〜`4.7.md` を、ガイドの文（`chunks/S01.md`）・`index/skills.md`・CCDV-F／CCAR-F／CCAR-P の `00-exam.md` の方針の表から選んだ行・避ける切り口から作った。
  - まとめ資料：`ts/4.1.md`〜`ts/4.7.md` を、サブエージェントが1スキルずつ書いた。CHANGED・INVERTED の差はなく、方針（G-4.1-a〜G-4.7-f）は Claude が決めた。前の方針と違うのは、G-4.3-a（CCDV-F の G-4.1-b と違い、評価者のかたよりの切り口を使ってよい）と、G-4.4-c・G-4.6-c（G-3.3-g と違い、ドルの費用で決めてよい。D1 の G-1.5-a と同じ向き）。
  - 計画：型は symptom 12・tradeoff 10・direct 6・knowledge 3。ドロップダウンは YES/NO 2問（4.1-003 は yes-no-effective の4行、4.7-004 は yes-no-adopt の6行で Yes 3行）。4.2-002 の計画の `avoid` に、成り立たない計算（84.0%）があった（Codex の指摘）。問題文には出ないので、計画は直していない（`review/b51.md`）。まとめ資料 4.6 の「Question angles」の 003 が計画と食い違っていたので、計画に合わせて直した（Codex の指摘）。
  - 作問：バッチ b50〜b56（指示書 `codex-170`・`172`・`174`〜`178`）。直しは `codex-171`（4.1-003：ドロップダウンの決まった指示の文の名詞が「metric」になっていた）、`codex-173`（4.2-004：誤りの選択肢の理由の書き方がまぎらわしい）、`codex-179`（4.5-005：「$0.06 and $0.01, respectively」が段階ではなく入口の順にも読める）。b54 は1回目に Codex の利用枠の上限で止まり、23:30 に起動し直した。b56 の前に、Codex が `main` を `content/ccar-p-2612-author` に取り込んだ（`db5f290`。`main` は以前の content ブランチをすでに含むので、問題は変わっていない）。
  - レビュー（`review/b50.md`〜`b56.md`）：正解を隠して解く役は31問すべて正解（確信度 4〜5）。選択肢だけの解答役は、4.2（b51）・4.4（b53）・4.5（b54）で全問を当てた。理由はどれも原則（D2 で学んだことと同じ。正解の形が原則そのものになりやすいスキル）。数字で決まる 4.6・4.7 では、8問中4問が外れた。誤りの選択肢の受け入れることの文から誤りと分かる例（「資金を待つことを受け入れる」など）があった。`plan/README.md` の既存の確認（10）で足りると判断し、確認は足していない（D5 への連絡もなし）。
  - 作風の確認に回したのは4問（4.1-001、4.2-003、4.5-004：b54 から1問。広すぎる指示が断りを増やした例で、`stop_details` を判断に使う、4.7-004：6行の YES/NO で、行1にほかの読み方の余地があると指摘された）。
  - 次は `app/ccar-p-2612-d4` を `app/ccar-p-2612-batches` にマージする（元のセッションが行う）。

### D5 の作業メモ

- 2026-12-14：D2 の23問を終えた（`app/ccar-p-2612-batches`、`content/ccar-p-2612-author`。D1 のセッションと並行）。D2 は23問すべてが計画・作問・レビュー済みで、23問とも合格（直しは1問、捨てはなし）。
  - 入力のまとめ：`.cache/ccar-p-2612/notes-input/2.1.md`〜`2.6.md` を、ガイドの文・`index/skills.md`・CCDV-F（5.1〜5.3、6.1〜6.3）と CCAR-F（4.1〜4.3、5.1、5.4）の方針の表・キーワードで選んだ行・避ける切り口（古い公式サンプル Q2 は 2.4・2.5 に近い、など）から作った。
  - まとめ資料：`ts/2.1.md`〜`ts/2.6.md` を、サブエージェントが1スキルずつ書いた。CHANGED・INVERTED の差はなかった（2.3 の思考、2.6 の context editing・compaction・memory tool・effort は、現行ドキュメントが詳しく足しているだけで EXTENDED）。
  - 計画：型は direct 5・symptom 11・tradeoff 7（全体で遅れていた symptom を多めにした）。ドロップダウンは YES/NO 1問（2.2-003）。2.5-002 は、作問の前に「Claude の出力は実際の形式、それ以外は文章」の決まり（ユーザーの決定）に合わせて、プロンプトの組み立てを文章で書く計画に直した。
  - レビュー（`review/b30.md`〜`b35.md`）：正解を隠して解く役は23問すべて正解。**学んだこと**：選択肢だけの解答役は、2.2（b31）・2.4（b33）・2.5（b34）で全問を当てた。理由はどれも原則（縛りすぎない、失わずに無駄を削る、変わらないものを先に）で、これらのスキルは正解の形が原則そのものになりやすい。数字で決まる形の 2.1（b30）・2.3（b32）・2.6（b35）では、選択肢だけで2〜3問が外れた。D4 以降の計画では、誤りの選択肢の受け入れることも「失わない」に見える書き方にし、正解の選択肢だけが原則の言葉で読めないようにする（D1 のセッションが `plan/README.md` に足した確認と同じ向き）。
  - 作風の確認に回したのは4問（2.1-003：選択肢だけの理由が「細かさ」、2.2-002：b31 は選択肢だけで全問当たり、2.3-001：CCAR-F と違う方針 G-2.3-a の最初の問題、2.6-004：解く側の確信度 3）。
  - b35 は、D3 の 3.8-005 の作り直し（ユーザーの作風の指摘）で計画と問題が食い違っていたため、1回目の起動で止まった。D3 の直し（codex-160）のあとに起動し直した。
  - ユーザーの作風の確認（D3 の15問）を受けて、指摘のない12問を `ok` にした（3.1-001・3.1-002・3.8-005 は `ng` で、計画の直しは別のセッションが行った）。
  - 次は D4（ロードマップの「2」の順番）。ユーザーに進むかを聞く。

- 2026-12-14：D1 の32問を終えた（`app/ccar-p-2612-batches`、`content/ccar-p-2612-author`。D2 のセッションと並行）。D1 は32問すべてが計画・作問・レビュー済みで、32問とも合格（直し・捨てはなし）。
  - まとめ資料：`ts/1.1.md`〜`ts/1.6.md`（1.1 は前のセッション、1.2〜1.6 はサブエージェントが1スキルずつ）。CHANGED・INVERTED の差はなかった。
  - 計画：前のセッションの書きかけの 1.1-004 はそのまま仕上げた。1.1-005 は、まとめ資料の角度5（設計記録の中の受け持ちの誤り。1つ選ぶ direct）で書いた（主体のドロップダウンは 1.1-001 がすでに担っている）。1.6-001 は、ホストする実行環境が履歴を残すことを組織の調べた事実として問題文に書くように直した（覚えていないと解けない提供面の機能にしないため）。型は tradeoff 14・symptom 10・direct 7・knowledge 1。ドロップダウンは3問（actor 1.1-001、phase 1.2-005、yes-no 1.6-006）。
  - レビュー（`review/b08.md`〜`b13.md`）：正解を隠して解く役は32問すべて正解。**学んだこと**：b10（1.3）と b11（1.4）は、正解の選択肢が教科書の原則として読めて、選択肢だけの解答役が全問を当てた。b12（1.5）・b13（1.6）では、原則どおりに見える選択肢を問題文の数字で誤りにし、「受け入れること」（accept …）を中立に書いたところ、それぞれ3問で外れた。`plan/README.md` の「この試験で足すこと」と `.cache/ccar-p-2612/notes-input/_brief.md` に足した。
  - Codex は D1 と D2 で交互に使った（もとのセッションの指示）。待ちは、D2 の実行が始まって終わるのを見てから起動するバックグラウンドのコマンドで行った。
  - ユーザーの作風の確認に7問を選んだ：1.1-001（主体のドロップダウン）、1.2-005（段階のドロップダウン）、1.3-002（選択肢だけで当たる）、1.4-002（選択肢だけの理由に「具体的」）、1.5-002（差の小さい計算）、1.6-004（knowledge。解く役が別の選択肢も挙げた）、1.6-006（YES/NO）。
  - D1 のトレースや記録の問題（1.2-003、1.3-004、1.4-001・002、1.6-003）は、どれも集計を文章で書く形で、「Claude が出力するものは実際の形式で見せる」決まり（下の作業メモ）には触れない。

- 2026-12-14：D3 の作風の確認（ユーザー、15問）を進めている（確認用の HTML は `.cache/ccar-p-2612/user-check/`。git の管理対象外）。途中で決まったこと：
  - **Claude が出力するもの（ログ、トレース、リクエストと応答、エラー）は、実際の形式で見せる**（ユーザーの決定。作問ガイドの「3-2」「4-1」、`plan/README.md` の「この試験で足すこと」）。D1・D2 の計画もこれに従う。作問済みで独自の形式のログ行を見せていたのは 3.1-002・3.4-002・3.8-005 の3問で、計画を直した（ほかのトレースの問題は集計を文章で書いており、そのまま）。ツールの結果の `is_error` の資料として S165（Handle tool calls）を台帳に足した。
  - 3.8-005 は作り直す（拒否の HTTP 200 応答とエラーを見分ける問題。`notes/ts/3.8.md` の G-3.8-a・f も変えた）。3.1-001 は解説に理由を足す、3.1-002 は「Q&A agent」にする。
  - 直しは、作風の確認が終わってから1つの指示書で Codex に頼む（D3 の直しの指示書の番号は `codex-160` から）。
- 2026-12-14：引き継ぎ。D1 と D2 を、2つのセッションで並行して進める（ユーザーの指示）。
  - 状態：D3 の38問は完了。D1 はスキル 1.1 のまとめ資料と計画 001〜003 までコミット済み。`plan/d1/ccarp2612-og-1.1-004.json` は書きかけで未コミット（D1 のセッションが仕上げるか書き直す）。1.1-005 は未計画。
  - サブエージェントへの共通の指示：`.cache/ccar-p-2612/notes-input/_brief.md`（git の管理外。手順と D3 で学んだことをまとめた）。入力のまとめは D1 の分（`1.1.md`〜`1.6.md`）だけ作ってある。D2 の分は、D2 のセッションが `00-exam.md` の方針の表から作る（D3 の作り方：ガイドのスキルの文、`index/skills.md` の行、CCDV-F・CCAR-F の `00-exam.md` の方針の表からキーワードで選んだ行、避ける切り口）。
  - ドロップダウンの割り振り（残り9問：yes-no 5・phase 2・actor 2）：D1 は 1.1 に主体、1.2 に段階、1.6 に YES/NO の3問。D2 は YES/NO を1問まで（2.2 か 2.3）。残りは D4・D5 以降（5.1 に段階、5.4 に主体など）。
  - **並行して進めるときの決まり**（同じ worktree `~/repos/claude-code-training.claude` と同じブランチを共有するため）：
    - コミットは自分のファイルだけを `git add <ファイル>` で足す。`git add -A` や `git commit -a` は使わない。`index.lock` で失敗したら、少し待ってやり直す。
    - 共有のファイル（`notes/00-exam.md`、`notes/README.md`、`review/verdicts.json`、このロードマップ）は、編集したらすぐコミットする（ほかのセッションの書きかけを巻き込まないように、編集の前に `git status` を見る）。
    - **Codex は一度に1つ**（作業フォルダが1つのため）。`./dev codex` の前に `pgrep -af "codex exec"` で動いていないことを確かめ、動いていれば計画かレビューを先に進めて、あとで起動する。
    - 番号を分ける：指示書は D1 が `codex-100`〜`129`、D2 が `codex-130`〜`159`。バッチの名前は D1 が `b08`〜`b29`、D2 が `b30`〜`b49`。
    - 分野が終わったら、このロードマップの「5. 進み具合」と作業メモを更新し、ユーザーに報告する（次の分野に進むかはユーザーに聞く）。
- 2026-12-14：D3 の残り（3.1・3.3〜3.7 と、3.2・3.8 の5問目）を終えた（`app/ccar-p-2612-batches`、`content/ccar-p-2612-author`）。D3 は38問すべてが計画・作問・レビュー済み。
  - まとめ資料：`ts/3.1.md`、`ts/3.3.md`〜`ts/3.7.md` を、サブエージェントが1スキルずつ書いた（入力のまとめは `.cache/ccar-p-2612/notes-input/<スキル>.md`）。CHANGED・INVERTED の差はなく、差の方針はすべて Claude が決めた。CCAR-F・CCDV-F の方針と違うものは、それぞれの行に「Departs from」と書いた（G-3.1-c、G-3.5-b、G-3.6-e、G-3.7-b、G-3.7-c）。
  - 計画：試作の申し送りを最初から当てはめた。D3 の型は direct 10・symptom 11・tradeoff 15・knowledge 2。ドロップダウンは4問（yes-no 2：3.8-004・3.1-005、phase 1：3.5-005、actor 1：3.2-004）。
  - レビュー：直したのは2問。3.1-003（計画の誤り：まとめたツールが起草のエージェントの範囲を広げた）と 3.7-002（正解の選択肢だけが問題文の事実を理由に書いていた）。選択肢だけの解答役が外れたのは 3.3-001・3.3-002・3.5-002・3.8-005 など、数字で決まる問題。学んだことは `plan/README.md` の「この試験で足すこと」に5項目足した。
  - 問題文の語数の警告が2問に残る（3.6-001 は119語、3.8-005 は135語）。必要な事実を残すために了承し、3.8-005 はユーザーに見てもらう。
  - ユーザーの作風の確認を待つ問題が15問ある（`./dev author-status ccar-p-2612` の「ユーザー 作風の確認」）：b01 の5問と b02 の5問（最初の2バッチは全問）、b03〜b07 から無作為と判断が割れたもの（3.4-005、3.5-005（最初の段階のドロップダウン）、3.6-003、3.7-003、3.8-005）。
  - 次は D1（ロードマップの「2」の順番）。ユーザーに進むかを聞く。
- 2026-12-14：試作8問のレビューと作風の確認が終わった（`review/pilot.md`、`review/verdicts.json` で8問とも `pass`・`user: ok`）。量産の前に、ほかのスキルのまとめ資料（工程2）、差への方針（工程3）、計画（工程4）を分野ごとに進める（`docs/ccar-p-2612/batches.md` の「2」。D3 の残りから）。
- 2026-12-14：ユーザーが「試作に進んで」と指示した（ドロップダウンの配置は、答えの名前の長さでアプリが横と下を切り替える方針に決定）。作問ガイドの案と試作の計画は、この指示をもって試作に使う。試作のあとの作風の確認で直す。
  - 量産用のブランチ `app/ccar-p-2612-batches` を `app/ccar-p-2612-dropdown` から作った（setup → notes → plan → dropdown → batches の順に分岐。どれも未マージ）。
  - 試作の計画にドロップダウンの問題を2問足した：`3.8-004`（YES/NO。授業の文字起こしのタグ付けで、毎分の最初に集中した要求の 429。均すこと・共通の指示のキャッシュが Yes）、`3.2-004`（主体。資産運用会社の CRM エージェントで、トークンの交換・保管・送信時の付加・権限の絞り込みを、アプリ・認証情報の保管庫・CRM に割り振る）。試作は 3.2・3.8 を4問ずつの8問。
  - `docs/ccar-p-2612/batches.md`（CCDV-F 2612 の手順を試験IDだけ変えて使う）、`dev` の `codex` と `author-status` に `ccar-p-2612` を足した。試作の指示書は `codex-088`。Codex のブランチ `content/ccar-p-2612-author` はユーザーが `main` から作る。
- 2026-12-14：ドロップダウンの問題の取り決めの案を書いた（`app/ccar-p-2612-dropdown`。`app/ccar-p-2612-plan` から分岐）。**ユーザーが承認した（2026-12-14）。** 下の「Claude の案として足した決まり」と仮の数（形ごとの数）も、この案のまま進める。
  - 共通の取り決めの案：`docs/data-format.md` の「2-5」（型 `dropdown`、答えの一覧 `choices`、行は `options`、`answer` は行 → 答えの対応、`select` は行の数）、`schema/question.schema.json`、作問ガイドの「4-6」と、それに合わせた「2」「3」「4-1」〜「4-5」「6」の直し。
  - 計画：`plan/README.md` に「ドロップダウンの問題」（計画の `choices` と `rows`）、`plan/targets.json` に `dropdown`（13問、6行は5問まで、yes-no 7・phase 3・actor 3。形ごとの数は仮）。1つのスキルに置く数は制限しない（ユーザーの判断。段階・主体の問題は処理の流れを組み立てられるかを問うので、1.1・1.2・1.3・1.4・5.1・5.4 など流れと受け持ちのスキルに集まってよい）。
  - ツール：`tools/validate.py` と `tools/check_ccar_f.py` を対応させ、テストを足した（答えを隠したレビューの問題用紙と採点も、行ごとに答える形に対応）。テスト用の問題に、ユーザーが OK としたサンプル2問（`tests/fixtures/questions/ccar-p-2612/d3/` の 3.8-900 と 3.2-900）を入れた。
  - ユーザーの決定にない、Claude の案として足した決まり：YES/NO は「すべて Yes・すべて No」にしない。行は4〜6行（5行が基本）。選択の形は1つの答えに行の半分より多くを集めない。
  - ユーザーが形式の説明のために見せた参考の問題（Web から写したもの。保険の請求の処理で、Claude・決定的なシステム・権限のある人に仕事を割り振る）は、作問に使わない（ユーザーの指示）。題材と答えの一覧を使い回さないことを `plan/README.md` に書いた。
  - アプリを `dropdown` に対応させた（同じブランチ）。行ごとのドロップダウン（答えの一覧は書いた順）、すべての行が答えるまで「正解を表示」を押せない、答え合わせで行ごとに ✓／✗ と正しい答え、結果画面の見返し、補足の `{a}` は「行1」に置き換える。アプリが知らない型の問題は出題しない。ブラウザのテストを3件足した。
- 2026-12-14：ドロップダウンの問題を足すことにした（「1」の「工程4で決めたこと：ドロップダウンの問題」）。作問ガイドの案の承認は、ドロップダウンの節を足してからまとめて受ける。サンプルの3.2の問題は、試作の 3.2-001（MCP サーバーのトークン）と題材が近い。試作に入れるときは、どちらかの題材を変える。
- 2026-12-14：引き継ぎ（セッションを切り替えるため）。
  - ブランチ：`app/ccar-p-2612-setup` → `app/ccar-p-2612-notes` → `app/ccar-p-2612-plan` の順に分岐していて、どれも main には未マージ（マージはユーザー）。作業ツリーに未コミットの変更はない。
  - 次にすること：(1) ユーザーが作問ガイドの案と試作6問の計画を承認する（直す点があれば直す）。(2) Codex の和訳（`codex-086`）が終わったら工程5（試作）。そのときに `dev` スクリプトの試験の判定に `ccar-p-2612` を足し、`docs/ccar-p-2612/batches.md` と Codex への指示書を作る。(3) 残りのスキルのまとめ資料（工程2）は、試作と作風の確認のあとに量産のバッチで書く。
  - 台帳に足す候補（3.2 のまとめ資料を書いたときに見つけた。まだ足していない）：`managed-agents/secure-deployment.md`、`manage-claude/authentication.md`、`manage-claude/admin-api-keys.md`、`managed-agents/workload-authorization-grants.md`。
- 2026-12-14：工程4を始めた（`app/ccar-p-2612-plan`。`app/ccar-p-2612-notes` から分岐）。
  - 作問ガイドの案 `docs/ccar-p-2612/authoring-guide.md`：CCDV-F 2612 のものをもとに、次を変えた。型の目安（direct 40・symptom 60・tradeoff 70・knowledge 10。新しいサンプルの2問が tradeoff のため）、すべて1つ選ぶ問題、問題文 50〜110語・選択肢 10〜35語、成果物を読ませる問題の書き方、問い方の追加（`binding-constraint`・`fails-first`・`missing-element`）、誤りの手口の追加（`rarer-not-removed`・`control-for-other-property`・`after-the-fact`・`no-tradeoff-claimed`）、規制の名前や提供面の機能の一覧で正誤を決めないこと、CCAR-F・CCDV-F 2612 の自作の問題の題材を使い回さないこと。
  - `plan/targets.json`：スキルごとの数（1スキル3〜6問。1.4・1.6 を6問、2.5 を3問にしたのは仮）、現場12個、材料13個。
  - `tools/check_ccar_f.py` に `--exam ccar-p-2612` を足した（すべて1つ選ぶ、問い方・手口の追加、語数の目安）。
  - 試作の6問：3.8 は symptom（再試行の層が重なって負荷が3倍）・tradeoff（データの所在の義務があるときの障害中の経路）・direct（すべてのツールの再試行を止める提案の評価）、3.2 は symptom（MCP サーバーが全テナントを読める自分のアカウントで動く）・tradeoff（期限のないキーを短い期限の資格情報に。G-3.2-b）・direct（信頼できないコードを動かすコンテナの中の資格情報）。現場は6問とも別。
- 2026-12-14：工程2を試作の範囲から始めた（`app/ccar-p-2612-notes`）。`docs/ccar-p-2612/notes/` に `README.md`、`00-exam.md`、`ts/3.2.md`、`ts/3.8.md` を書いた。
  - `00-exam.md`：判断の原則9つ（P1〜P9）、新旧ガイドのサンプル問題6問の切り口（使い回さない）、新しいサンプルの作風（問題文は80〜100語、選択肢は20〜30語。公式のサンプルは3問とも正解の選択肢が一番長いが、自作の問題ではそうしない）、新旧ガイドの違い（規制の名前で正誤を決めない、など）。
  - 3.2・3.8 は、サブエージェントが1つずつ下書きし、Claude が資料と照らして確かめた。CHANGED・INVERTED の差はない。
  - 3.8 の G-3.8-c（副作用のあるツールの冪等性）は GUIDE-ONLY。問題文に、実際の副作用・すでに終わったかもしれない呼び出しの繰り返し・ツールの側の守りを書いたときだけ正解にする。
  - 3.2 の G-3.2-b（短い期限の連携の資格情報。workload identity federation）は、CCDV-F の G-7.3-g（選択肢に出さない）と違う方針の案。ユーザーが案のとおりに決めた（2026-12-14）。
- 2026-12-14：工程1を `app/ccar-p-2612-notes`（`app/ccar-p-2612-setup` から分岐）で行った。マージは `app/ccar-p-2612-setup` → `app/ccar-p-2612-notes` の順にする。
  - 台帳 `docs/ccar-p-2612/sources.md` に137件を載せ、すべて取得した（`.cache/ccar-p-2612/sources/`）。資料が99件を超えるので、`tools/fetch_sources.py` と `tools/check_ccar_f.py` で番号を3桁（S100 から）も使えるようにした。
  - 新しく足した主な資料：Bedrock・Google Cloud・Foundry・Claude Platform on AWS のページ、データの保持と所在、ワークスペース・API キー・workload identity federation、OpenTelemetry と使用量・費用の API、支出の上限、inference hooks、Managed Agents（自分で動かす形、権限の方針、vault、観測、マルチエージェント）、Agent SDK のホスティング・承認・観測・費用、Claude Code の企業向けの導入・managed settings・プラグインの配布と安全・MCP の管理・監視・データの扱い・Code Review、MCP の認可と安全の手引き、研究記事（評価の統計、評価の環境の揺れ、判定役の調整、差別の評価、信頼できるエージェント、自律の度合い、判断への影響、プロンプトインジェクション、封じ込め、auto mode、AI の支援と技能）。
  - ガイドの用語が資料にあるか確かめた。ほとんどある。資料が薄いのは、副作用のあるツールの冪等性（ガイドのサンプル問題にだけある）、判定役の偏りのうち位置・冗長さ・自分の出力をひいきする偏り（S163・S164 に判定役の調整と自分の選択肢を判定しない例がある）、PII の検出と伏せ字、agent-to-agent の受け渡し、設計記録と運用の手順書。これらは工程2で GUIDE-ONLY として扱い、問題文に書いた事実で解ける形にする（「3-1」の研究記事を足しても、直接の記述は見つからなかった）。
  - 古い版のガイド（S02）の表紙も「Version 1.1」だった。新旧は有効になる日で区別する。
- 2026-12-14：この指示書を作った。工程0の案（試験ID、模試70問、180問と分野ごとの数、スキルの番号、シナリオを持たせない、資料の置き場所、D3 での試作、空の試験を `main` に入れること）と、根拠にしてよい資料に研究記事を足すことを、ユーザーが承認した。`app/ccar-p-2612-setup` にコミットした。
