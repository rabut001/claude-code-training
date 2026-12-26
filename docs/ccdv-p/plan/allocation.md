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

## D5 Evaluation Engineering and Quality Assurance（21問。2026-12-26）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。ほかの自作の3試験と筋が重なる切り口は `log-d5.md` の表にあり、使わない。程度は言葉で書き、割合や件数の計算で決めない。

### 5.1（7問。`b51`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-5.1-001 | evidence | symptom | single | 4 | contamination | 試行のあとに残った物が見えると、エージェントは解かずに点を取れる | eval-pipeline | trace | 同じ課題を何度も試すうちに点が上がった。トレースでは、前の試行が残したファイルを開いている | 原因の名前（汚染、使い回しの環境）を問題文で言わない。プロンプトで禁じる手がいちばん選ばれそうな誤り |
| ccdvp-og-5.1-002 | fit | tradeoff | single | 6 | behavioral checks | 正しい道は1つとは限らない。最後の状態と、必ず守る手順だけを見る | tool-agent | eval-results | 新しいモデルが別の順でツールを呼び、結果は正しいのに、呼び出しの順を照らす一覧で落ちる | 守らせる手順が1つはあることを、技術の要件として書く（結果だけを見る手が誤りになるように） |
| ccdvp-og-5.1-003 | mechanism | direct | multi | 1、7 | golden sets、coverage gaps、CI/CD evaluation gates | 一覧にない種類の失敗は見つからない。1回ずつの試行では、下がったのか揺れなのか分からない | chat-assistant | eval-results | 公開のたびに合格するのに、いくつもの用件を混ぜた依頼の苦情が続く。同じ版をもう一度流すと、別の件で落ちる | 2つの症状に1つずつ手が対応する。振り返りの手順（4.2）や、本番の標本の取り方（5.3）を決め手にしない |
| ccdvp-og-5.1-004 | fit | tradeoff | single | 8 | CI/CD evaluation gates | 速くて結果の決まる確認は変更のたびに、遅い採点は公開の前に置く | web-application | process | 判定役を含む全部の評価がコミットのたびに走り、開発者が待ちきれずに飛ばす | 待ち時間の数を決め手にしない。CI の中の置き場所の選び分けで決める |
| ccdvp-og-5.1-005 | evidence | symptom | single | 10 | retrieval precision and groundedness metrics | groundedness は、渡された一節に合っているかだけを見る。一節が正しいかは見ない | knowledge-assistant | metrics | groundedness は高いままなのに、利用者は古い文書や関係の薄い文書からの答えを受け取る | 正解は測り方（検索を別に測る）。検索の直し方（2.4）を正解にしない |
| ccdvp-og-5.1-006 | fit | tradeoff | single | 11 | release criteria for prompt changes | 平均は、下がった種類を隠す。種類ごとの下限を、流す前に決める | document-pipeline | rollout-plan | 新しいプロンプトで全体の点は上がったが、数の少ない種類の文書だけ下がった | 割合を書かない。件数の多い種類が平均を動かすことを、問題文で説明しない |
| ccdvp-og-5.1-007 | mechanism | direct | single | 12 | release criteria for model and agent changes | 結果は、モデルと、それを動かすしくみ（プロンプト、ツール、上限）の組に付く | long-running-agent | architecture | 新しいモデルを、ツールなしの呼び出しで評価して合格にしたら、本番のエージェントでは働きが落ちた | 2.3-005（一緒に出した変更を分ける）と分ける。1つの変更だけの話にし、評価の構成が本番と違うことで決める |

選ばなかった切り口：2（ccdvf2612-og-4.1-008）、5（ccdvf2612-og-4.1-006）、3（ccdvf2612-og-6.2-007 に近い）、9（ccarp2612-og-4.7-003 と 4.3-005 に近い）。

### 5.2（7問。`b52`）

