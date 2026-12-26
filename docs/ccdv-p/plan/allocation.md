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

## D7 Runtime Guardrails and Production Security（20問。2026-12-26 夜。`parallel.md` の「E」）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。ほかの自作の3試験と重なるので外した筋は、`log-d7.md` の表にある。スキルごとに、まとめ資料ができた順に書く。

### 7.1（7問。`b71`）

切り口1・2・5・6・8は使わない（2は ccdvf2612-og-7.1-001・002・004、6は ccdvf2612-og-1.2-005 と重なる。1は12と、5は11と、8は9と原則が近い）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-7.1-001 | control | direct | single | 9 | approval gates、deterministic enforcement for irreversible actions | 呼び出しを審査するモデルは、承認する人ではない。通した呼び出しは、だれにも届かない | background-jobs | config | 送金は人が承認する決まりなのに、送金のツールが自動審査の設定で、1件がだれにも見られずに実行された | ガイド外（権限の方針の名前）。承認が「多すぎる」話にしない（CCAR-P 2612 サンプル3）。元に戻せるツールの自動審査は残す。金額の境目で決めない（ccarf-og-1.5-001、ccdvf2612-og-1.1-007） |
| ccdvp-og-7.1-002 | control | symptom | single | 3 | PII redactors | 伏せ字の処理が守るのは、その後ろに流れるものだけ | tool-agent | architecture | ツールの結果の個人情報を、Claude が読む前にフックで伏せているのに、トレースの保管先には残っている | ツールの内容を記録する設定であることを書く。フックの名前では決めない。どちらの枠組みのフックかは、言葉で書く |
| ccdvp-og-7.1-003 | mechanism | knowledge | single | 4 | hook-based policy enforcement | エラーで落ちたフックは、拒否したことにならない | coding-agents | error-log | リリースのあと、禁じたコマンドが実行される。方針を守らせるフックは、呼ばれるたびにエラーを出している | ガイド外（フックの失敗の扱い）。禁じる条件は「リリースの凍結の間」。終了コードの番号と時間切れでは決めない |
| ccdvp-og-7.1-004 | control | direct | single | 7 | sandboxing that grants tool and web access without exposing production systems | シェルだけの隔離は、同じホストで動くほかの部品（MCP サーバーなど）を囲わない。全体を囲う境界が要る | coding-agents | architecture | シェルのコマンドだけを隔離したエージェントが、ホストで動く MCP サーバーを通じて本番のデータベースに届いた | 「〜せずに」の条件を使う。Bash のサンドボックスだけを正解にしない。ccdvf2612-og-7.2-001・005 と分けるため、「すでにシェルの隔離がある」ところから始め、許可の確認を省く話にしない |
| ccdvp-og-7.1-005 | mechanism | symptom | single | 10 | refusal handling | 断られた発言を履歴に残すと、次の要求のたびにまた判定される | chat-assistant | trace | 1度断られたあと、その会話だけ、ふつうの質問もすべて断られる。新しい会話は動く | G-2.1-a を守る（別のモデルを選択肢に出さない）。2.1-006（途中の出力を使う）と分ける |
| ccdvp-og-7.1-006 | control | tradeoff | single | 11 | safety fallbacks、destructive-action prevention | 判定が得られないときに止めるか通すかは、操作ごとに決める | multi-tenant-service | incident | 審査のサービスが混雑で答えないと、エージェントの削除がそのまま通る。読み取りは止められない | 両方の要件（削除は審査なしに通さない、読み取りは続ける）を書く。時間切れの値で決めない |
| ccdvp-og-7.1-007 | mechanism | tradeoff | single | 12 | false-positive/false-negative tuning、input/output filtering | 1つのしきい値は、2つの誤りを逆向きに動かす。印の付いたものだけをもう一度見れば、そうならない | web-application | eval-results | 速い検査が無害な要求を多く止める。ゆるめると有害なものが通る | 率は言葉で書く。待ち時間が大事なことを書く。検査そのものが断られる話にしない（ccdvf2612-og-7.1-001） |

数の内訳（7問）：形は control 4・mechanism 3、型は direct 2・symptom 2・tradeoff 2・knowledge 1、複数選ぶ問題は0。

### 7.2（7問。`b72`）

