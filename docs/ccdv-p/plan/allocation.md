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

## D4 Diagnosis and Operations（18問。2026-12-26）

切り口の番号は `notes/ts/<スキル>.md` の Question angles の番号。目安は `parallel.md` の「4」（direct 5・symptom 9・tradeoff 4、複数選ぶ2）。

### 4.1（9問）

ほかの自作の3試験の正解の文を検索し、切り口3（失敗を隠すツール。ccarf-og-2.2-002、ccdvf2612-og-4.2-008）を外した。切り口5は、CCDV-F 2612 と CCDV-P のサンプル1に近いので使わない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-4.1-001 | evidence | symptom | single | 4 | origin (data) | 呼び出しも結果の扱いも正しく、答えが結果と合っているなら、原因はツールが読む元のデータにある | tool-agent | trace | 一部の品目だけ答えが違う。ツールの結果と答えは合うが、結果が正しい記録と違う | どの層が正しいかを、証拠で1つずつ示す。索引の新しさ（2.4-007）の話にしない |
| ccdvp-og-4.1-002 | evidence | direct | single | 9 | non-deterministic failures | 保存した同じ要求を何度か送ると、モデルの揺れか、上流の入力の違いかが分かれる | background-jobs | error-log | 同じ仕事がときどき失敗し、やり直すと通るので、終わりにしようとしている | `first-step`。失敗した要求の全文が保存してある。直すのでなく、切り分ける手を問う |
| ccdvp-og-4.1-003 | evidence | symptom | single | 10 | retrieval-grounding failures、agent harness | 検索で見つかったことと、モデルに渡ったことは別 | knowledge-assistant | trace | 検索の記録には正しい一節があるのに、「載っていない」と答える。要求の中のツールの結果は途中で切られている | 渡っていた話（2.4-009）と、症状も正解も逆。一節は検索の結果の中にあり、結果を短くする段で途中から切られた、とはっきり見せる（順位が低くて渡らない 2.4-001 と、症状も分ける） |
| ccdvp-og-4.1-004 | evidence | symptom | single | 足した切り口（tools） | origin (tools) | ツールの結果にあるのは、送られた文字だけ。単位のない数を、Claude は確かめられない | tool-agent | trace | 請求の答えの金額だけが、何倍も大きい。呼び出しは正しく、答えの数字はツールの結果と同じ。保存された記録も正しい | 切り口8から替えた（1.1-002 と同じ理解だった）。もとの資料は S203（道具の結果は、読んで分かる形で返す）と S63。どの層が正しいかを証拠で示す。元のデータが違う話（4.1-001）と分ける。計算させない |
| ccdvp-og-4.1-005 | evidence | symptom | single | 11 | origin (model output) | モデルが「した」と言うことは文章で、実行した証拠ではない | web-application | incident | 「受付番号を作りました」と答えたのに、その回のトレースに呼び出しがない | 二重の支払いや冪等キーの話にしない。ほかの回は呼び出しも番号もあると書く |
| ccdvp-og-4.1-006 | evidence | symptom | single | 足した切り口（harness、非決定） | non-deterministic failures、agent harness | 1つの応答の中の複数のツール呼び出しは、終わる順がまちまち。結果は、順番でなく呼び出しの ID で結び付ける | web-application | error-log | 1件ずつ調べると正しいのに、2件を一度に調べたときだけ、ときどき2件の答えが入れ替わる。ツールの記録では、どちらの結果も正しい | 切り口2から替えた（7.1-005 と同じ筋だった）。ガイド外（`tool_use` の ID）。もとの資料は S63。原因を言わずに、入れ替わるのは後から出した呼び出しが先に終わった回だけ、という証拠を見せる |
| ccdvp-og-4.1-007 | evidence | symptom | multi | 6、7 | multi-agent failures | 引き渡しの所を1つずつ見る。まとめ役の書き直しで細部が失われ、断られた応答は「見つからない」に見える | multi-agent | trace | 報告書の1つの節は細かい所が違い、別の節は「情報はない」と書く。前者はサブエージェントの報告が正しく、後者は空の応答と `refusal` の停止の理由が残っている | 2つの症状に1つずつ手が対応する。まとめ役は自分たちのコード。原因の名前を書かない |
| ccdvp-og-4.1-008 | evidence | symptom | single | 1 | multi-turn、agent harness | エージェントが知っているのは、要求に入っているものだけ。履歴の欠けは、モデルが弱くなったように見える | long-running-agent | incident | 別のワーカーに移った会話だけ、済んだ手順をくり返し、自分の決めたことと食い違う | S209 の話を写さない。圧縮は動いていないと書く。文脈の方針は 1.4。履歴の一部が欠けていることを見せるが、答えとして言い切らない。**捨てた（b42 の4回目。選択肢だけで、形から当てられる指摘が2回直しても消えなかった。4.1-010 で作り直す）** |
| ccdvp-og-4.1-009 | mechanism | symptom | single | 12 | agent harness、multi-turn | ツールの結果のあとに文を足すと、Claude はそこで番を終えることを覚える | tool-agent | error-log | ツールを呼んだあと、空の応答で終わることが多い。停止の理由は正常な終わり | ガイド外（結果のあとの文）。使うツールは、すべてチームのコードが動かすと書く |
| ccdvp-og-4.1-010 | mechanism | symptom | single | 予備（まとめ資料の表の下の Reserve） | agent harness、multi-turn | サーバー側のツールのくり返しが上限に達すると、応答は `pause_turn` で一度止まる。最後の答えではなく、応答をそのまま送り返すと続きをする | chat-assistant | trace | 調べ物の多い質問でだけ、途中までの調べで答えが終わる。エラーはなく、停止の理由は `pause_turn` | 4.1-008 の作り直し（切り口は別）。ガイド外（`pause_turn`）。資料は S14。出力の長さ切れ（2.1-007）や、空の応答（4.1-009）と、症状も手も分ける。検索などのサーバー側のツールだけを使い、チームのコードが動かすツールはないと書く。意味は問題文で説明しない。Resumable Messages は使っていない筋にする。選択肢は、正解だけが症状を言い直す形にしない |