公式サンプル2（先に出たほうを選びがちで、人とも合わない判定役。順番を混ぜて測り直し、合うまで合否を任せない）と、筋も正解も重ねない。「人のラベルで測り直す」で正解が決まる問題は2問まで。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-5.2-001 | evidence | symptom | single | 2 | inter-rater reliability | 人どうしが合わないなら、判定役が合うべき的がない。先に基準の意味をそろえる | document-pipeline | process | 要約の判定役がラベルとよく食い違う。同じ要約に2人の専門家が付けたラベルも、同じくらい食い違う | 正解は、基準を決めてラベルを付け直す段を、判定役の調整の前に置くこと。強いモデルに替える手がいちばん選ばれそうな誤り |
| ccdvp-og-5.2-002 | evidence | symptom | single | 1 | calibration against human-labeled data | 合格がほとんどの標本では、ただの一致率は高く見える。人が不合格にした答えだけで見る | chat-assistant | eval-results | 標本の答えのほぼすべてで人と一致するのに、悪い答えが通り続ける。標本のほとんどは良い答え | 一致率の数字を書かない。標本を増やす手は、混ざり方が同じなら効かない。偶然の一致を除く指標の名前だけで決めない |
| ccdvp-og-5.2-003 | evidence | symptom | single | 3 | rubric design | 専門家どうしは合い、判定役が1種類だけで外すなら、評価の基準に書き足りないことがある | web-application | trace | してはいけない助言のあとに注意書きを付けた答えを、判定役だけが合格にする | 専門家どうしは一致していると書く（001 と分ける）。何度も採点して多数決にする手は、同じ基準を読むので効かない |
| ccdvp-og-5.2-004 | mechanism | symptom | single | 5 | bias and position effects | 判定役は、答えの中身でなく、付いている名札にも引かれる | eval-pipeline | config | 採点のプロンプトが2つの答えを「今の版」「改良版」と呼び、中身を入れ替えても「改良版」が勝つ | 「先に出たほう」を症状にしない。順番を混ぜる手は誤りに置き、順番は原因でないと分かる事実を1つだけ書く |
| ccdvp-og-5.2-005 | evidence | symptom | single | 7 | judge drift across model versions | 関係のない複数のアプリが同時に動いたら、共有する判定役を疑う | shared-gateway | metrics | 何も変えていないいくつものアプリの点が、同じ週に下がった。人の抜き取り確認は変わらない。判定役はゲートウェイの別名でモデルを選ぶ | 別名が新しい版へ移ったことを、原因と分かる言い方で書かない。固定のラベル付きの組で判定役を確かめ、モデルの ID を固定する。ccarp2612-og-4.3-004・005 と、症状も正解の手も分ける |
| ccdvp-og-5.2-006 | evidence | symptom | single | 8 | calibration | 並べる力と、合格の線は別。並びが合うなら、線だけを直す | eval-pipeline | eval-results | 判定役と人は答えを同じ順に並べるのに、判定役の合格は人の不合格を多く含む | 線を決めたラベルとは別のラベルで確かめる。点の数字を書かない |
| ccdvp-og-5.2-007 | mechanism | direct | multi | 6、9 | calibration、rubric design | 判定役の答えを見せて付けたラベルは、確かめにならない。判定役は、見せられていない根拠を確かめられない | knowledge-assistant | architecture | 採点者は判定役の結果を見てから付ける。判定役は質問と答えだけを受け取り、検索した一節にない主張も合格にする | 2つの欠陥に1つずつ手が対応する。「分からない」を足す手は決め手にしない（ccdvf2612-og-4.1-003） |

選ばなかった切り口：4（サンプル2と ccarp2612-og-4.3-001 に近い）、10、11、12（予備）。

