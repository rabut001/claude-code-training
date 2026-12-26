# 割り当て表（計画の前に、指揮役が書く）

書き方は `docs/authoring/plan-loop.md` の「1」。「形」は `exam.md` の「0」（作り方は `docs/authoring/forms.md`）。この試験では「問う理解」のほかに「問う用語」も書く（`exam.md` の「3」）。書くのは指揮役だけ。分野ごとに表を1つ足す。

D2 の「形」は、2026-12-26 に「問う理解」から後で付けた。`b03` までの問題は、付ける前に作ったもので、形に合わせて直さない。

## D2 Production Integration, Reliability, and Knowledge Grounding

試作の7問だけ（関門①で決めた数）。**2026-12-26 に、新しい方針で割り当て直した。** 残りの29問は、下の「D2 の残り」にある。2.3 は試作では作らない。

- 「状況」は `plan/targets.json` の `settings`（システムの種類）。
- もとにするもの：「見本N」とあるものは、`review/style-redesign.md` の「4」の見本（ユーザーが方向を了承した英文）を計画に起こす。「前の問題」とあるものは、今の問題の筋を残し、新しい長さと決まりに合わせて書き直す。
- 切り口の番号は、作り直した Question angles の番号。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | もとにするもの、メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.1-001 | evidence | symptom | single | 6 | cross-platform fallbacks、per-platform feature parity | 同じモデルでも、プラットフォームごとに受け付ける要求が違う | document-pipeline | error-log | 別のプラットフォームに切り替えると、文書抽出の要求だけが invalid-request エラーになる | 見本2 |
| ccdvp-og-2.1-002 | mechanism | direct | single | 1 | circuit breakers | 失敗が続くときは待たずに失敗させ、試しの呼び出しで復旧を見る。再試行の待ちを延ばすのとは役目が違う | web-application | incident | 長い障害の間、同期の呼び出しがスレッドを使い切り、Claude を使わないページまで止まる | 見本1 |
| ccdvp-og-2.1-003 | mechanism | direct | multi | 4 | cross-model fallbacks | 切り替えで rate limit を避けられるのは、行き先が別の上限を持つときだけ | shared-gateway | error-log | 混雑のときに2つ目のモデルへ切り替えても楽にならない。2つは同じ上限を分け合う | 前の問題（ユーザーは「問題なし」）。割合の数値を言葉にする。上限を分け合うことは、版で変わる事実なので書いてよい。「到着順に並ばせる」誤りは、正解とも読めるので差し替える |
| ccdvp-og-2.2-001 | mechanism | symptom | single | 1 | token throughput（どの上限が拘束になるか） | キャッシュは入力の上限しか楽にしない。最大出力を下げても、使っていない分は空かない | document-pipeline | metrics | 長いレポートを、どれにも同じ節まで毎回書かせていて、混む時間に断られる。出力トークンだけが上限に近い | 前の問題（ユーザーは「問題なし」）。割合を言葉にし、「上限は書いた分だけを数える」の説明を消す。`binding-constraint` を使う |
| ccdvp-og-2.2-002 | mechanism | symptom | single | 5 | backpressure | 処理の上限が外にあるとき、働き手を増やしても進まない | background-jobs | metrics | キューが伸びるとワーカーが増えるが、完了は速くならず、rate limit エラーばかりになる | 見本3 |
| ccdvp-og-2.4-001 | evidence | symptom | single | 3 | hybrid search、reranking | 最初の検索は候補を見つけ、reranker は並べ直す | knowledge-assistant | eval-results | 正しい一節は候補に入っているが、順位が低くて渡されない | 見本4。4番（裏返し）は D2 の残りで使わない |
| ccdvp-og-2.4-002 | fit | tradeoff | single | 7 | agentic search versus RAG | agentic search は、前の結果で次の検索を決められる | tool-agent | trace | 1つの記録が次に見る記録を名指しするのに、検索は1回だけで、答えが途中で終わる | 前の問題（ユーザーは「問題なし」）。件数・時間・順位の数値を言葉にし、業務（加盟店、期限）の話を減らす |

数の内訳（7問）：型は symptom 4・direct 2・tradeoff 1、形式は single 6・multi 1。数値で決まる問題は0。状況は document-pipeline だけ2問で、ほかは1問ずつ。

見本5（time to first token と parallel tool execution）は、6.2 の計画のときに使う。

