# Claude Certified Developer – Professional（`ccdv-p`）：この試験だけの決まり

- 状態：**工程0の案**（2026-12-26、Claude Code。関門①の承認待ち）
- 読む人：まとめ資料を書くサブエージェント、計画と英文を書くサブエージェント（毎回読む）、レビューする Claude、計画や資料との突き合わせをする Codex
- 共通の決まりは `docs/authoring/authoring-guide.md` にある。ここには、この試験で変わることだけを書く。やり方は写さない

## 1. 根拠の資料と、前提の試験

| 項目 | 値 |
|---|---|
| 正にする試験ガイド | Version 1.0（2026年11月から有効。日は書かれていない）。URL は `sources.md` の S01 |
| 根拠にしてよい資料 | 試験ガイド、Anthropic の公式ドキュメント（Claude API、Managed Agents、Agent SDK、Claude Code）、MCP の仕様、Anthropic の記事と研究記事 |
| 前提の試験 | CCDV-F（`ccdv-f-2612` の範囲）。ガイドの「6」に、その範囲は知っているものとする、とある。その範囲の事実は、説明なしに使ってよい |

- **OWASP Top 10 for LLM Applications と NIST AI RMF**（ガイドの 7.2 が名前を挙げる）は、資料に足さない。項目の番号・名前・分類で正誤を決めない。攻撃の道筋と、それをふさぐ手で問う。
- **公式資料に記述がないか、薄い言葉**：circuit breaker、backpressure、load shedding、SLI・SLO・エラーバジェット、head／tail sampling、failure cohort、shadow mode。ガイドが挙げるので出題してよい。その仕組みと、決め手の事実を問題文に書き、まとめ資料では「ガイドだけ」とする。

## 2. 形式と数

| 形式 | 数 | 備考 |
|---|---|---|
| 1つ選ぶ | 165 | 4択 |
| 複数選ぶ | 15 | 5択で2つ選ぶ。作り方は作問ガイドの「6-1」。1スキルに1問までを目安に、独立した対策が2つ要る話（多層の防御、復旧と再発防止など）に置く |
| ドロップダウン | 使わない | 本番に出るかは分からない（ユーザーも、読んだ受験体験記も。2026-12-26）。関門②で見直す |

## 3. 場面の作り方

**現場 × 材料**（ガイドにシナリオの章がない）。一覧と数は `plan/targets.json`。

- 問題文は1問で完結させ、最初の文で「だれが、どんなシステムを持つか」を書く。
- 動いている本番のシステムを運用する人の話にする（作り始める前の設計の話に寄せない）。

## 4. 型の配分

`direct` 45・`symptom` 65・`tradeoff` 60・`knowledge` 10（180問）

サンプル3問は `direct` 2・`symptom` 1。スキルの動詞は Evaluating 10・Analyzing 9・Applying 6 で、Evaluating を `tradeoff`、Analyzing を `symptom`、Applying を `direct` と見て決めた。

## 5. 語数

| 対象 | 目安 | 上限 |
|---|---|---|
| 問題文 | 80〜120語 | 140語 |
| 選択肢 | 12〜32語 | — |

- サンプルは、問題文が78〜82語、選択肢が18〜27語。関門②で確定する。
- `exam.json` の `words` と同じ値にする。

## 6. 問い方と、選択肢の文の形

| 項目 | 値 |
|---|---|
| 使う `ask` | `first-step`、`most-effective`、`root-cause`、`best-approach`、`evaluate-proposal`、`binding-constraint`（おもに 2.2。ガイドが「どれが拘束になるか」を挙げる）、`select-n`（複数選ぶ問題だけ） |
| 問いに付ける基準 | "best improves reliability"、"should the team take first"、"most directly closes the path" のような、運用の言葉 |
| 「〜せずに」の条件 | 7.1 だけで使う（ガイドに "without exposing production systems" がある）。①目的は満たすが条件を破る誤りと、②効く場所でないところを直す誤りを置く |
| 選択肢の文の形 | 「やり方 ＋ ねらいか理由（so that／since など）」。理由を書くなら、どの選択肢にも同じ重さで書く |

## 7. 知識の細かさ

**名前や値で正誤を決めない。** 仕組みの理解と、問題文の事実で決める。

- 名前、版の文字列、番号、初期値、価格、規制名、提供面（Bedrock など）の対応、統計や分類の名前で決めない。名前を材料として見せるのはよい。
- 応答やエラーの値の**意味を読み取らせる**のは、決め手にしてよい（`stop_reason` の `refusal` など）。
- 混雑（rate limit）・過負荷・拒否・長さ切れ・コンテキスト超過の区別と、それぞれの意味は、知っているものとする。問題文で意味を説明しなくてよい（番号や文字列だけを問う問題にはしない）。
- 選択肢は、機能の名前でなく**効き目**で書く。ガイドが名前を挙げるものは、効き目と一緒なら使ってよい。
- 解くのに要る仕組みは、組織が調べた事実として問題文に書く。規制は、名前でなく義務の中身を書く。
- 存在しない名前（`nonexistent-feature`）を使わない。

