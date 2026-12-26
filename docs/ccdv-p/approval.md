# Claude Certified Developer – Professional（`ccdv-p`）：取り決めの承認（関門①）

- 状態：**承認済み**（2026-12-26、ユーザー。「1」の8つとも推奨どおり）
- 書いた日：2026-12-26
- 正にする試験ガイド：Version 1.0（2026年11月から有効）。ユーザーが資格ページ（`https://anthropic-partners.skilljar.com/` から）で受け取った PDF：https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1798161300/Claude_Certified_Developer-Professional_Exam_Guide.pdf
  手元にあった Version 1.0 と本文を比べ、違いは、受験の配慮を申し込むページの URL が1つ変わっただけだった

## 1. 選んでもらうこと

| # | 選ぶこと | 案 | 推奨と理由 | 答え |
|---|---|---|---|---|
| 1 | 知識の細かさ | 案1 名前や値で決めない／案2 ガイドが挙げる機能だけ許す／案3 試作で決める | **案1**。サンプル3問は、どれも名前や値を覚えていなくても、問題文の事実で解ける。CCDV-F 2612 と CCAR-P 2612 と同じ決め方。受験体験記でも、6人のうち2人が、暗記より状況の判断だとはっきり書き、ほかの2人の感想も判断寄り（「7」）。1人は API のエラーの知識が要ったと書いているので、エラーと停止の理由の意味は、知っているものとして問う。案2・3にすると、`knowledge` の問題と試作の中身が変わる | 推奨どおり |
| 2 | 複数選ぶ問題を入れるか | 案1 15問入れる（5択で2つ）／案2 入れない | **案1**。このガイドは「multiple-choice and multiple-response items」と、複数選ぶ形式をはっきり挙げている（CCDV-F 2612 と CCAR-P 2612 のガイドは「multiple-choice items」だけ）。15問は、同じ書き方だった CCAR-F と同じ数で、模試70問に平均で約6問出る。サンプル3問は1つ選ぶ問題だけなので、本番の割合は分からない | 推奨どおり |
| 3 | 試作の分野、スキル、問題数 | D2 から7問（2.1 を3問、2.2 と 2.4 を2問ずつ。1問は複数選ぶ問題）／D5 か D7 から | **D2 の7問**。いちばん配分が大きい分野（20%）で、サンプル1と比べられる。この試験だけの問い方（何が拘束になるか）と、おもな型（症状、選び分け、直接）を1回で見られる | 推奨どおり |
| 4 | 補足を付ける用語 | p95、p99、CI、OCR、SLI、SLO、SLA、エラーバジェット、SRE、OpenTelemetry、BM25、OAuth、SSE、Headless mode の14語 | **この14語**。運用と監視の言葉が多い試験なので、CCAR-P 2612 の7語から ADR を外し、監視・検索・接続の8語を足した。その語が出る問題だけに付く | 推奨どおり |
| 5 | OWASP と NIST の文書を、根拠の資料に足すか | 案1 足さない／案2 足す | **案1**。ガイドの 7.2 が名前を挙げるが、資料は Anthropic の公式資料と MCP の仕様に限ると決めてある。攻撃の道筋と対策は、その範囲の資料で書ける。OWASP の項目の番号や名前を問う問題は作らない | 推奨どおり |
| 6 | 古くなった用語の補足6件の文面 | 「4」の案 | **案のとおり**。どれも、今の説明の終わりに1〜2文を足すだけ | 推奨どおり |
| 7 | 6件の今の文面を使う、公開済みの46問も直すか | 案1 直す／案2 直さない | **案1**。旧版の2試験（`ccdv-f` 41問、`ccar-p` 5問）だけで、同じ文面を機械で差し替えられる。問題文・選択肢・正解は変えない。別のブランチで行い、この試験の作業は待たせない | 推奨どおり |
| 8 | 行ごとに答える形式（ドロップダウン）を入れるか | 案1 入れず、関門②で見直す／案2 CCAR-P 2612 と同じ割合（約13問）で入れる | **案1**。体験記9本のどれにも、この形式の話はない。ただし、出ないとも言えない（ユーザーが本番で見た CCAR-P でも、この形式に触れた記事は見つからなかった）。ツールとアプリは対応済みなので、あとから足せる | 推奨どおり |