### D2 の残り（29問。2026-12-26）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。「ガイド外」は、ガイドの本文だけでは解けず、公式ドキュメントの名前かふるまいを知っていることが要る問題（`exam.md` の「7」）。ほかの自作の3試験の正解の文を語で検索し、筋が重なる切り口（2.1 の10・11、2.2 の4・8・10・11、2.3 の7）を外した。

#### 2.1（6問）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.1-004 | mechanism | direct | single | 3 | retry and backoff design | 待つ長さはサーバーが知らせる。全員が同じ間隔で待つと、また同時に断られる | background-jobs | error-log | どのワーカーも決まった秒数だけ待って再送し、そろってまた断られる | 正解の鍵は、知らされた待ち時間に従うこと。ジッターだけで決めない。急な増え方の上限（2.1-009）を混ぜない |
| ccdvp-og-2.1-005 | fit | tradeoff | single | 5 | cross-region fallbacks | 1つのリージョンだけのエンドポイントは、そのリージョンと一緒に止まる。広い範囲のものは、許された地域の中で回り道できる | multi-tenant-service | requirement | 1リージョンのエンドポイントが止まった。処理してよい地域は決まっている | ガイド外（エンドポイントの種類）。その種類が何かは、版で変わる事実として書いてよい。地域の条件は設定の要件として1文だけ |
| ccdvp-og-2.1-006 | mechanism | symptom | single | 7 | distinguish … safety refusals | 拒否はエラーでなく、正常な応答の停止の理由で届く。途中までの出力やツール呼び出しは使わない | tool-agent | trace | Claude が断った応答の、途中までのツール呼び出しをエージェントが実行してしまう | ガイド外（途中の出力の扱い）。G-2.1-a を守る。ほかの試験に「停止の理由を見て拒否を別に扱う」だけの問題があるので（ccdvf2612-og-2.4-002、ccarp2612-og-3.8-005）、途中までの出力を使ってしまう症状にする |
| ccdvp-og-2.1-007 | evidence | symptom | single | 8 | distinguish … context-window stops | 文脈がいっぱいのときは、入力を減らす。出力の上限を上げても、送り直しても変わらない | long-running-agent | trace | 長いセッションの後半で応答が途中で終わり、出力の上限を上げて送り直しても同じになる | 停止の理由の名前を出すなら「ガイド外」。止まり方は1種類だけにする（CCDV-P サンプル1を避ける） |
| ccdvp-og-2.1-008 | fit | tradeoff | single | 9 | graceful degradation | 動く部分は残し、落とした部分は落としたと分かる形で出す | web-application | architecture | Claude が止まる間、ページ全体を止めるか、古い答えを黙って出すかになっている | 2.1-002（サーキットブレーカー）と、症状も正解の手も分ける。呼び出しを速く失敗させる話にしない。**捨てた（b01 の3回目。2.1-010 で作り直す）** |
| ccdvp-og-2.1-009 | mechanism | knowledge | single | 12 | cross-model fallbacks | 使用量の増え方には、上限の高さとは別の制限がある | chat-assistant | metrics | 予備のモデルに一度に全部を移すと、上限よりずっと下なのに断られる | ガイド外（増え方の制限）。ccdvf2612-og-2.4-001 は週次の仕事の始め方。ここは切り替え先の話にし、試しの分を流しておく手か段階で移す手の一方だけを正解にする |
| ccdvp-og-2.1-010 | fit | tradeoff | single | 9 | graceful degradation | 機能ごとに、質を落として続けてよいものと、止めるものを先に決める。落としたことは見せる | web-application | architecture | 予備の小さいモデルでも通用する機能と、評価に通らない機能がある。障害のとき、どちらにも同じ扱いをしている | 2.1-008 の作り直し。`b04` で作る。008 は、グラフだけを出す手も守れて、2回直しても決まらなかった。ここでは、機能ごとの評価の結果（通る・通らない）を技術の事実として書き、どの機能を予備に回し、どれを止めるかで1つに決まるようにする。予備のモデルは別の上限を持つと書く |