切り口3・8・9・11・12は使わない（3は4と、8は6と、9・11は10と、12は2と近い）。どの問題も、防御をどこに置くかの判断を問う。攻撃の手順と、そのまま使える文面は書かない（道筋は、問いに要る程度の1文にとどめる）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-7.2-001 | evidence | symptom | single | 1 | memory poisoning | 記憶に保存された指示は、もとの文を読んでいないセッションでも働く | background-jobs | trace | 外から来た1通のメールのあと、関係のない仕入れ先のセッションまで、同じ見慣れない決まりに従う | 外のメールを読むセッションは、共有の記憶を参照するだけと書く。記憶が次のセッションで読み込まれることは書かない |
| ccdvp-og-7.2-002 | mechanism | symptom | single | 2 | tool poisoning、secure MCP configuration | ツールの説明は、そのツールが呼ばれなくてもエージェントを動かす | tool-agent | trace | 承認したあとで、遠隔のサーバーの説明が変わった。変わったツールは一度も呼ばれていないのに、別のツールの使い方がおかしくなった | 説明が指示として読まれることは書かない |
| ccdvp-og-7.2-003 | control | direct | single | 4 | the high-risk combination of private data access, untrusted input, and external communication、data exfiltration paths | 取ってくるだけのツールでも、外へ送る口になる | knowledge-assistant | architecture | 顧客のファイルと外のページを読むエージェントを、送信のツールがないので外への口はない、とチームが言う | 「チームが自作した、どのアドレスも開く取得ツール」と書く。公式サンプル3と分けるため、メール、問い合わせ文、別の客の記録を使わない |
| ccdvp-og-7.2-004 | control | symptom | single | 5 | prompt injection | 敵意のある文の要約は、その指示を次へ運べる | multi-agent | architecture | 外のページを読む役と、記録を更新する役を分けたのに、記録が書き換わった | 正解は、決まった欄だけを渡してアプリが確かめること。「信用しないデータと印を付ける」を正解にしない（ccdvf2612-og-7.1-003） |
| ccdvp-og-7.2-005 | control | direct | multi | 6 | prompt injection、defense-in-depth mitigations | 利用者が自分で貼った指示は、外から来た内容の検査では分けられない。効くのは、届く範囲と出口 | coding-agents | red-team | 演習で、社員が貼った「準備用」の文に従い、コーディングエージェントがクラウドの鍵を外へ送れた。ツールの結果の検査は何も見つけなかった | 正解は、鍵に届かなくすることと、出口を絞ることの2つ。貼った文の中身は書かない。「コンテナに入れる」だけの答えにしない（ccdvf2612-og-7.2-005） |
| ccdvp-og-7.2-006 | control | symptom | single | 7 | unsafe-autonomy conditions、attack surface | リポジトリの設定は、モデルが動く前に実行されうる | coding-agents | trace | 外の人のブランチを無人でレビューするエージェントで、ツールの呼び出しもモデルへの要求もないうちに、コマンドが動いた | Agent SDK で動くと書く。ガイド外（設定の読み込み）。設定の値の名前では決めない |
| ccdvp-og-7.2-007 | mechanism | direct | single | 10 | red-team exercise design | 攻撃が成功したかは、返事の文でなく、起きた結果で測る | eval-pipeline | red-team | 返事を採点するモデルは「成功した攻撃はない」と言うが、外向きの記録では、仕込んだ目印のデータが出ている | 正解は、目印のデータの行き先で採点すること。目印のデータを仕込んでいることは問題文に書いてよいが、採点に使っていないと分かるようにする |

数の内訳（7問）：形は control 4・mechanism 2・evidence 1、型は direct 3・symptom 4、複数選ぶ問題が1。

### 7.3（6問。`b73`）