## 2. 決めたこと（反対がなければ、このまま進める）

| 項目 | 値 | 決め方 | 変えられる時期 |
|---|---|---|---|
| 試験ID、試験の略号、版の期間 | `ccdv-p`、`ccdvp`、開始日も終了日も `null` | 初めての試験。ガイドに有効になる日が書かれていない（「2026年11月」だけ） | 変えない |
| 本番の問題数と、模試の数 | 70問（採点60）、120分、合格720。D1〜D8 に 12・14・8・7・8・6・8・7 | ガイドの値を配分で割る | 公開まで |
| 作る問題数と、分野の割り当て | 180問。D1〜D8 に 31・36・22・18・21・14・20・18 | 採点される数の3倍を配分で割る（端数が同じ D1・D3・D5 では、配分の大きい分野、番号の若い分野の順に足した。CCAR-P 2612 の模試の割り方にならった） | 計画の前まで |
| スキルの番号 | 25個（`plan/targets.json`） | 載っている順 | 変えない |
| 形式 | 1つ選ぶ、複数選ぶ（上の2）。ドロップダウンは使わない | ガイドの形式の欄。本番にほかの形式があるかは、まだ分からない | 関門② |
| 場面の作り方、現場と材料 | 現場12 × 材料13（`plan/targets.json`） | ガイドの対象読者の業界と、スキルの説明 | 関門② |
| 型の配分 | direct 45・symptom 65・tradeoff 60・knowledge 10 | サンプル3問（direct 2・symptom 1）と、スキル25個の動詞 | 関門② |
| 語数 | 問題文 80〜120語（上限140語）、選択肢 12〜32語 | サンプルは問題文78〜82語、選択肢18〜27語。上限140語は、段階6の試しではきつめだった | 関門② |
| 問い方、選択肢の文の形 | `exam.md` の「6」 | サンプルの形 | 関門② |
| 前提の試験、根拠の資料の範囲 | CCDV-F（2612）の範囲は知っているものとする。資料は今の決まりのまま | ガイドの「6」 | 工程1まで |

## 3. 共通の取り決めの変更

| ファイル | 変えるところ |
|---|---|
| `AGENTS.md` の「3」の表 | 1行足す：CCDV-P（`ccdv-p`）、v1.0（2026年11月）、作成中、自作180問（予定）、`docs/ccdv-p/README.md` |
| `data/exams/ccdv-p.json` | 新しく作る |
| `data/editions.json` | `exams` に `ccdv-p` のガイドの URL を足す。`checked` は変えない（この試験だけを確かめたため） |

承認のあと、この内容を `main` に入れる。**アプリに、問題が0問の試験が出る。**

## 4. 用語の補足の直し

41件のうち32件は問題がなく、確かめた日を今日にした（`docs/authoring/terms.json`）。6件は下の表のとおり直した（「今の文面」は、直す前のもの）。残りの HIPAA・ePHI・BAA は、HHS のページが自動の取得を断るので、ユーザーに取得を頼む（検索結果で見たかぎり、説明が変わる改訂はなかった。確かめた日は変えていない）。