#### 2.2（7問）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.2-003 | evidence | symptom | single | 3 | rate limits as the binding constraint | 要求の数、入力、出力は別々の上限 | eval-pipeline | metrics | 判定役が短い回答を1件ずつ採点し、要求の数の上限だけがいっぱい | `binding-constraint` でもよい。3つの上限の余裕を言葉で書く |
| ccdvp-og-2.2-004 | mechanism | direct | single | 6 | queueing | キューが吸収できるのは、いつか終わる山だけ。流入が処理を上回り続けると、待ちが延びるだけ | web-application | architecture | 利用者が去ったあとに答えが届く。流入はずっと処理より多い | 2.2-002（ワーカーの数）と分ける。働き手を増やす手は誤りに1つまで |
| ccdvp-og-2.2-005 | mechanism | symptom | single | 7 | multi-tenant quota | 到着順の共有キューでは、1つのテナントが全員の容量を使う | multi-tenant-service | incident | 1つのテナントの一括取り込みで、ほかのテナントのチャットが待たされる | 決め手は順番の公平さ。ワークスペースの上限を正解にしない（ccarp2612-og-5.3-002 と重なる） |
| ccdvp-og-2.2-006 | mechanism | symptom | single | 9 | isolation | プロンプトキャッシュはワークスペースごとに分かれる | multi-tenant-service | cost-usage | テナントごとにワークスペースを分けたら、同じ通信量なのに数えられる入力が急に増えた | ガイド外（キャッシュの範囲）。分離が要件でないことを、技術の事実で書く。キャッシュが分かれることは書かない |
| ccdvp-og-2.2-007 | mechanism | direct | single | Must remember（Batches） | batch pipeline design | バッチの中身は後から検証され、誤りは全体が終わってから分かる。先に1件を同期で試す | document-pipeline | error-log | 大きなバッチが、終わってみたら全件同じ無効な要求で失敗していた | ガイド外（検証の時期）。切り口10・11は、ccarf-og-4.5-001・4.5-004、ccdvf2612-og-2.1-002 と重なるので使わない |
| ccdvp-og-2.2-008 | fit | tradeoff | single | 12 | batch economics as the binding constraint | 費用が拘束のとき、上限を上げても進まない | background-jobs | cost-usage | 断られることはないのに予算が先に尽きる。多くは、だれも待たない夜間の要約 | `binding-constraint`。価格の比べは 6.1。金額を書かない |
| ccdvp-og-2.2-009 | mechanism | direct | single | 13 | capacity planning | 上限には山で当たる。種類ごとに、山の要求数と1件あたりの実測トークンで見積もる | chat-assistant | requirement | 1日の平均から見積もったサービスが、毎朝断られる | 計算させない。何を測って見積もるかで決める |

#### 2.3（9問）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.3-001 | mechanism | direct | single | 1 | tool and schema versioning | 呼ぶ側は、すでに持っている定義を使い続ける | mcp-service | rollout-plan | 必須の引数の名前を変えたい。クライアントは一覧を手元に持ち、会話も動いている | 「古い版を並べて残す」が正解になるのは、この問題と 2.3-008 まで |
| ccdvp-og-2.3-002 | mechanism | symptom | single | 2 | remote MCP deployment | 1つのインスタンスだけが持つ状態は、ほかからは見えない。プロトコルはセッションを運ばない | mcp-service | error-log | 台数を増やしたら、後の呼び出しで「その下書きは知らない」と返る | ガイド外（セッションがないこと）。版で変わる事実の書き方に気を付ける。まとめ資料の例（買い物かご）はそのまま使わない |
| ccdvp-og-2.3-003 | mechanism | direct | single | 4 | remote MCP deployment and authentication | 利用者がいない呼び出しには、呼ぶ側そのものの身元が要る | background-jobs | config | 定時の仕事が、技術者のトークンで MCP サーバーを呼び、期限で止まる | ガイド外（client credentials）。保管や入れ替えの話は 7.3 |
| ccdvp-og-2.3-004 | mechanism | direct | multi | 5、6 | migration testing against breaking behavior changes | 壊れ方は2種類。断られる要求は形の一覧で、黙って変わるふるまいは自分たちの課題での比較で見つける | document-pipeline | eval-results | 移行の試しで、まれな形の要求が断られ、別の仕事ではエラーなしに分析が浅くなった | 2つの症状に1つずつ手が対応する。既定値が変わったことは版で変わるので、出すならチームが見つけた事実として書く |
| ccdvp-og-2.3-005 | evidence | direct | single | 8 | model version migrations、prompt updates | 一緒に出した変更は、どちらの影響か分けられない | tool-agent | rollout-plan | 新しいモデルと、関係のないプロンプトの規則を同時に出し、質が落ちた | 切り口7は ccdvf2612-og-5.2-006 と重なるので使わない。規則はモデルの変更と関係ないと書く。いまの利用者への手当ては 4.2 |
| ccdvp-og-2.3-006 | evidence | symptom | single | 9 | platform-specific configuration parity | 同じ設定でも、別のプラットフォームではエラーなしに違うふるまいをする | chat-assistant | architecture | 2つのうち1つのプラットフォームだけ、ツールが返した画像の中身を答えられない | 2.1-001（切り替えで無効な要求になる）と分ける。こちらはエラーが出ず、計画した公開の話 |
| ccdvp-og-2.3-007 | mechanism | symptom | single | 10 | gateway/routing architectures | ゲートウェイは、知らないものをそのまま渡す | shared-gateway | config | クライアントを更新したら、新しい欄のある要求だけが断られる。ゲートウェイは決めたヘッダーだけを通す | ガイド外（ヘッダーと欄の組）。ヘッダーを1つ足す手は、次の更新でまた壊れる |
| ccdvp-og-2.3-008 | mechanism | direct | single | 11 | prompt versioning | 「最新」を指す名前では、編集がそのまま本番に出る | web-application | process | 試しの編集が、すぐに本番の答えを変えた。サービスは名前で最新のプロンプトを読む | 社内の承認の手続きを決め手にしない。版を固定して指す設定で決める |
| ccdvp-og-2.3-009 | mechanism | tradeoff | single | 12 | progressive rollout with rollback | 版は要求ごとでなく、会話ごとに割り当てる | chat-assistant | rollout-plan | 小さな割合で新しい版を出すと、長い会話が途中で失敗したり、書き方が変わったりする | ガイド外（履歴の確かめ）。履歴はアプリが自分で送ると書く。モデルだけの変更では失敗しない |