### 5.3（7問。`b53`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-5.3-001 | evidence | symptom | single | 1 | live-traffic sampling | 評価を付ける利用者は、自分で選んで付けている。その点は全体の質を表さない | chat-assistant | metrics | 利用者が評価を付けた会話だけを採点していて、点は悪い。ほとんどの利用者は用が済み、評価を付ける人は少ない | 「無作為に標本を取る」が正解になるのは、この問題だけ |
| ccdvp-og-5.3-002 | mechanism | symptom | single | 2 | live-traffic sampling | 何を1件として取るかで、見える失敗が決まる | long-running-agent | trace | 返信を1つずつ採点すると良いのに、長い会話の途中で利用者がやめていく | 1つずつの返信には問題がないと書く。判定役の質（5.2）の話にしない |
| ccdvp-og-5.3-003 | mechanism | knowledge | single | 5 | A/B testing | 途中で何度も見て、勝った時に止めると、たまたまの差を選ぶ | web-application | eval-results | 画面で差が付いたらすぐ試験を終えていて、勝った版を公開しても良くならない | 用語（peeking など）を問題文に書かない。件数や有意差の計算はさせない |
| ccdvp-og-5.3-004 | fit | tradeoff | single | 7 | A/B testing | 通信が少ないときは、分けて比べるより、同じ入力を両方に通して1件ずつ比べる | background-jobs | requirement | 利用の少ない社内の道具で、2つのプロンプトの試験が何週間も決着しない | 1回で終わる出力に限る。使える過去の入力があることを書く。数を書かない |
| ccdvp-og-5.3-005 | evidence | symptom | single | 8 | metric selection matched to task type（extraction） | 形が正しいことと、値が正しくそろっていることは別 | document-pipeline | metrics | ほぼ全部が形の確認に通るのに、後ろの工程で、文書に書いてある任意の欄を人が埋め続けている | 文書に値があることと、欄が任意であることを書く |
| ccdvp-og-5.3-006 | evidence | symptom | single | 11 | metric selection matched to task type（retrieval-grounded） | groundedness は、答えなくなっても上がる | knowledge-assistant | eval-results | プロンプトの変更で groundedness は上がったが、聞き直しが増えた。答えのある一節が渡っているのに「見つからない」と返す | 5.1-005（一節が誤り）と分ける。検索は正しく働いていると書く |
| ccdvp-og-5.3-007 | evidence | symptom | single | 予備（低い評価の数） | feedback loops | 低い評価の数は、質だけでなく、評価の付けやすさでも動く。出し方の変わらない信号で確かめる | multi-tenant-service | architecture | 新しいプロンプトと同じ頃に画面が変わり、評価のボタンがメニューの中へ移った。低い評価が大きく減り、チームはプロンプトの手柄と見ている | 指揮役の依頼で、12（版の記録。3.2-004 と重なる）から替えた。正解は、前も後も同じように取れる利用者の行動（聞き直し、同じ依頼のくり返し）で見ること。「無作為に標本を取る」は 001 だけなので、正解にしない。版の記録も正解にしない |

選ばなかった切り口：3・4・9・10（10 は 5.1-002 に近い）、6（2.3-009 に近い。予備）、12（3.2-004 と重なる）。

D5 の数の内訳（21問）：型は direct 3・symptom 13・tradeoff 4・knowledge 1、形式は single 19・multi 2。形は evidence 11・mechanism 6・fit 4・control 0。「数値」は0、「ガイド外」は0。

- 5.3-005 の状況は document-pipeline。5.1-006、5.2-001 と合わせて、分野で3問まで。

## D6 Cost and Latency Optimization at Scale（14問。2026-12-26）

時間も費用も、程度は言葉で書く。足し算や割り算で決まる形にしない。どのスパンがいちばん長いかを読むのはよい。

