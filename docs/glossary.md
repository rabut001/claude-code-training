# 訳語の対応表

和訳で使う訳語をそろえるための表です。Codex が和訳しながら追記していきます。
「英語のまま」は、訳さずにそのまま書く用語です。

| 英語 | 訳語 | メモ |
|---|---|---|
| agent | エージェント | |
| workflow | ワークフロー | |
| orchestrator / worker | オーケストレーター / ワーカー | |
| prompt | プロンプト | |
| system prompt | システムプロンプト | API の `system` パラメーターは英語のまま |
| context window | コンテキストウィンドウ | |
| context engineering | コンテキストエンジニアリング | |
| token | トークン | |
| prompt caching | プロンプトキャッシュ | |
| tool | ツール | |
| tool use | ツール使用 | `tool_use` ブロックは英語のまま |
| guardrail | ガードレール | |
| prompt injection | プロンプトインジェクション | |
| human-in-the-loop | ヒューマンインザループ（人による確認） | 初出だけ括弧で補足してよい |
| evaluation / eval | 評価 | 「eval」を名詞で使う場合も「評価」 |
| latency | レイテンシ | |
| throughput | スループット | |
| retrieval | 検索（リトリーバル） | RAG の文脈では「検索」 |
| hallucination | ハルシネーション | |
| stakeholder | ステークホルダー | |
| least privilege | 最小権限 | |
| Messages API | 英語のまま | |
| Message Batches API | 英語のまま | |
| MCP server | MCP サーバー | |
| context | コンテキスト | |
| turn | ターン | user / assistant は、説明文ではユーザー / アシスタント。API の値として記す場合は英語のまま |
| content block | コンテンツブロック | |
| delta | 差分 | ストリーミングの文脈 |
| streaming | ストリーミング | |
| blocking | ブロッキング | |
| asynchronous / synchronous | 非同期 / 同期 | |
| concurrency | 並行処理 / 並行数 | 処理方式か同時実行数かに応じて使い分ける |
| exponential backoff | 指数バックオフ | |
| jitter | ジッター | |
| rate limiting | レート制限 | |
| retry | 再試行 | |
| truncation | 出力の途切れ | 出力上限などで生成が途中で切れること |
| stop sequence | 停止シーケンス | API の識別子は英語のまま |
| token counting | トークンカウント | |
| extended thinking | 英語のまま | 回答前に、モデルが内部の推論に追加の処理を使う機能 |
| payload | ペイロード | |
| endpoint | エンドポイント | |
| route | API ルート | API の文脈。root の「ルート」と同じ問題に出るときは「API ルート（route）」 |
| schema | スキーマ | |
| typed contract | 型で定めた契約 | |
| regression | リグレッション | |
| held-out set | 調整用とは別のセット | プロンプトなどの調整用データから分離した評価用データ |
| ground truth | 正解データ | |
| mock | モック | 動詞は「モック化する」 |
| unit test / integration test | 単体テスト / 結合テスト | |
| deterministic / probabilistic | 決定論的 / 確率的 | |
| idempotency / idempotency key | 冪等性 / 冪等性キー | |
| observability | 可観測性 | |
| operability | 運用のしやすさ | |
| structured log | 構造化ログ | |
| secret store | シークレットストア | |
| credential | 認証情報 | |
| authorisation | 認可 | |
| authentication | 認証 | |
| invariant | 不変条件 | |
| circuit breaker | サーキットブレーカー | |
| stateless | ステートレス | |
| compaction | 圧縮 | 会話履歴を要約する文脈 |
| grounding | グラウンディング | |
| citation | 引用 | 根拠となる検索箇所などの引用 |
| fine-tuning | ファインチューニング | |
| few-shot | 英語のまま | 少数の入出力例をプロンプトに含め、望む応答の形や規則を伝える方法 |
| untrusted data | 信頼できないデータ | |
| blast radius | 被害の影響範囲 / 影響範囲 | 文脈に応じて使い分ける |
| calibration / calibrated | 較正 / 較正された | 確信度の文脈 |
| confidence | 確信度 | |
| acceptance criteria | 受け入れ基準 | |
| data residency | データレジデンシー | |
| deployment topology | デプロイ構成 | |
| prefix | プレフィックス | |
| alias | エイリアス | |
| pin a version | バージョンを固定する | |
| rollout / rollback | 展開 / ロールバック | |
| staging | ステージング | |
| graceful degradation | グレースフルデグラデーション | codex-267 の指定。以前の訳は「適切な機能の縮退」、動詞句は「適切に機能を縮退させる」 |
| parser / schema validator | パーサー / スキーマバリデーター | |
| memory file | メモリーファイル | CLAUDE.md などを指す一般名詞 |
| sampling | サンプリング | |
| greedy | 貪欲法による | |
| greedy decoding | 貪欲デコーディング | |
| logit | ロジット | |
| floating-point arithmetic | 浮動小数点演算 | |
| serving stack | 配信基盤 | モデルを実行して応答を提供する基盤 |
| training corpus | 学習コーパス | |
| next-token prediction | 次トークン予測 | |
| thinking token | 思考トークン | |
| reasoning token | 推論トークン | |
| overfitting | 過学習 | |
| generalisation | 汎化 | |
| cache breakpoint | キャッシュの区切り | |
| cache hit | キャッシュへのヒット | |
| cache read / cache write | キャッシュ読み取り / キャッシュ書き込み | 文中では「キャッシュの読み取り / 書き込み」としてもよい |
| model tier | モデル階層 | |
| time-to-first-token | 最初のトークンまでの時間 | |
| harness | 実行基盤 | エージェントの実行を制御する仕組み |
| synthesis | 情報統合 | 複数の情報をまとめて結論を出す文脈 |
| tenant | テナント | |
| knowledge base | ナレッジベース | |
| parametric memory | パラメーターに蓄えた記憶 | |
| sentiment tagging | 感情ラベル付け | |
| boilerplate | 定型文 | |
| frontier model | 最先端のモデル | |
| cost attribution | 費用の配賦 | 機能などへの費用の割り当て |
| tokenisation | トークン化 | |
| subagent / sub-agent | サブエージェント | |
| autonomy / agency | 自律性 | |
| routing | ルーティング | 動詞は「振り分ける」 |
| prompt chaining | プロンプトチェーン | |
| parallelisation | 並列化 | |
| voting | 投票 | |
| sectioning | 分割 | 並列化の方式 |
| evaluator-optimiser / evaluator-optimizer | 評価者・最適化者 | ワークフローパターン |
| hook | フック | |
| generator | 生成ツール | スキーマから型などを生成するツール |
| side effect | 副作用 | |
| control flow | 制御フロー | |
| trace | トレース | |
| self-hosted / self-hosting | セルフホスト | |
| managed deployment | マネージド環境へのデプロイ | |
| context isolation | コンテキストの分離 | |
| entity | エンティティー | |
| context pruning | コンテキストの枝刈り | |
| context bloat | コンテキストの肥大化 | |
| task isolation | タスクの分離 | |
| prefill / prefilling | 事前入力 | アシスタントターンの冒頭を指定する文脈 |
| defensive parsing | 防御的な解析 | |
| chain of thought / chain-of-thought | 思考の連鎖 | |
| true positive | 真陽性 | |
| near-miss case | 紛らわしい非該当ケース | 分類の境界を説明する文脈 |
| delimiter | 区切り | |
| code fence | コードフェンス | |
| structural / semantic validation | 構造の検証 / 意味の検証 | |
| client-side tool / server-side tool | クライアント側ツール / サーバー側ツール | |
| built-in tool / custom tool | 組み込みツール / カスタムツール | |
| pagination | ページ分割 | |
| attack surface | 攻撃対象領域 | |
| primitive | 基本要素 | MCP の文脈 |
| resource | リソース | MCP の文脈 |
| transport | トランスポート | |
| embedding | 埋め込み | |
| parameterised query | パラメーター化クエリー | |
| sanitise | 無害化する | |
| indirect prompt injection | 間接的なプロンプトインジェクション | |
| jailbreak | ジェイルブレイク | |
| exfiltration | データ流出 | |
| data minimisation | データ最小化 | |
| redact | 秘匿化する | |
| entitlement | アクセス権 | |
| defence in depth | 多層防御 | |
| capability restriction | 機能制限 | |
| content moderation | コンテンツモデレーション | |
| fail-open / fail-closed | フェイルオープン / フェイルクローズ | |
| linting | 静的検査 | |
| secret manager | シークレットマネージャー | |
| delegated token | 委任トークン | |
| principal | 主体 | 認可の文脈 |
| identity model | アイデンティティーモデル | |
| rotation | ローテーション | キーや認証情報の更新 |
| Plan mode | 英語のまま | 変更前にコードや要件を調べ、進め方を計画として提示するモード |
| Headless mode | 英語のまま | 対話画面を使わず、コマンドラインやスクリプトから処理を実行する非対話形式のモード |
| custom slash command | カスタムスラッシュコマンド | |
| project memory | プロジェクトメモリー | |
| agent memory | エージェントメモリー | |
| integration layer | 連携層 | |
| parametric knowledge | パラメーター内の知識 | |
| quota | 割り当て量 | |
| temperature | 英語のまま | 次のトークンを選ぶ際のランダムさを調整するパラメーター。低い値では高確率の候補が選ばれやすく、高い値では比較的低確率の候補も選ばれやすい |
| top_p | 英語のまま | 次のトークンの候補を確率の高い順に集め、累積確率のしきい値で候補を絞るパラメーター |
| p95 / p99 | 英語のまま | 95 / 99パーセンタイル。レイテンシなら、測定値の95% / 99%がその値以下に収まることを表す |
| OCR | 英語のまま | 画像中の文字を認識してテキスト化する処理 |
| SKU | 英語のまま | 商品の種類や仕様を区別する在庫管理単位 |
| CI | 英語のまま | 継続的インテグレーション。コードの変更を取り込み、ビルドやテストを継続的に実行する開発の仕組み |
| I/O | 英語のまま | 入出力。ネットワーク通信やファイルの読み書きなど |
| base64 | 英語のまま | 画像などのバイナリーデータを文字列で表す符号化方式 |
| patch | 修正を適用する | ソフトウェア保守の文脈で、動詞として使う場合 |
| lexical retrieval / lexical search | 字句検索 | |
| semantic retrieval / semantic search | 意味検索 | |
| reranking / reranker | リランキング / リランカー | |
| rank fusion | 順位融合 | |
| chunk / chunking | チャンク / チャンク分割 | |
| provenance | 来歴 | 出典の改訂版や位置などを含む情報 |
| ingestion | 取り込み | |
| span | スパン | トレースを構成する処理区間 |
| tail latency | 遅い側のレイテンシ | |
| interlock | インターロック | |
| audience | 対象 | トークンの意図された受信者。フィールド名は英語のまま |
| scope | スコープ | 認可の文脈 |
| discovery | 探索 | ツールや認可サーバーを発見する処理 |
| progressive discovery | 段階的な探索 | |
| snapshot | スナップショット | |
| recall | 再現率 | 検索や評価の文脈 |
| recall@k | Recall@k | 訳さない（ユーザー）。recall@10 は「Recall@10」。単独の recall は「再現率」 |
| handoff | 引き継ぎ | |
| rubric | 評価基準 | |
| checkpoint | チェックポイント | |
| adjudication | 審査 | フィードバックの妥当性などを判定する文脈 |
| triage | トリアージ | |
| accountable owner | 責任を持つオーナー | |
| due diligence | デューデリジェンス | |
| artifact | 成果物 | |
| holdout | 最終評価用の集合 | 調整に使わない評価データを指す場合 |
| fixture | フィクスチャー | テストの固定入力や環境 |
| cluster randomization | クラスター無作為化 | |
| cohort | コホート | |
| confounding | 交絡 | |
| statistical power | 検出力 | |
| correlation ID | 相関ID | |
| residual risk | 残余リスク | |
| automation bias | 自動化バイアス | |
| anchoring | アンカリング | |
| pseudonymization / pseudonymized | 仮名化 / 仮名化された | |
| de-identification | 非識別化 | |
| erasure | 消去 | 個人データの権利対応の文脈 |
| business associate agreement | 業務提携契約 | 略語BAAは英語のまま |
| covered entity | 対象事業者 | HIPAAの文脈 |
| electronic protected health information | 電子保護医療情報 | 略語ePHIは英語のまま |
| data protection impact assessment | データ保護影響評価 | 略語DPIAは英語のまま |
| confabulation | 作話 | |
| requirements discovery | 要件調査 | 単にdiscoveryとある場合も、要件を調べる文脈ではこの訳を使う |
| service level indicator | サービスレベル指標 | 略語SLIは英語のまま |
| service level objective | サービスレベル目標 | 略語SLOは英語のまま |
| service level agreement | サービスレベル合意 | 略語SLAは英語のまま |
| error budget | エラーバジェット | |
| runbook | 手順書 | |
| release manifest | リリースの構成一覧 | |
| decommissioning | 廃止 | サービスの運用終了の文脈 |
| reasoning effort | 推論の労力 | APIの識別子としてのeffortは英語のまま |
| zero-shot | 英語のまま | 入出力の実例を含めないプロンプトの文脈 |
| progressive disclosure | 段階的な開示 | |
| placeholder | プレースホルダー | |
| just-in-time retrieval | 必要な時点での検索 | |
| surface | 利用環境 / 出力先 | 製品の利用環境か、応答とツール引数の出力先かで使い分ける |
| managed settings | 管理された設定 | |
| permission policy | 権限方針 | |
| command hook / prompt hook / agent hook | コマンドフック / プロンプトフック / エージェントフック | |
| unattended run | 無人実行 | 対話的な操作なしに動く実行 |
| strangler wrapper | ストラングラー方式のラッパー | |
| in-place rewrite | 既存箇所での書き直し | |
| line coverage | 行カバレッジ | |
| monorepo | モノレポ | |
| frontmatter | フロントマター | |
| factory | ファクトリー | テストデータ生成の文脈 |
| accessor | アクセサー | |
| enum | 列挙型 / 列挙値 | 型か個々の値かに応じて使い分ける |
| fallback | フォールバック | |
| hunk | ハンク | 差分のまとまり |
| docstring | 英語のまま | |
| architecture decision record | アーキテクチャ決定記録 | 略語ADRは英語のまま |
| incident postmortem | 障害事後分析 | |
| chargeback | チャージバック | |
| call graph / call chain | 呼び出しグラフ / 呼び出しの連鎖 | |
| manifest | 構成一覧 | 保存した作業状態などの一覧 |
| stratified random sampling | 層化無作為抽出 | |
| lost in the middle | 英語のまま | |
| notice period | 通知期間 | |
| governing law | 準拠法 | |
| liability cap | 責任上限額 | |
| payment intent | 決済インテント | |
| partial capture | 部分売上確定 | |
| structured outputs | 構造化出力 | |
| strict tool use | 英語のまま | |
| Managed Agents | 英語のまま | |
| protected health information | 保護医療情報 | 略語PHIは英語のまま |
| zero data retention | ゼロデータ保持 | |
| tool result clearing | ツール結果の消去 | |
| constrained decoding | 制約付きデコーディング | |
| adaptive thinking | 英語のまま | |
| LLM judge | LLMの採点役 | |
| identity provider | アイデンティティープロバイダー | |
| bearer token | bearerトークン | |
| Auto mode / Manual mode | 英語のまま | |
| server-managed settings | サーバー管理設定 | |
| path-scoped rules | パスで範囲を絞るルール | |
| formatter | フォーマッター | |
| request（API・サービスへの） | リクエスト | 「要求」にしない |
| version（モデル・ライブラリーの） | バージョン | 「版」にしない。文書のeditionは「版」 |
| suite（評価用のケースの集まり） | 評価セット | CCDV-P 5.1-004 は問題別の申し送りに従い「評価スイート」、full suite は「スイート全体」 |
| control（リスクへの） | 対策 | |
| provider（モデルの） | モデル提供者 | 「提供会社」は、教育サービスなど別の会社だけに使う |
| draft decision record | 決定記録の草案 | |
| draft ADR | アーキテクチャ決定記録（ADR）の草案 | 問題文の初出。以降は「ADR」 |
| draft SLA | SLA の草案 | |
| staff | 担当者 / 職員 / 係員 | 会社は担当者、病院・役所・通関業者などは職員、空港などの窓口は係員。問題内でそろえる |
| employee | 従業員 | |
| finance / support / operations（部門名） | 財務部門 / サポート部門 / 運用部門 | |
| traffic | トラフィック | |
| supplier（小売の仕入れ） | 仕入れ先 | |
| alerting | アラートを出す | 監視の文脈 |
| table（データベース） | テーブル | |
| backoff | バックオフ | |
| turnaround | 送るまでの時間 など | 問題文の期限に結び付く言い方にする |
| headless（Claude Code） | 英語のまま | Headless modeと同じ表記方針 |
| index / indexing（検索） | インデックス / インデックスの作成 | 確認済みのCCAR-P 2612の訳に合わせる |
| playbook | 手引き | |
| credential vault | 認証情報保管庫 | |
| workload identity | ワークロードID | |
| coordinator | 調整役 | |
| runtime | 実行環境 | CCAR-P 2612の確認済み訳に合わせる |
| organization policy | 組織ポリシー | |
| release channel | リリースチャネル | |
| settlement（決済） | 精算 | |
| commit trailer | コミットトレーラー | |
| deferred processing | 遅延処理 | 後から実行する処理 |
| acceptance set | 受け入れ用の評価セット | |
| typed note | 文字で入力された記録 | スキャンしたFAXとの対比 |
| threat model | 脅威モデル | |
| off-cycle payment | 定例外の支払い | 給与計算の文脈 |
| underwriter | 引受審査担当者 / 融資審査担当者 | 保険と融資の文脈で使い分ける |
| in-network / out of network | 保険会社の提携先（ネットワーク内） / 提携外（ネットワーク外） | 保険の文脈。以降はネットワーク内外の区分で表せる |
| release gate | リリース判定 | 合格してから利用を開始するための評価 |
| payoff quote | 一括返済額の見積もり | ローンの文脈 |
| hardship request | 返済困難への対応を求めるメッセージ | 借り手の支援の文脈 |
| discharge summary | 退院サマリー | |
| retirement（モデルの） | 提供終了 | |
| engagement letter | 委任契約書 | 法律事務所の文脈 |
| contractor | 業務委託の担当者 | 開発者などの外部の契約者。利用契約者とは区別する |
| voucher | 金券 | 宅配の苦情対応の文脈 |
| section（ナレッジベースの区分） | セクション | |
| transcript（会話の記録） | 会話記録 | |
| accreditation（教育機関の） | 認証評価 | 単位の認定と区別する |
| page / paging（運用チームへの） | 通知する / 通知 | モデルやツールのcall＝呼び出しと区別する |
| rating（利用者が付ける点） | 評価点 | evaluation＝評価と区別する |
| contribution / contributor（リポジトリへの） | コードの提供 / コードの提供者 | フォーラムなどへの投稿と区別する |
| injection surface | インジェクション攻撃の対象領域 | channel＝経路と区別する |
| client library（APIの） | APIクライアントのライブラリー | 顧客を指すclientと区別する |
| classifier / classifier model | 分類器 | CCAR-P 2612の確認済み7.2-004に合わせる |
| revert（gitでマージした変更を） | （マージ後に）元に戻す | レビューで作成者に返す「差し戻し」と区別する |
| workspace-scoped key / Admin API key | （その）ワークスペース用のキー / Admin API キー | 「ワークスペースキー」は、別の古い種類の名前 |
| coverage（医療保険） | 保険適用 | 「補償」は損害保険の言葉。line coverage＝行カバレッジと区別する |
| payer（医療保険） | 保険者 | 「支払者」は通じにくい |
| policy number / exclusions（保険） | 証券番号 / 免責事由 | |
| referral form / prior authorization | 紹介状 / 事前承認 | 医療保険の文脈 |
| redline | 赤入れ | 「修正履歴」は、履歴の機能と読める |
| lookup（注文・記録など） | 照会 | 「検索」だと、探す処理に読める |
| title / passage / retrieve | 題名 / 一節 / 取得 | search（検索）と一緒に出るとき |
| retrieval（search と区別するとき） | 取得 | 根拠を取得する過程全体。search は、その中で一節を見つける「検索」の段階 |
| check / confirm | 検査 / 確認 | 自動の検査を「確認」にしない |
| hold / pause（支払い） | 保留 | |
| throttling | 処理速度を落とす制御 | |
| alert | アラート | |
| vendor | ベンダー | provider（モデルの）＝モデル提供者と区別する |
| execution infrastructure | インフラ | harness＝実行基盤、runtime＝実行環境と区別する |
| output cap | 出力上限 | 平均の出力の要件には使わない |
| verbatim | 一字一句そのまま | |
| release gating / binding constraint / tracked（評価） | リリースの可否を判定する / 実際に制約になっている / 評価対象の | |
| index file | インデックスファイル | 検索の index は「インデックス」 |
| freight forwarder | 貨物運送取扱業者 | |
| SRE | SRE | 初出は SRE（サイト信頼性エンジニアリング）と補足する |
| Yes/No criteria | Yes/No で判定する基準 | Auto mode / Manual mode は既存の行に従い、英語のまま |
| gap（割合の差） / workload | 差 / ワークロード | workload を「処理」にすると processing と衝突する |
| backpressure | バックプレッシャー | |
| hybrid search | ハイブリッド検索 | |
| agentic search | エージェント型検索 | 公式の日本語版ガイドに合わせる |
| failover | フェイルオーバー | fallback（フォールバック）と区別する |
| gateway | ゲートウェイ | |
| autoscaler | オートスケーラー | |
| supervisor (agent) | スーパーバイザー | 人の上司と読めるときは「スーパーバイザーエージェント」 |
| evaluation gate | 評価ゲート | |
| judge model | 採点役のモデル | |
| masking | マスキング | |
| trace store | トレースの保存先 | |
| screening service / verdict | 審査サービス / 判定 | ツール呼び出しの審査の文脈 |
| customer lookup tool | 顧客検索ツール | CCDV-P 7.1-002 の問題別の申し送り。注文・記録などの lookup＝照会と区別する |
| primary model | プライマリーモデル | |
| precision | 適合率 | 検索や評価の文脈 |
| false-positive rate | 偽陽性率 | |
| groundedness | グラウンデッドネス（groundedness） | 問題文の初出だけ英語を添える。2回目からは「グラウンデッドネス」 |
| confidence interval | 信頼区間 | |
| standard error | 標準誤差 | |
| cluster (the standard error) by … | （標準誤差を）…ごとにクラスター化する | 統計の文脈 |
| paired comparison | 対応のある比較 | |
| branch ruleset | ブランチルールセット | GitHub の保護の設定 |
| Cohen's kappa | コーエンのカッパ係数 | 2回目からは「カッパ係数」 |
| stratified sample | 層化サンプル | |
| cascade / router | カスケード / ルーター | モデルの使い分けの設計 |
| BM25 | BM25 | 補足だけで説明する |
| retriever | 検索器 | |
| tool search tool | ツール検索ツール | |
| toolset | ツールセット | MCP コネクターの設定 |
| intent（会話の分類） | 意図 | 決済の intent＝インテントと区別する |
| noise（コードレビュー） | ノイズ | 指標の意味は問題の原文に書かれている範囲だけ訳す |
| grader | 採点役 | |
| code reviewer | コードレビュアー | |
| coding agent | コーディングエージェント | |
| caller | 呼び出し側 | サービスやコードの呼び出しの文脈 |
| effort sweep | effort の設定を一通り試すこと | |
| request handler | リクエストハンドラー | |
| persistent disk | 永続ディスク | |
| shared session store | 共有セッションストア | |
| sandbox | サンドボックス | |
| contextual embeddings | コンテキスト付き埋め込み | |
| contextual BM25 | コンテキスト付き BM25 | |
| agreement（採点） | 一致度 | 人のラベルや判定との一致の度合い |
| thinking | 思考 | extended thinking、adaptive thinking は既存の行に従う |
| lead agent | リードエージェント | |
| backlog | バックログ | メッセージキューの文脈 |
| mapping rule | マッピングルール | データ移行の文脈 |
| tracer | トレーサー | トレースを記録する仕組み |
| best effort | ベストエフォート | |
| orchestration service | オーケストレーションサービス | |
| main agent | メインエージェント | |
| agent team | エージェントチーム | |
| message stream | メッセージストリーム | |
| fork（セッション） | フォーク | |
| dynamic workflow | 動的ワークフロー | |
| file checkpointing | ファイルのチェックポイント機能 | |
| rewind | 巻き戻す / 巻き戻し | restore＝復元する、と区別する |
| session store | セッションストア | |
| durable storage | 永続ストレージ | |
| durable queue | 永続キュー | |
| permission callback | 権限のコールバック | |
| shutdown grace period | シャットダウンの猶予期間 | |
| data feed | データフィード | |
| memory store | メモリーストア | |
| handoff note | 引き継ぎメモ | |
| threshold compaction | しきい値による圧縮 | |
| orchestrator-workers | オーケストレーター・ワーカー | ワークフローパターン |
| cache entry | キャッシュエントリー | |
| cache lifetime | キャッシュの有効期間 | |
| operator priority | 運用者の優先度 | 指示の優先順位の文脈 |
| memory tool | メモリーツール | memory store＝メモリーストアと区別する |
| programmatic tool calling | プログラムによるツール呼び出し | |
| ramp limit | 使用量の増加速度の制限 | 使用量の水準に対するレート制限と区別する |
| load balancer | ロードバランサー | |
| refresh token | リフレッシュトークン | |
| client credentials flow / authorization code flow | client credentials フロー / authorization code フロー | OAuth のフロー名 |
| prompt store | プロンプトストア | |
| metadata | メタデータ | |
| trace context | トレースコンテキスト | |
| opaque identifier | 意味を読み取れない識別子 | トレースの識別子などの文脈 |
| telemetry | テレメトリー | |
| metric / metrics store | メトリクス / メトリクスストア | |
| counter / label（メトリクス） | カウンター / ラベル | |
| cardinality | カーディナリティー | |
| hash group | ハッシュグループ | |
| collector | コレクター | テレメトリーの収集処理 |
| sampler | サンプラー | |
| baseline | 基準値 | 監視の文脈 |
| cluster（会話の分析） | クラスターに分ける / クラスター | 動詞 / 名詞。標準誤差のクラスター化と区別する |
| incident | インシデント | |
| assertion | アサーション | 評価で必須の手順などを検査するもの |
| trajectory / reference trajectory | 軌跡 / 基準の軌跡 | エージェントの実行の評価の文脈 |
| outcome grader | 結果の採点役 | |
| calibration（採点役の） | 較正 | 確信度の較正と同じ訳語 |
| test-retest kappa | 再テストのカッパ係数 | |
| disclaimer | 免責の注意書き | |
| answer coverage | 回答の網羅率 | |
| retrieval recall | 検索の再現率 | |
| saturation / saturated（評価セットの） | 飽和 / 飽和している | |
| pass@k / pass^k | 英語のまま | `@` と `^` を区別する |
| allowlist | 許可リスト | |
| outbound traffic | 外向きの通信 | |
| package registry | パッケージレジストリー | |
| release freeze | リリース凍結 | |
| workload identity federation | ワークロードID フェデレーション | |
| federation rule | フェデレーションルール | |
| service account | サービスアカウント | |
| identity token | ID トークン | |
| access token | アクセストークン | |
| subject（トークンの） | サブジェクト | |
| TLS-terminating proxy | TLS を終端するプロキシ | |
| red-team exercise | レッドチーム演習 | |
| port（プログラムの） | 移植する | |
| worktree | worktree | 英語のまま |
| fan-out | ファンアウト | |
| webhook | Webhook | |
| paging service | 通知サービス | |
| idle | アイドル状態 | セッションの状態 |
| managed denylist | 管理された拒否リスト | |
| drop-in directory | ドロップイン用ディレクトリ | |
| migration Skill | マイグレーション用の Skill | データベースの移行 |
| query tuning | クエリーの調整 | |
| catch rate | 検出率 | 不具合の検出の文脈 |
| code search | コード検索 | |
| handler | ハンドラー | |
| stack trace | スタックトレース | |
| personal access token | 個人アクセストークン | |
| environment variable expansion | 環境変数展開 | |
| Master Services Agreement | サービス基本契約 | |
| schedule（契約書の） | 別紙 | |
| jurisdiction | 法域 | |
| supplier（商取引の契約当事者） | 供給者 | 小売の仕入れ先と区別する |
| screening step | 選別ステップ | 文書の関連性を判断する処理 |
| tool definition | ツール定義 | |
| section header | 節の見出し | |
| contested | 異論のある | 調査結果や数値の文脈 |