#### 2.4（7問）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.4-003 | mechanism | symptom | multi | 1、11 | hybrid search、uncertainty declaration | 埋め込みは意味で探すので、記号の一致を落とす。何も見つからないときは、そう返して言わせる | knowledge-assistant | eval-results | エラーコードの質問だけ正しいページが出ない。何も見つからなくても答えを作る | 2つの症状に1つずつ手が対応する。契約の条項番号にしない（ccarp2612-og-4.5-001） |
| ccdvp-og-2.4-004 | evidence | symptom | single | 2 | chunking strategy | 文書をどこで切るかが、1つのまとまりで答えられることを決める | chat-assistant | trace | 番号の付いた手順が途中で切れ、答えが最初の何段かで終わる | 文脈を前に付ける手は、誤りにだけ使う（ccarp2612-og-3.5-004）。出力の長さ切れと読めないようにする |
| ccdvp-og-2.4-005 | evidence | symptom | single | 5 | embedding strategy | 埋め込みのモデルは、その分野の言葉に合っていないと、近いだけのものを返す | web-application | eval-results | 普通の言葉の質問はうまくいき、専門の言葉の質問だけ、関係の薄い一節が返る | 索引の作り直しは選択肢の一部にとどめ、決め手にしない。文字の一致で直る形（記号、部品番号）にしない |
| ccdvp-og-2.4-006 | fit | tradeoff | single | 6 | agentic search versus RAG | RAG は索引を作るときに仕事を済ませるので、答えるときは速い | web-application | requirement | 短い質問が大量に来て、利用者が待つ。検索をすべて agentic search に替える案が出ている | `evaluate-proposal`。2.4-002 と逆の答え。1つの一節で答えられること、待つ人がいることを書く |
| ccdvp-og-2.4-007 | fit | tradeoff | single | 8 | retrieval architecture | 索引の新しさは、最後に作った時までしかない | tool-agent | architecture | 在庫と価格の答えは、変わった直後に誤る。手引きの答えは正しい | 2つの種類の知識に、別々の取り方を当てる |
| ccdvp-og-2.4-008 | mechanism | knowledge | single | 10 | source citation | 引用の細かさは、送ったまとまりの細かさまで | document-pipeline | config | どの答えにも正しいリンクが付くが、指す先が何ページもの文章になる | ガイド外（引用できる単位）。ccdvf2612-og-6.4-004（1つの出典にまとまる）と、症状を分ける |
| ccdvp-og-2.4-009 | evidence | symptom | single | 12 | grounding practices | 根拠が渡っているなら、直すのは使い方 | background-jobs | trace | 正しい一節は渡っているのに、どこにもない条件が答えに足される | 検索を直す手は誤りになる。引用を付ければ必ず正しい、と書かない |