切り口3・6・7・10・11・12は使わない（3・6は細かい交換の手順が決め手になる。7は8と、11は4と近い。10は利用を申請する機能が根拠。12は値と保存の話に寄る）。資格情報を外のプロキシが差し込む手、固定の鍵を短い寿命のトークンに替えること、ワークスペースごとの鍵だけを正解にしない（`log-d7.md` の表）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-7.3-001 | evidence | knowledge | single | 1 | workload identity federation replacing static API keys | 固定の鍵が環境に残っていると、フェデレーションより先に使われる | background-jobs | config | フェデレーションを設定し、1週間うまく動いたので古い鍵を消したら、認証エラーになった | ガイド外（資格情報の優先順位）。鍵がまだ環境にあること、それが優先されることは、問題文に書かない |
| ccdvp-og-7.3-002 | control | direct | single | 2 | workload identity federation、enterprise identity | 一致の条件が、だれがそのサービスアカウントになれるかを決める | background-jobs | config | 同じクラスターの試験用の仕事が、本番のサービスアカウントとして Claude を呼べた | ゆるい一致であることは、設定の形で見せ、原因とは書かない |
| ccdvp-og-7.3-003 | control | direct | multi | 4、5 | audit logging of security-relevant agent actions、agent identity | 記録に付くのは呼び出した資格情報の身元で、断られた呼び出しは結果に残らない | tool-agent | trace | 監査の記録で、だれの頼みの操作かが分からず、フックが断ったシェルのコマンドが1件も出てこない | 2つの症状に1つずつ手が対応する。断られたのは、フックが断ったシェルのコマンドに限る。記録をツールの中に置く手を正解にしない（ccdvf2612-og-1.2-006） |
| ccdvp-og-7.3-004 | control | tradeoff | single | 8 | least-privilege tool permissioning | エージェントにできることは、鍵の、発行元での権限で決まる。ツールの一覧では決まらない | tool-agent | config | 参照のツールしか渡していないのに、シェルのスクリプトが同じ鍵で書き換えた | 発行元が、権限を絞った鍵を出せると書く。シェルは仕事に要ると書く。鍵を隠す手（ccarp2612-og-3.2-003）は誤りの側 |
| ccdvp-og-7.3-005 | mechanism | symptom | single | 9 | credential and secrets management | 保管先から消しても、鍵そのものは無効にならない | multi-tenant-service | incident | 記録に出てしまった鍵を保管先から外したのに、よそからの呼び出しが続く | だれの呼び出しかは決めない。保管先から外しても無効にならないことは書かない |
| ccdvp-og-7.3-006 | control | direct | single | 予備（段階的な権限の要求） | least-privilege tool permissioning、enterprise identity | 権限は、はじめに全部でなく、要る操作のときに、サーバーが示した分だけ求める | mcp-service | config | MCP クライアントが、はじめのサインインで、サーバーの全部の権限を求める。漏れたトークンで、使ったことのない書き込みができた | ガイド外（権限の段階的な要求）。すでに得た権限を落とさないことを、正解の一部にする。利用者ごとのトークンの話で、2.3-003（利用者のいない仕事）と分ける |

数の内訳（6問）：形は control 4・mechanism 1・evidence 1、型は direct 3・symptom 1・tradeoff 1・knowledge 1、複数選ぶ問題が1。D7 の20問では、形が control 12・mechanism 6・evidence 2、型が direct 8・symptom 7・tradeoff 3・knowledge 2、複数選ぶ問題が2。

## D8 Agent Fleet Operations for Software Delivery（18問。2026-12-26 夜。`parallel.md` の「E」）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。避ける題材は `log-d8.md` の表。スキルごとに、まとめ資料ができた順に書く。

### 8.1（5問。`b81`）

切り口4・5・7・10・11・12は使わない（4・5は 1.1-005 と、7は 1.1-004・ccdvf2612-og-1.1-005 と近い。10は1と、11は7と、12は2と近い）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-8.1-001 | evidence | symptom | single | 1 | task decomposition、fleet-level failure modes | エージェントを増やして速くなるのは、それぞれに違う仕事があるときだけ | coding-agents | fleet-telemetry | プログラムの移植で、確かめ方が全体のビルド1つだけ。ほとんどのエージェントが、同じ最初のエラーを直しては上書きし合う | 確かめ方が全体に1つしかないと書く。仕事が分かれていないことは書かない |
| ccdvp-og-8.1-002 | mechanism | knowledge | single | 3 | parallel agents on isolated worktrees | 新しい worktree は、手元のコミットでなく、リモートの既定のブランチから始まる | coding-agents | trace | まとめ役が共通の型を手元でコミットしてからサブエージェントを worktree で始めたのに、それぞれが自分の型を作る | ガイド外（worktree の始まり）。始まりの場所は問題文に書かない。設定の名前だけで決めず、効き目も書く |
| ccdvp-og-8.1-003 | evidence | direct | multi | 2、9 | merge and conflict strategy | worktree が分けるのは編集だけ。同じ所の変更は合わせるときにぶつかり、ぶつからない変更どうしも、合わせると壊れることがある | coding-agents | fleet-telemetry | 多くのプルリクエストが同じ共有ファイルの衝突で捨てられ、衝突なしに入ったものも、本線のテストを壊す | 2つの症状に1つずつ手が対応する。どのエージェントも自分の worktree を持つこと、レビューは早く済むことを書く。入る速さはふつうの規模にする |
| ccdvp-og-8.1-004 | fit | tradeoff | single | 6 | parallel fan-out patterns | 同じ手順を多くの物にくり返すときは、計画をモデルの文脈でなくスクリプトに持たせる | coding-agents | fleet-telemetry | 1つのセッションが何百ものファイルに同じ変更を頼み、途中から抜けと重複が出る | どのファイルも同じ手順で、互いに頼らないと書く。数の上限では決めない |
| ccdvp-og-8.1-005 | mechanism | symptom | single | 8 | fleet telemetry、fleet-level failure modes | 失敗したエージェントは空の結果を残し、全体は終わる。「完了」は、1件ずつの完了ではない | coding-agents | fleet-telemetry | 多くのモジュールを調べる実行が「完了」で終わり、エラーもないのに、報告にないモジュールがある | スクリプトで動くと書くが、失敗が空の結果になることは書かない |