### 6.2（7問。`b61`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-6.2-001 | mechanism | symptom | single | 1 | time-to-first-token、parallel tool execution | 最初の1語までの待ちは、その前のモデルとの往復で決まる。独立した呼び出しは、1回にまとめられる | chat-assistant | trace | 回答の前に、互いに関係のない3つの照会を1つずつ頼み、最初の1語が遅い | 見本5（`review/style-redesign.md` の「4」）を計画に起こす。筋は見本のまま |
| ccdvp-og-6.2-002 | evidence | symptom | single | 2 | parallel tool execution | 1回にまとめて頼まれても、並べて実行するのはアプリの側 | tool-agent | trace | Claude は1つの応答で独立した呼び出しをいくつも出しているのに、ツールのスパンは1つずつ順に並ぶ | 001 と逆の側。並べて頼ませるプロンプトの手が、いちばん選ばれそうな誤り |
| ccdvp-og-6.2-003 | mechanism | symptom | single | 5 | streaming | ストリーミングは、読む人の待ちを縮めるだけ。全部そろってから使う処理は速くならない | document-pipeline | metrics | 長い JSON をストリーミングに替えたが、次の処理は全部を読み終えてから始まるので、速くならない | 速いモデル、fast mode、effort を下げる手を誤りに置かない |
| ccdvp-og-6.2-004 | evidence | symptom | single | 8 | distinguishing time-to-first-token from total latency | キャッシュは最初の1語を早めるが、書く時間は縮めない | knowledge-assistant | metrics | 最初の1語は目標に入り、入力のほとんどをキャッシュから読むのに、長い答えだけ全体の目標を超える | 速いモデル、fast mode、effort を下げる手を誤りに置かない |
| ccdvp-og-6.2-005 | evidence | symptom | single | 9 | cache checkpointing | キャッシュは使われない間に消える。間が空いたあとの最初の人だけが遅い | web-application | metrics | 目標を外すのは、静かな時間のあとの最初の利用者だけ。その要求だけ、キャッシュの書き込みがあって読み取りがない | ガイド外（前もって温める要求か、長い寿命）。2つの手のうち1つだけを選択肢に出す。費用を見せない。**捨てた（b61 の5回目。6.2-008 で作り直す）** |
| ccdvp-og-6.2-006 | mechanism | knowledge | single | 11 | effort-level tuning、cache checkpointing | 要求の上の段の effort を変えると、キャッシュした部分も作り直しになる | long-running-agent | trace | 易しい番だけ effort を下げたら、その番だけ始まりが遅くなり、キャッシュの読み取りもほとんどない | ガイド外。モデルがメッセージごとの指定に対応すると書く（版で変わる事実）。根拠に S360 を使う |
| ccdvp-og-6.2-007 | mechanism | symptom | single | 12 | effort-level tuning | effort は手順の数と考える量を決める。出力の上限は、文を途中で切るだけ | coding-agents | trace | 決まりきった仕事なのに、長く考え、何度も確かめてから動く。質には余裕がある | 評価で確かめてから下げる。ccdvf2612-og-5.2-002・5.1-001 と、症状（手順の多さ）で分ける |
| ccdvp-og-6.2-008 | evidence | symptom | single | 9 | cache checkpointing | キャッシュは使われない間に消える。書き込みがあって読み取りがない要求は、指示を処理し直している | web-application | metrics | 目標を外すのは、静かな時間のあとの最初の利用者だけ。その要求だけ、キャッシュの書き込みがあって読み取りがない | 005 の作り直し。`root-cause` を使い、直し方でなく原因を選ばせる（直し方を並べると、正解だけが「温め続ける手」になり、選択肢だけで分かった）。誤りも、同じ重さの原因の文にする（例：新しい接続を作る時間、静かな時間のあとに要求が一度に来る、指示の一部が要求ごとに違う）。どれも、使用量の書き込みと読み取り、指示が同じこと、で外れるようにする。ガイド外（消えるまでの時間）。費用を見せない |

選ばなかった切り口：3（1とどちらか）、7（ccdvf2612-og-6.4-005 に近い）、10（ccdvf2612-og-5.3-004 と同じ）、4・6（予備）。

### 6.1（7問。`b62`）