数の内訳（29問）：型は symptom 12・direct 9・tradeoff 6・knowledge 2、形式は single 27・multi 2。「数値」で決まる問題は0。「ガイド外」は10問（ほかに 2.1-007 は、停止の理由の名前を出すかで決まる）。D2 の36問では、型が direct 11・symptom 16・tradeoff 7・knowledge 2、複数選ぶ問題が3問。形は mechanism 21・evidence 9・fit 6・control 0（捨てた 2.1-008 を除く）。

## D3 Observability and Production Monitoring

22問（3.1 が8問、3.2 が7問、3.3 が7問。2026-12-26 夜、並行の「C」）。列の意味は D2 と同じ。切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。

- ほかの自作の3試験の正解の文を語で検索した。CCAR-P 2612 の 3.4（5問）は「何を測って知らせるか」の話なので、同じ筋を使わない：黙って落ちた代わりの経路の割合（001）、ツールごとの失敗率（002）、サブエージェントごとのトークン（003）、テナントごとの合格率（004）、毎日の抜き取り採点を社内だけで行う（005）。
- キャッシュの欄を費用の計算に入れ忘れる話（ccdvf2612-og-5.3-007）も使わない。3.1 の切り口6は、これと重なるので外した。
- 選択肢の長さ、語数、結び方は `parallel.md` の「5」。

### 3.1（8問。`b31`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-3.1-001 | mechanism | direct | multi | 1、11 | distributed traces for tool calls、content-capture configuration | スパンは、その処理を動かした所だけが記録する。本文を記録しない設定でも、自分で付けた ID の文字はそのまま出る | tool-agent | trace | SDK 側のトレースだけを出していて、API の中で動くツール（MCP connector）の時間が見えない。会話の ID の欄に、客のメールアドレスが見える | ガイド外（API 側のトレース）。会話の ID は SDK 側のスパンにだけ出るので、計画で向きを逆にした。2つの症状に1つずつ手が対応する。片方の手がもう片方の前提にならないこと |
| ccdvp-og-3.1-002 | mechanism | direct | single | 2 | distributed traces | 呼び出しと一緒にトレースの文脈を渡したときだけ、1つのトレースにつながる | web-application | trace | 自作の HTTP クライアントで API を呼び、アプリのスパンと Claude のスパンが、別々のトレースとして届く | ガイド外（`traceparent`）。選択肢には名前と効き目の両方を書く |
| ccdvp-og-3.1-003 | evidence | symptom | single | 4 | token and cost metrics | 同じトークンが、トレースの複数の段に出る | shared-gateway | cost-usage | スパンから作ったトークンの集計が、使用量のレポートよりずっと多い。同じスパンは2度届いていない | 数はスパンのものだと書く。差は言葉で書き、読み手に足し算をさせない。`root-cause` でもよい |
| ccdvp-og-3.1-004 | mechanism | knowledge | single | 7a | cache-performance diagnostics | 診断は2つの要求を比べるもので、前の要求でも頼んでいないと比べられない | chat-assistant | config | 公開のあとキャッシュの読み取りがなくなった。ミスのあとに1回だけ診断を頼んだが、答えが返らない | ガイド外（診断の仕組み）。名前とふるまいを組にする。欄の名前だけで決めない |
| ccdvp-og-3.1-005 | mechanism | direct | single | 8 | grounding traceability | 引用の位置は、その要求の中でしか意味を持たない | knowledge-assistant | architecture | 数週間後に「どの文章が根拠か」を調べる。残っているのは答えと、引用の文書の番号だけで、文書は改訂された | 正解は「引用ごとに、引用文と、番号が指す規程の ID・版を記録する」。ccdvf2612-og-6.4-004（出典が1つにまとまる）と分ける。検索の誤りは 2.4 |
| ccdvp-og-3.1-006 | mechanism | symptom | single | 9 | reasoning traceability | 思考の文は、要約を頼まないかぎり空で返る | background-jobs | trace | 応答を全部記録しているのに、思考のブロックが空で、誤った判断をたどれない | ガイド外（表示の設定）。表示の設定をしていない、と書くのはよいが、原因と読める書き方にしない。要約で推論の全部が見えるとは書かない |
| ccdvp-og-3.1-007 | control | direct | single | 10 | content-capture configuration under privacy constraints such as zero-data-retention | ZDR が守るのは Anthropic の側の保存で、自分たちの監視の基盤への写しは守らない | multi-tenant-service | requirement | ZDR で動くサービスが、遅い要求を調べるために、本文ごと外の監視の基盤へ送ろうとしている | 遅さを調べるだけなら、本文のない記録で足りる。規制の名前、契約の話を書かない。「ZDR なら本文の記録はできない」と書かない |
| ccdvp-og-3.1-008 | mechanism | direct | single | 12 | structured log events | 1件ごとの詳しい記録はログのイベントに置き、メトリクスのラベルは種類の少ないものだけにする | document-pipeline | config | 失敗したツール呼び出しを探すために、要求の ID をメトリクスのラベルに足したら、基盤が遅くなり、1件ずつは追えないまま | 4つの選択肢に「ログ」を出し、正解だけの印にしない |