| 用語 | 何が変わったか（出どころ） | 今の文面 | 直した案（日本語・英語） | 今の文面を使う公開済みの問題 |
|---|---|---|---|---|
| temperature | 新しいモデルと新しい API の版では、エラーになる（https://platform.claude.com/docs/en/about-claude/model-deprecations.md） | temperature は、LLM（大規模言語モデル）が次に出力するトークン（単語や文字の断片）を選ぶ際のランダムさを調整するパラメーターです。値を低くすると確率の高い候補が選ばれやすくなり、高くすると比較的確率の低い候補も選ばれやすくなって、表現に幅が出ます。物理的な温度を設定するものではありません。 | 今の文面の終わりに足す：「なお、Claude 4.7 以降のモデルでは、初期値以外を指定するとエラーになります。Claude API の `2026-10-21` 版では、どのモデルでも、指定するだけでエラーになります。」／ "On Claude 4.7 and later models, setting a non-default value returns an error. In Claude API version `2026-10-21`, sending this parameter returns an error on every model." | 36問 |
| top_p | 新しいモデルと新しい API の版では、エラーになる（https://platform.claude.com/docs/en/about-claude/model-deprecations.md） | top_p は、次のトークンの候補を確率の高い順に集め、確率の合計が指定したしきい値に達するまでを候補として残す設定です。 | 今の文面の終わりに足す：「なお、Claude 4.7 以降のモデルでは、初期値以外を指定するとエラーになります。Claude API の `2026-10-21` 版では、どのモデルでも、指定するだけでエラーになります。」／ "On Claude 4.7 and later models, setting a non-default value returns an error. In Claude API version `2026-10-21`, sending this parameter returns an error on every model." | 3問（すべて上の36問の中） |
| top_k | 新しいモデルと新しい API の版では、エラーになる（https://platform.claude.com/docs/en/about-claude/model-deprecations.md） | top_k：次に生成するトークンの候補を、確率の高い上位k個に絞る設定です。例えばkが10なら、上位10候補から選びます。 | 今の文面の終わりに足す：「なお、Claude 4.7 以降のモデルでは、初期値以外を指定するとエラーになります。Claude API の `2026-10-21` 版では、どのモデルでも、指定するだけでエラーになります。」／ "On Claude 4.7 and later models, setting a non-default value returns an error. In Claude API version `2026-10-21`, sending this parameter returns an error on every model." | 1問（同じ） |
| extended thinking | いまは「thinking」が機能の名前。extended thinking は、トークン数を固定で指定する以前の方式の名前になり、非推奨（https://platform.claude.com/docs/en/build-with-claude/extended-thinking.md） | extended thinking は、最終的な回答を出す前に、モデルが内部の推論に追加の処理を使う機能です。 | 今の文面の終わりに足す：「いまの Claude では、この機能を thinking と呼びます。extended thinking は、考えるために使うトークン数を固定で指定する以前の方式を指し、Claude 4.7 以降のモデルでは使えません。」／ "Claude's documentation now calls this feature thinking. Extended thinking refers to the earlier form that sets a fixed token budget, which Claude 4.7 and later models do not support." | 9問 |
| Priority Tier | 新しい契約の受け付けが終わった（https://platform.claude.com/docs/en/api/service-tiers.md） | Priority Tier：契約した処理容量の範囲で、Claude APIのリクエストを優先処理するサービス枠です。混雑時の過負荷エラーを減らすことを目的としています。 | 今の文面の終わりに足す：「いまは新しく契約できず、契約済みの組織だけが、契約の期限まで使えます。」／ "New commitments are no longer sold; organizations with an existing commitment can use it until their contract ends." | 1問 |
| FedRAMP | 2026年の規則から、FedRAMP の「認可（authorization）」を「認証（Certification）」と呼ぶ（https://www.fedramp.gov/2026/providers/updating/changes/） | FedRAMP：米国連邦政府が利用するクラウドサービスについて、セキュリティの評価や認可を標準化する制度です。特定のサービスとその対象範囲について評価します。 | 今の文面の終わりに足す：「2026年の規則からは、FedRAMP の認可（authorization）を認証（Certification）と呼びます。」／ "Since its 2026 rules, FedRAMP calls this authorization a FedRAMP Certification." | 1問 |

合わせて46問（1問に2つ以上の用語があるものは1問と数える）：