価格、倍率、金額を書かない。キャッシュの区切りを足す・動かす手を正解にしない（公式サンプル）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-6.1-001 | fit | tradeoff | single | 1 | batch-versus-realtime economics | バッチに向くのは、互いに独立した要求。前の結果が次に要る手順には向かない | background-jobs | requirement | 夜の仕事が2つ。1つは1件ずつの分類、もう1つは自前のツールを何度も呼ぶ長いループ。どちらも人は待たないので、両方をバッチにする案がある | 2.2-008（夜の要約をバッチへ）と分ける。決め手は、ループの各段が前の結果を待つこと。人が待つかどうかで決めない |
| ccdvp-og-6.1-002 | mechanism | tradeoff | single | 2 | model routing、caching strategy | キャッシュはモデルごとに分かれる。会話の途中でモデルを替えると、履歴を読み直す | chat-assistant | cost-usage | 長い会話で、番ごとに易しさでモデルを振り分けたら、安いモデルが増えたのに費用が上がり、キャッシュの読み取りが減った | ガイド外（キャッシュの範囲）。会話が長いことを書く。キャッシュが分かれることは書かない |
| ccdvp-og-6.1-003 | fit | tradeoff | single | 3 | cascades across the Claude model family | 段を重ねるやり方は、終わったあとで失敗がはっきり分かる仕事に合う | coding-agents | requirement | 修正の成否は信頼できるテストで分かるが、依頼を読んでも難しさは分からない | 先に難しさを分類する手が、いちばん選ばれそうな誤り。失敗した分が遅れてよいと書く。effort を変える手は出さない |
| ccdvp-og-6.1-004 | evidence | symptom | single | 4 | cascades | ほとんどが次の段へ進む種類では、両方の段の分を払う | document-pipeline | metrics | 段を重ねて費用は下がったが、1つの種類だけ前より高い。その種類は、ほとんどが最初の段の確認に落ちる | 003 は選ぶ話、こちらは動いているものの直し。確認の厳しさは正しいと分かる事実を1つ書く |
| ccdvp-og-6.1-005 | mechanism | direct | single | 6 | cost modeling and forecasting | エージェントの費用は、利用者の数だけでなく、1回の仕事の番の数で決まる。番が進むほど、送り直す履歴が長くなる | tool-agent | cost-usage | 1回の呼び出しの平均と利用者の数で立てた予測が、仕事が長くなるにつれて外れる | 計算させない。何を単位に見積もるかで決める。1.3-002（終わった仕事1つあたりで比べる）と 2.2-009（上限の見積もり）に寄せない |
| ccdvp-og-6.1-006 | evidence | direct | multi | 8、12 | cache diagnostics、fleet-level optimization using usage and cost data | 効く手は、増えているトークンの種類で決まる。診断の種類は、最初に食い違った所を指す | web-application | cost-usage | 毎回キャッシュを書き直していて、診断は `tools_changed` を返す（登録したツールは同じ）。答えは利用者が読むよりずっと長い | ガイド外（診断の種類の名前）。2つの事実に1つずつ手が対応する。3.1-004（診断の頼み方）と分ける。寿命を延ばす手と、出力の上限を下げる手を誤りに置く |
| ccdvp-og-6.1-007 | fit | tradeoff | single | 10（向きを替えた） | per-tenant budget enforcement | 上限は、それを分け合う全員を止める。テナントごとに止めるには、テナントが分かる所で、呼ぶ前に数える | multi-tenant-service | architecture | 1つのテナントが使い切ると、組織の支出の上限に当たり、全テナントが止まった。小さいテナントが多数ある | 使用量のレポートが遅れることは決め手にしない（3.2-007 と重なる）。順番の公平さ（2.2-005）の話にもしない。ワークスペースを分ける手は誤りに置くなら、退ける理由を1つ書く |

選ばなかった切り口：5（1.3-002 と重なる）、7・11（予備）、9（6.2-005 と同じ事実）。

D6 の数の内訳（14問）：型は symptom 7・tradeoff 4・direct 2・knowledge 1、形式は single 13・multi 1。形は mechanism 6・evidence 5・fit 3。「ガイド外」は 6.1-002・006、6.2-006・008 の4問。「数値」は0。`parallel.md` の目安より tradeoff が1つ少なく、symptom が1つ多い。