数の内訳（3.1）：型は direct 5・symptom 2・knowledge 1、形は mechanism 6・evidence 1・control 1、複数選ぶ1、「数値」0、「ガイド外」4。

### 3.2（7問。`b32`）

切り口2（最初の文字までの時間）は 6.2 に近く、4・5・11 は、CCAR-P 2612 の 3.4（テナントごとの合格率、毎日の抜き取り採点）と筋が重なるので使わない。10 は予備。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-3.2-001 | evidence | symptom | single | 1 | service level indicators (SLIs) | 成功と数えるのは、状態コードでなく、利用者が使える答えが届いたこと | web-application | error-log | 稼働の指標は緑のままなのに、利用者は途中で止まる答えを報告している。指標は HTTP の状態だけを数える | 指標が何を数えるかを問う。CCDV-F 2612 サンプル1（ブロックの終わりと応答の終わりの取り違え）と、2.1-006（拒否）を使わない |
| ccdvp-og-3.2-002 | mechanism | tradeoff | single | 3 | SLOs、alerting | 呼び出すかどうかは、1件ごとの失敗でなく、エラーバジェットの減る速さで決める | shared-gateway | metrics | 再試行で吸収される短い失敗のたびに呼び出され、何週間も続いた小さな失敗では一度も鳴らなかった | ガイドだけが根拠。減る速さの数値と窓の長さで決めない |
| ccdvp-og-3.2-003 | evidence | symptom | single | 6 | detect quality drift | 決まった評価が横ばいで、本番の点数だけが下がるなら、変わったのは来る質問のほう | chat-assistant | eval-results | 毎日、本番に対して動かす評価は横ばい。生の会話の点数だけが週ごとに下がる。何も公開していない | 正解は、最近の質問を評価の問題と比べること。採点の抜き取り方は 5.3、評価に足すことは 5.1 |
| ccdvp-og-3.2-004 | evidence | direct | single | 7 | dashboards、behavioral regressions | 指標を変更と結び付けるには、どの版が答えたかを、要求ごとに一緒に記録しておく | knowledge-assistant | rollout-plan | プロンプト、設定、振り分けの変更が、別々の利用者へ少しずつ出ていて、質が下がったのがどれのせいか、グラフからは分からない | 1つずつ公開する手は 2.3-005 の答えなので、選択肢に出さない |
| ccdvp-og-3.2-005 | mechanism | symptom | single | 8 | drift after model updates | ふるまいの変化はエラーを出さない。呼ばれなくなったツールは、失敗もしない | tool-agent | metrics | 新しいモデルに移ったあと、エラーなしで終わるのに、やり直しになる仕事が増えた。自分の結果を確かめるツールをほとんど呼ばなくなっていた | 問うのは、何を監視していれば気づけたか。プロンプトの直しを正解にしない。初めから答え（ツールを呼ぶ数）が見えない書き方にする |
| ccdvp-og-3.2-006 | mechanism | symptom | single | 9 | token and cost telemetry、drift after model updates | トークンの基準の値は、1つのモデルのもの | document-pipeline | cost-usage | モデルを替えてから、1件あたりのトークンの知らせが鳴り続ける。文面も答えの長さも前と同じ | ガイド外（モデルごとに数え方が違う）。チームが文面を比べたと書き、数え方が変わったとは書かない。CCDV-P サンプル1（更新のあとの費用の急増）を避ける |
| ccdvp-og-3.2-007 | mechanism | direct | single | 12 | anomalous usage、alerting | 知らせの速さは、もとのデータが届く速さを超えない | long-running-agent | config | 暴走したエージェントの使い過ぎを知らせる仕組みが、組織の使用量のレポートを毎分見ているのに、鳴るのは何時間もあと | ガイド外（使用量のレポートの新しさ）。時間の数字で決めない。レポートが遅れるとは書かない |