数の内訳（5問）：形は evidence 2・mechanism 2・fit 1、型は symptom 2・direct 1・tradeoff 1・knowledge 1、複数選ぶ問題が1。状況は、この分野では `coding-agents` がほとんどになる（ガイドの分野が、開発の仕事のエージェントに限られるため）。

### 8.2（4問。`b82`）

切り口1・3・4・5・6・7・8・12は使わない（3・4は 5.2-007・5.2-002 と重なる。6は2と、12は1と近い。8は 10 と一緒の複数選ぶ問題の案だったが、複数選ぶ問題は 8.1 に置いた。7は ccarf-og-4.6-001・006、5は ccarf-og-4.1-003 と重なる。1は ccarp2612-og-7.3-002 と重なる）。公式サンプル2（2つを比べる判定役）に近づけない。「一致を測るまで任せない」だけを正解にしない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-8.2-001 | mechanism | direct | single | 2 | AI code review introduced in shadow mode | 過去の不具合での試しでは、よい変更を止める誤りが見えない。効き目を持たせずに本番で動かして見る | coding-agents | rollout-plan | AI のレビュー役が過去の不具合のほとんどを見つけたので、すぐにマージを止める力を持たせる案が出ている | shadow mode の説明はしない。試しの集まりに何が入っているかは書く |
| ccdvp-og-8.2-002 | evidence | symptom | single | 11 | calibration against human review before merge gating | 決まりのよしあしは、その決まりを書くもとにしなかった不具合で測る | eval-pipeline | eval-results | AI のレビュー役が見逃すたびに決まりを足し、同じ過去の変更で測り直す。点は上がるのに、本番の見逃しは減らない | 過去の変更と、人が見つけた不具合の印で測っていると書く。決まりが、その見逃しに合わせて書かれたことは事実として書いてよいが、点が当てにならないとは書かない。切り口4は 5.2-002 と、3は 5.2-007 と重なるので使わない |
| ccdvp-og-8.2-003 | control | direct | single | 10 | human oversight design | 承認の数が足りていても、作者と同じ種類の自動のアカウントが出したものは、人の監督にならない | coding-agents | process | エージェントは1つのサービスアカウントで変更を出し、別のサービスアカウントが承認するので、だれも見ないまま入る | 人が見ることが要件。確信度、2つ目のモデル、プロンプトの規則を正解にしない。決め手は、作者と承認者が同じ種類のアカウント（どちらもサービスアカウント）であること。1.1-003（伝言の承認）、7.1-001（自動審査を通った呼び出し）とは、「承認は記録されているのに、人のものではない」点で分ける |
| ccdvp-og-8.2-004 | control | tradeoff | single | 9 | human oversight design、generation outpaces review | モデルの判定で、人の確認の下限を下げてはいけない。守る所は、決まった規則で決める | coding-agents | process | 変更を分類して承認の数を決める仕組みで、「小さな片付け」と書かれた支払いの変更が、だれの承認もなく入った | 敵意のある文は使わない。うっかりした説明で足りる。003 と近い（どちらも人の確認）ので、003 はだれの承認か、004 は要否をだれが決めるかで分ける |

数の内訳（4問）：形は mechanism 1・evidence 1・control 2、型は direct 2・symptom 1・tradeoff 1、複数選ぶ問題は0。

### 8.3（4問。`b83`）