- temperature（36問）：`ccarp-bj-3.3-output-cap-truncation`、`ccarp-bj-4.4-diagnose-versioned-sampling-rejection`、`ccdvf-bz-d1-009`、`ccdvf-bz-d1-011`、`ccdvf-bz-d1-013`、`ccdvf-bz-d1-022`、`ccdvf-bz-d1-024`、`ccdvf-bz-d2-006`、`ccdvf-bz-d2-016`、`ccdvf-bz-d2-029`、`ccdvf-bz-d2-046`、`ccdvf-bz-d2-050`、`ccdvf-bz-d2-052`、`ccdvf-bz-d4-003`、`ccdvf-bz-d5-001`、`ccdvf-bz-d5-004`、`ccdvf-bz-d5-008`、`ccdvf-bz-d5-014`、`ccdvf-bz-d5-015`、`ccdvf-bz-d5-022`、`ccdvf-bz-d5-026`、`ccdvf-bz-d5-027`、`ccdvf-bz-d5-029`、`ccdvf-bz-d6-001`、`ccdvf-bz-d6-005`、`ccdvf-bz-d6-006`、`ccdvf-bz-d6-010`、`ccdvf-bz-d6-015`、`ccdvf-bz-d6-016`、`ccdvf-bz-d6-020`、`ccdvf-bz-d7-003`、`ccdvf-bz-d7-005`、`ccdvf-bz-d7-013`、`ccdvf-bz-d8-003`、`ccdvf-bz-d8-017`、`ccdvf-bz-d8-019`
- extended thinking（9問）：`ccarp-bj-2.3-manual-thinking-output-budget`、`ccdvf-bz-d2-009`、`ccdvf-bz-d5-006`、`ccdvf-bz-d5-007`、`ccdvf-bz-d5-010`、`ccdvf-bz-d5-012`、`ccdvf-bz-d5-017`、`ccdvf-bz-d5-027`、`ccdvf-bz-d5-030`
- Priority Tier（1問）：`ccarp-bj-4.6-cost-report-period-and-coverage`
- FedRAMP（1問）：`ccarp-bj-5.4-federal-internal-search-boundary`

## 7. 受験体験記で分かったこと（2026-12-26）

CCDV-P の個人の記事9本（受験の記録とはっきり読めるのは6人）を、**問題の形式と、難しさの感想だけ**のために読んだ。問題の中身は写していない。作問の材料にもしない。問題集やダンプを売るサイトは開いていない。

| 見たこと | 分かったこと |
|---|---|
| 知識の細かさ | 2人が、暗記より状況の判断だとはっきり書く。ほかの2人も、事例の読み解きや不具合の切り分けが中心だと書く。初期値や上限を覚える必要があると書いた人はいない。1人は、API のエラーの知識が要ったと書く |
| 1つ選ぶ・複数選ぶ | 3本が挙げるが、どれも試験ガイドの説明として。本番で何問あったかを書いた記事はない |
| 行ごとに答える形式 | どの記事にも話がない。「なかった」と書いた記事もない |
| 問題文の長さ | 長い、読むのに時間がかかる、が多い。1人は、公式サンプルとほぼ同じ長さだと書く |
| 時期 | 6人のうち、2026/12/07 よりあとと分かる受験は1人（12/21 の受け直し）だけ |

記事：https://zenn.dev/ell/articles/6d69158b7293fa 、https://zenn.dev/acntechjp/articles/bc0074cde66605 、https://blog.usize-tech.com/claude-ccdv-p-exam-review/ 、https://blog.usize-tech.com/claude-ccdv-p-review/ 、https://qiita.com/shimizu_432/items/9cb99840b8d586b72839 、https://qiita.com/shimizu_432/items/7e05faa3f8fa3c051e45 、https://qiita.com/tomokoro/items/bc9173741761a42fd1c3 、https://dev.to/indiciumai/how-to-pass-the-claude-certified-developer-professional-certification-exam-mlm 、https://dev.to/bluepanda/why-claude-certified-developer-professional-ccdv-p-is-the-real-benchmark-for-ai-engineers-2mha