## 8. 避けるサンプル問題

| サンプル（試験と番号） | この試験で近いスキル | 切り口（自分たちの言葉で） |
|---|---|---|
| CCDV-P 1 | 2.1 | 失敗をすべて同じ再試行に流している代替の仕組み。混雑・長さ切れ・拒否を見分けて、別々に扱う |
| CCDV-P 2 | 5.2 | 2つを比べる判定役が、先に出たほうを選びがちで、人とも合わない。順番を混ぜて測り直し、合うまで合否を任せない |
| CCDV-P 3 | 7.2 | 問い合わせ文に隠した指示で、別の客の記録を社外にメールする。宛先の許可リストか人の承認と、記録の範囲の制限でふさぐ |
| CCDV-F 2612 1 | 2.1 | ストリーミングで、ブロックの終わりを応答の終わりと取り違え、長さ切れに気づかない |
| CCDV-F 2612 2 | 6.1 | キャッシュの区切りが、毎回変わる質問の後ろに1つだけ。変わる頻度ごとに区切りを置く |
| CCDV-F 2612 3 | 2.3 | 注文番号の代わりに客の名前でツールを呼ぶ。説明と、構造のあるエラーを直す |
| CCAR-P 2612 1 | 1.3 | データの所在、新機能、任せられる実行環境の3つがぶつかる。所在が拘束になる |
| CCAR-P 2612 2 | 2.1 | 支払いツールが、時間切れの再試行で二重に実行される。冪等キーを付ける |
| CCAR-P 2612 3 | 7.1 | 6段階のすべてに人の承認があり、滞る。取り返しのつかない段階だけに残す |

原則（冪等にする、最小権限にするなど）は、別のシステムと別の決め手でなら使ってよい。

## 9. この試験だけの正解の決まり

- **人の承認が要件の問題**（1.1、7.1、8.2、8.3）では、自動の判定・確信度・プロンプトの指示を正解にしない。承認は、判断できる人に移す。

## 10. 補足を付ける用語

p95、p99、CI、OCR、SLI、SLO、SLA、エラーバジェット、SRE、OpenTelemetry、BM25、OAuth、SSE、Headless mode（文面は `docs/authoring/terms.json`）

## 11. スキルの一覧

番号は、ガイドに載っている順に付けた。変えない。

| 番号 | 題名（ガイドの表記） | 主な型 | 見せる材料の目安 | 問題数 |
|---|---|---|---|---|
| 1.1 | Multi-Agent Orchestration | tradeoff | trace、architecture | 8 |
| 1.2 | Durable Execution and State Management | direct | architecture、incident | 8 |
| 1.3 | Architecture Selection at Scale | tradeoff | metrics、cost-usage | 7 |
| 1.4 | Context and Memory Architecture | tradeoff | trace、cost-usage | 8 |
| 2.1 | Reliability Engineering for Claude Services | tradeoff | error-log、metrics | 9 |
| 2.2 | Scale and Throughput Management | symptom | metrics、requirement | 9 |
| 2.3 | Production MCP and Change Management | direct | rollout-plan、config | 9 |
| 2.4 | Retrieval and Knowledge Grounding at Scale | tradeoff、symptom | eval-results、trace | 9 |
| 3.1 | Telemetry and Instrumentation | direct | trace、config | 8 |
| 3.2 | Production Monitoring and Alerting | symptom | metrics | 7 |
| 3.3 | Trace Analysis at Scale | symptom | fleet-telemetry | 7 |
| 4.1 | Complex Failure Diagnosis | symptom | trace、error-log | 9 |
| 4.2 | Incident Response and Learning Loops | tradeoff | incident、process | 9 |
| 5.1 | Evaluation System Design | tradeoff | eval-results、process | 7 |
| 5.2 | LLM-as-Judge Engineering | symptom | eval-results | 7 |
| 5.3 | Online Quality Measurement | symptom | metrics、eval-results | 7 |
| 6.1 | Cost Architecture at Scale | tradeoff | cost-usage | 7 |
| 6.2 | Latency Engineering | symptom | trace、metrics | 7 |
| 7.1 | Runtime Guardrail Systems | tradeoff | architecture、config | 7 |
| 7.2 | Threat Defense and Adversarial Testing for Agentic Systems | symptom | red-team、architecture | 7 |
| 7.3 | Identity, Secrets, and Audit at Scale | direct | config | 6 |
| 8.1 | Parallel Agent Orchestration for Engineering Work | tradeoff | fleet-telemetry | 5 |
| 8.2 | Verification and AI Code Review Operations | symptom | process、eval-results | 4 |
| 8.3 | Unattended and Event-Driven Agent Operations | direct | incident、process | 4 |
| 8.4 | Organization-Wide Coding Agent Configuration | direct | config、process | 5 |