切り口2・3・4・5・6・9・11・12は使わない（2・5は 8.1-005 と「終わりの状態は、仕事ができたことではない」で近い。6は7と、9は8と、11は10と近い。3・4・12は、この4問で説明の語句が足りている）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-8.3-001 | mechanism | direct | single | 1 | agents running toward goals | 目標を判定する役は、会話に出たものしか見ない | coding-agents | incident | 夜通しの実行が「達成」と判定されたが、記録には「テストは通った」という Claude の言葉だけで、CI は落ちる | ガイド外（目標の判定のしかた）。観察された事実として書く。フックでテストを動かす手も正しいので、選択肢に出さない |
| ccdvp-og-8.3-002 | control | tradeoff | single | 10 | event-driven responders such as CI/CD incident first response、escalation design | 初動の役は調べて案を出すまで。本番を変えるのは人が決める | tool-agent | process | デプロイの警報に答えるエージェントが、自分で切り戻しもできる。誤った切り戻しで障害が長引いた | 本番の変更には人の承認が要ると書く。確信度・2つ目のモデル・プロンプトの規則を正解にしない。全部の段階の承認を増減する話にしない（CCAR-P 2612 サンプル3）。7.1-001 と分けるため、エージェントが何を渡して呼ぶか（証拠と直しの案）を正解に入れる |
| ccdvp-og-8.3-003 | mechanism | knowledge | single | 7 | notification | 知らせの配達は、何度か失敗すると捨てられる。抜けは、状態を見に行かないと分からない | long-running-agent | incident | 呼び出しのサービスが止まっていた間に、終わったか答えが要るので止まった（idle の）セッションだけ、だれにも知らせが届かないまま | ガイド外（webhook の配達）。呼び出しのサービスは直っていると書く。配達の回数は書かない |
| ccdvp-og-8.3-004 | mechanism | direct | single | 8 | agents on schedules、checkpointing | 決まった時間の幅だけを見る仕事は、飛ばされた回の分を失う | background-jobs | incident | 前の24時間にマージされた変更を読んで、ドキュメントの更新を出す夜の仕事が何晩か飛ばされ、その間の変更は反映されないまま | 飛ばされた（途中で落ちたのではない）と書く。広い幅で重複を除く手は、選択肢に出さない。はじめの題材（課題に印を付ける）は、「印のない課題を読む」で済むので替えた。同じ操作のくり返し（1.2-003）にしない |

数の内訳（4問）：形は mechanism 3・control 1、型は direct 2・tradeoff 1・knowledge 1、複数選ぶ問題は0。

### 8.4（5問。`b84`）

切り口1・4・5・6・9・11・12は使わない（1は2と、4〜6は3と「方針が効いていない」で近い。9は8と近い。11は 7.2-006 と、12は 2.3-008 と近い）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-8.4-001 | control | direct | single | 2 | MCP allowlists | サーバーの名前は、使う人が付けるもの。何につながるかは示さない | mcp-service | config | 許可の一覧は組織が固定しているのに、未承認のサーバーが、承認ずみの名前で動いた | 一覧がすでに固定されていると書く。7.2-002（説明が変わる）と分ける |
| ccdvp-og-8.4-002 | mechanism | symptom | single | 3 | managed settings and policies | 管理設定の出どころは、1つだけが丸ごと使われる。初期の設定では合わさらない | coding-agents | config | 各端末のファイルで配った拒否の規則が、別のチームが管理画面でお知らせを1つ設定したあと、効かなくなった | ガイド外（出どころの優先順位）。拒否の規則で書く。1つの出どころがほかを隠すとは書かない。ccarp2612-og-7.1-001・002（組織の方針とリポジトリの設定）と分ける |
| ccdvp-og-8.4-003 | control | direct | single | 7 | gateway routing | ゲートウェイは、通らない通信を制限できない | shared-gateway | architecture | ゲートウェイの住所は配ったのに、一部の開発者が自分のクラウドの契約につないでいて、ゲートウェイの記録には出てこない | 「ほかの提供元への通信を止める」も正しいので、選択肢に出さない。はじめは `tradeoff` だったが、選び分けの話にならないので `direct` に替えた。設定の名前だけで決めず、効き目を書く |
| ccdvp-og-8.4-004 | mechanism | direct | single | 8 | telemetry | ツールの名前と引数は、求めないかぎり記録に入らない | coding-agents | config | 許可の一覧を作る前に、どの MCP サーバーが使われているかを見たいのに、どのイベントも同じ一般的な名前になる | ガイド外（記録の中身の設定）。その中身を持ってよい収集先だと書く。3.1 の問題（記録の設計）と分ける |
| ccdvp-og-8.4-005 | evidence | symptom | single | 10 | governance with a quality and safety bar for sharing prompts, Skills, and MCP servers | 1つだけで試して合格した Skill も、ほかの Skill の仕事を取ることがある | coding-agents | eval-results | 新しい共有の Skill を出してから、前からある Skill がほとんど使われず、その仕事に新しい Skill の出力が出る | 説明の文どうしが競うことは書かない |

数の内訳（5問）：形は control 2・mechanism 2・evidence 1、型は direct 3・symptom 2、複数選ぶ問題は0。D8 の18問では、形が mechanism 8・evidence 4・control 5・fit 1、型が direct 8・symptom 5・tradeoff 3・knowledge 2、複数選ぶ問題が1。