数の内訳（3.2）：型は symptom 4・direct 2・tradeoff 1、形は evidence 3・mechanism 4、「数値」0、「ガイド外」2。

### 3.3（7問。`b33`）

切り口4は1と近く（001 の誤りの1つにだけ使った）、9はほかの試験の抜き取りの話（ccarf-og-5.5-002 など）と、12は 3.2-003（来る質問が変わった）と近いので使わない。11は予備。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-3.3-001 | mechanism | direct | multi | 1、2 | sampling strategies | 始まりで決める抜き取りは、失敗を選べない。結果で選んだ集まりからは、失敗の率は出せない | web-application | config | 少しの割合だけを始まりで選んで残していて、まれな失敗のトレースがない。失敗の率も、残ったトレースから知りたい | ガイドだけが根拠。全部を残せないことは量で退ける。2つの正解は、それぞれ独立に正しいこと（失敗は終わってから残す／率は全部の要求の数か無作為の分から出す） |
| ccdvp-og-3.3-002 | mechanism | symptom | single | 3 | sampling strategies | 残すかどうかは、トレースごとに1回だけ決めて、全員が従う | multi-agent | trace | 指揮役、働き手、ツールのサービスが別々に抜き取っていて、多くのトレースで一部のスパンが欠ける | ガイドだけが根拠。スパンは、あるときは正しくつながると書く（3.1-002 と分ける） |
| ccdvp-og-3.3-003 | evidence | symptom | single | 5 | aggregation | 1回ごとの小さなむだは、多くの実行を並べて初めて見える | coding-agents | cost-usage | どのトレースも正しく終わり、おかしく見えない。それでも仕事1件あたりの費用がじわじわ増えた | 前の版と比べる。費用の知らせ（3.2）や、くり返しの上限（6.1）を正解にしない |
| ccdvp-og-3.3-004 | evidence | symptom | single | 6 | failure-cohort analysis | 失敗に多いだけでは手がかりにならない。成功にも同じだけあるかを比べる | tool-agent | fleet-telemetry | 失敗した実行のほとんどが同じツールを呼んでいたので、そのツールを書き直そうとしている | `first-step`。成功した実行はまだ見ていない、と書く |
| ccdvp-og-3.3-005 | evidence | symptom | single | 7 | failure-cohort analysis | 失敗は、最後の文面でなく、最初にうまくいかなかった段でまとめる | background-jobs | error-log | 何千もの失敗が同じ最後の文面で終わる。1件から見つけた原因を直しても、数がほとんど減らない | 問うのは分け方。1件の原因を探す話（4.1）にしない。CCDV-P サンプル1の3つの止まり方を使わない |
| ccdvp-og-3.3-006 | mechanism | symptom | single | 8 | surface systemic issues not visible in individual traces | 決めた規則は、知っている問題しか見つけない。データからまとめると、名前のない問題が見える | chat-assistant | fleet-telemetry | 利用者が不満のまま去るのに、エラーも拒否も長さ切れも記録がない。会話は読み切れないほど多い | 点数を付けるだけの手は 5.3 なので正解にしない。会話を処理してよいことを1文で書く。道具の名前を出さない |
| ccdvp-og-3.3-007 | evidence | symptom | single | 10 | aggregation、quantify | 数える単位は、呼び出しでなく、影響を受けたセッションか利用者にする | knowledge-assistant | fleet-telemetry | 失敗した呼び出しの数では、あるツールの時間切れが断然1位。ほとんどは、少しのセッションがくり返し呼んだもの | 数の大小は言葉で書く。テナントの使い過ぎ（3.2 の切り口11）にしない |

数の内訳（3.3）：型は symptom 6・direct 1、形は evidence 4・mechanism 3、複数選ぶ1、「数値」0。

D3 の22問：型は direct 8・symptom 12・tradeoff 1・knowledge 1、複数選ぶ2（どちらも目安どおり）。形は mechanism 13・evidence 8・control 1 で、目安（9・12・1）より `mechanism` が多い。まとめ資料の切り口で、しくみの理解で決まるものが多かったため。「数値」は0（目安は3まで）。