数の内訳（9問）：symptom 8・direct 1、evidence 7・mechanism 2、複数選ぶ1（4.1-008 を 4.1-010 に替えたあと）。材料は trace 5・error-log 3・incident 1。「ガイド外」3問。

### 4.2（9問）

ほかの自作の3試験の正解の文を検索し、切り口12（プロンプトの変更を評価の関門に通す。ccdvf2612-og-2.3-008）を外した。「postmortem findings」は、切り口11の問題で一緒に問う。切り口7・8は使わない（7 は 6 と近く、8 は 5.3 と重なりうる）。**切り戻し（rollback）が正解になるのは 4.2-001 だけ。**

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-4.2-001 | fit | tradeoff | single | 1 | mitigation、rollback | 切り戻しに要るのは、よい版であって、確かめた原因ではない | chat-assistant | incident | プロンプトを公開した直後から答えが悪くなった。原因は分からない。前の版はすぐ戻せる | `first-step`。前の版に依存するものがないことを、技術の事実で1つだけ書く。会話ごとに版を固定する話（2.3-009）にしない |
| ccdvp-og-4.2-002 | fit | tradeoff | single | 2 | rollback | 公開のあとに書かれた状態を、古い版が読めなければ、版は戻せない | long-running-agent | architecture | 新しい版は作業の記録を新しい形で書き、前の版はそれを読めない。悪いのは、足した1つの段階だけ | 切り戻しは誤り。悪い段階だけを、設定で止める |
| ccdvp-og-4.2-003 | evidence | symptom | single | 3 | triage、outage | 変えていないサービスにも同じエラーが出ているなら、原因は公開でなく、共通の頼り先にある | web-application | metrics | プロンプトを公開したあと、過負荷のエラーで失敗し始めた。公開していないサービスも同じように失敗している | 過負荷のエラーだけにする（CCDV-P サンプル1を避ける）。ブレーカーの設計は 2.1。知らせは人向けの話にしない |
| ccdvp-og-4.2-004 | evidence | symptom | single | 4 | triage、quality regression | 始まりの時期と影響の範囲が違うなら、原因は別々で、手当ても別々 | multi-tenant-service | incident | 2つの利用者の集まりが、別の日から答えが悪いと言う。切り戻しで片方だけ直った | 残りを、2つ目の障害として、その範囲と始まりに合う変更に照らす。S208・S209 の話を写さない |
| ccdvp-og-4.2-005 | fit | tradeoff | single | 5 | mitigation | 害を確かに止める、いちばん狭いスイッチを使い、モデルの外に置く | tool-agent | config | 下流のサービスが変わり、エージェントの1つの書き込みツールが誤った更新を始めた。読むだけの仕事は正常 | 自分たちのループで動かすエージェントにする。7.1 と重なりうる。社外へのデータの送信にしない |
| ccdvp-og-4.2-006 | mechanism | direct | single | 足した切り口（下流のデータ） | rollback、mitigation | 切り戻しが変えるのは、これから作る答えだけ。悪い版が作って保存した結果は残る | document-pipeline | incident | 要約を作って保存する仕組みを前の版に戻し、新しい文書は直ったのに、利用者はまだ誤った要約を見ている | 切り口6から替えた（1.2-006 と同じ理解だった）。悪い版が動いた間の分だけを、よい版で作り直す。プロンプトキャッシュを消す手（答えを保存していると取り違える）を誤りに置く。記憶の話（7.2-001 と近い）にしない |
| ccdvp-og-4.2-007 | mechanism | direct | multi | 9 | communication | 呼ぶ側のシステムと利用者に要るのは、原因の推測でなく、範囲と影響 | shared-gateway | process | 障害の間、1つの機能が簡略な動き方をする。呼ぶ側のサービスは途中の結果を完全なものとして保存し、画面の知らせは「原因を調べています」だけ | 2つの症状に1つずつ手が対応する（応答の状態の欄、知らせの中身）。2.1-010（機能ごとの縮退）と分ける。会議や人への連絡を選択肢にしない |
| ccdvp-og-4.2-008 | evidence | direct | single | 10 | regression evaluations | 障害から作った課題は、障害を起こした版で失敗して、はじめて役に立つ | eval-pipeline | eval-results | 障害のあとに足した課題が、悪い版でも全部通る。課題は短く、報告は長い会話から来ていた | 原因は分かって直したと書く。判定役が人と合わない話にしない（CCDV-P サンプル2） |
| ccdvp-og-4.2-009 | evidence | direct | single | 11 | monitoring coverage、postmortem findings | 公開前の評価は、本番の経路にだけある故障を見つけられない | web-application | process | 一部の要求が、設定を誤った経路に回っていた。公開前の評価は正しい経路を直接呼ぶので通る。振り返りの案は、評価の課題を増やすだけ | `evaluate-proposal`。呼び出しは成功していたと書く。しきい値や指標の決め方は 3.2 |

数の内訳（9問）：tradeoff 3・symptom 2・direct 4、fit 3・mechanism 2・evidence 4、複数選ぶ1。「ガイド外」なし。D4 の18問では direct 5・symptom 10・tradeoff 3、evidence 11・mechanism 4・fit 3、複数選ぶ2（目安は direct 5・symptom 9・tradeoff 4、evidence 11・mechanism 4・fit 3）。
