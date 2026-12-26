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

## D1 Advanced Agent Architecture and Orchestration（31問。2026-12-26 夜。並行の「B」）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。スキルのまとめ資料ができた順に、表を足す。業務の要件の比べ合い（CCAR-P の形）にしない。どの問題も、エージェントの実行のしかた（何が渡るか、何を待つか、何が残るか）で正解が決まるようにする。

### 1.1（8問。`b11`＝001〜004、`b12`＝005〜009。005 は捨てた）

ほかの自作の試験と筋が重なる切り口は外した：1（あいまいな指示で重なりと抜け。ccdvf2612-og-1.3-003、ccarf-og-1.2-006）、2（会話の条件が作業役に渡らない。ccdvf2612-og-1.3-004、ccarf-og-1.3-003）、3（置き場に保存して参照を返す。ccdvf2612-og-1.3-007）、7（途中で切れた作業役の結果。ccarp2612-og-4.5-003）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.1-001 | mechanism | symptom | single | 6 | parallel subagent dispatch | 全員がそろうのを待つまとめ役は、いちばん遅い作業役の速さでしか進まない | web-application | trace | どの回も、ほとんどの作業役は早く終わるのに、1つの遅い検索が終わるまでまとめ役が何もしない | 待つのはチームのコードの作り。次の手は、一部の結果だけで始められる。ガイド外（背景での実行）でもよい |
| ccdvp-og-1.1-002 | mechanism | symptom | single | 10 | inter-agent failures | 同じ指示と同じ材料を持つ複製は、同じ見落としをする。全員の一致は、独立した証拠にならない | document-pipeline | eval-results | 同じ確認役を何体も動かして多数決を取るが、同じ種類の誤りがいつも全員一致で通る | 判定役の偏りの測り方（5.2）にしない。コードのレビューにしない（8.2） |
| ccdvp-og-1.1-003 | control | direct | single | 11 | approval flows | エージェントが伝えた「承認済み」は、モデルの出力でしかない。人の承認は、効き目のあるツールの呼び出しの所で受ける | multi-agent | incident | 作業役が、まとめ役の「承認された」という伝言で、元に戻せない削除をした。人はだれも見ていない | CCDV-P サンプル3、CCAR-P 2612 サンプル3を避ける。金額で承認を分ける話（ccdvf2612-og-1.1-007）にしない |
| ccdvp-og-1.1-004 | fit | tradeoff | single | 5 | parallel subagent dispatch | 並べて速くなるのは、互いの結果が要らない作業だけ | background-jobs | architecture | 前の段の結果を使う段の多い仕事を、段ごとに並んだ作業役へ分ける案が出ている | `evaluate-proposal`。ccdvf2612-og-1.1-005（リファクタリングを1体に戻す）と、題材と症状を分ける。独立した部分だけを並べる、を正解に含める |
| ccdvp-og-1.1-005 | mechanism | symptom | single | 4 | delegation and context-isolation boundaries | 会話の履歴が分かれていても、ファイルの置き場は分かれていない | document-pipeline | trace | 並んだ作業役がそれぞれ終わったと言うのに、できたファイルには1体の分しか残っていない | ガイド外（スレッドが分けるのは履歴だけ）。確認役から書き込みのツールを外す話（ccarp2612-og-3.1-005、ccdvf2612-og-1.2-008）にしない。リポジトリの話にしない（8.1）。置き場を分け合うことを、原因として書かない。**捨てた（b12 の4回目。1.1-009 で作り直す）** |
| ccdvp-og-1.1-006 | control | direct | single | 8 | supervisor/worker hierarchies | 作業役を増やすかどうかの指示は、促すだけ。深さと同時の数は、実行側の設定で止める | chat-assistant | config | 簡単な質問でも、作業役がさらに作業役を起動することがある。プロンプトには、もう決まりがある | ガイド外（SDK の深さと同時の数の上限）。決まりが守られていないことを書く。プロンプトに規模の目安を足す話（ccarf-og-1.2-007）は誤りの側 |
| ccdvp-og-1.1-007 | fit | tradeoff | single | 9 | orchestration patterns、inter-agent communication | 作業役が一度だけ報告して終わる形では、説どうしは試されない。反論と答えをくり返すやり取りが要る（直接でも、まとめ役の中継でもよい） | multi-agent | trace | 障害の原因の説をそれぞれ調べるが、どの説も反論を受けず、いちばん自信のある報告が選ばれる | 決め手は、反論と答えのくり返しが要ること。費用や好みにしない |
| ccdvp-og-1.1-008 | mechanism | direct | single | 12 | human-in-the-loop | サブエージェントは利用者に質問できない。質問を返させ、答えを同じ作業役に続けて渡す | tool-agent | architecture | 作業役が、要件のはっきりしない所を推測で埋める。利用者はすぐに答えられた | ガイド外（質問のツールが使えないこと、続きから動かすこと）。環境の名前（Agent SDK）を書く |
| ccdvp-og-1.1-009 | mechanism | symptom | single | 4 | delegation and context-isolation boundaries | 会話の履歴が分かれていても、ファイルの置き場は分かれていない | document-pipeline | trace | 並んだ作業役がそれぞれ終わったと言うのに、できたファイルには1体の分しか残っていない | 1.1-005 の作り直し。`b12` の続き。005 は原因を問い、選択肢だけの役が「いちばんまっすぐな説明」として4回とも当てた。ここでは**手を問う**（`most-effective`）。正解は、作業役ごとに別の保存先を渡し、まとめ役が合わせる。「スレッドを分ける」が、いちばん選ばれやすい誤り（もう分かれている）。記録を返事に入れる手と、同じファイルに追記する手は、守れるので選択肢に出さない。ガイド外（スレッドが分けるのは履歴だけ） |

### 1.2（8問。`b13`＝001〜004、`b14`＝005〜008）

ほかの自作の試験と筋が重なる切り口は外した：1だけの問題（ccarp2612-og-1.6-003）、4（途中の結果を保存して再開。ccarf-og-5.4-004）、7のもとの形（進み具合を外に残す。ccdvf2612-og-1.3-005、6.1-007）。10は 2.3-009 と近いので使わない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.2-001 | mechanism | direct | multi | 1、2 | session persistence | 会話の記録と作業のファイルは、別々に残す。どちらも、入れ物と一緒に消える | long-running-agent | incident | 新しいホストで再開すると、前のやり取りがなく、下書きのファイルも読めない | 2つの症状に1つずつ手が対応する。どこに何があるかは書かず、再開のあとに何がないかだけを見せる。環境は Agent SDK |
| ccdvp-og-1.2-002 | mechanism | knowledge | single | 3 | checkpointing | ファイルのチェックポイントが戻すのは、Claude のファイル編集ツールの変更だけ | document-pipeline | trace | 巻き戻すと、編集したファイルは戻るが、エージェントが動かしたスクリプトの変更は残る | ガイド外（チェックポイントの範囲）。リポジトリの開発の話にしない |
| ccdvp-og-1.2-003 | mechanism | symptom | single | 5 | resumability | 外への操作とその記録は、2回の書き込み。その間で落ちると、再開のあとに同じ操作をくり返す | tool-agent | error-log | 落ちたあとに再開したエージェントが、同じ依頼票をもう一度作る。記録には呼び出しがあり、結果がない | 支払い、時間切れの再試行、冪等キーの話にしない（CCAR-P 2612 サンプル2）。相手のシステムは、参照の番号で検索できる |
| ccdvp-og-1.2-004 | mechanism | direct | single | 6 | survive interruption | 待っている承認は、動いているプロセスでなく、保存した状態として持つ | background-jobs | architecture | 承認が届くころには、待っていたプロセスがデプロイで入れ替わっている | ガイド外（ツール呼び出しの先送り）。環境は Agent SDK。だれが承認するかは問わない（1.1） |
| ccdvp-og-1.2-005 | mechanism | symptom | single | 7（変えた形） | memory architecture patterns | 次のセッションは、書かれた状態を信じるしかない。「済み」は、確かめたあとにだけ書く | long-running-agent | trace | 進み具合の記録はあるのに、「済み」の項目が実は動かず、後のセッションがその上に作業を重ねる | 記録を外に残す手そのものは、すでにある。正解は、確かめてから印を付ける。リポジトリの話にしない |
| ccdvp-og-1.2-006 | mechanism | direct | single | 9 | survive … model version change | ホストされたセッションは、作った時のモデルのまま動く。エージェントの更新は、新しいセッションにだけ効く | chat-assistant | incident | モデルが引退したあと、新しいセッションは動くのに、前から開いているものだけが毎回失敗する | ガイド外（更新の効く範囲）。Managed Agents と書く。作業の状態は、セッションの外にも保存してある |
| ccdvp-og-1.2-007 | fit | tradeoff | single | 11 | long-running agents that must survive restart | 動いている途中の実行は、始めた版で終わらせる | background-jobs | rollout-plan | リリースのたびに全ワーカーを入れ替えると、前の版で始めた実行が、状態を読めずに失敗する | 2.3-009（会話ごとに版を割り当てる）と分ける。決め手は、いつも途中の実行があること |
| ccdvp-og-1.2-008 | mechanism | direct | single | 12 | session persistence、restart | 記録を実行の環境の外に置けば、ループも環境も取り替えられる | multi-tenant-service | architecture | ループ、出来事の記録、コードを動かす環境が1つのコンテナにあり、生成したコードが落とすとセッションごと失う | 001 と、誤りと症状を分ける。こちらは、1つの入れ物に全部を入れた設計の直し |

### 1.3（7問。`b15`）

ほかの自作の試験と筋が重なる切り口は外した：1（決めた手順からエージェントへ。ccdvf2612-og-1.1-003、ccarp2612-og-1.3-003）、2（毎回同じ手順をコードへ。ccarf-og-1.6-002・1.6-004）、9（ホストされた実行環境。ccdvf2612-og-1.1-008）。CCAR-P の形にいちばん近いスキルなので、費用や人手の希望を決め手にせず、データが何を示すか、部品が何をするかで決める。金額と割合は書かない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.3-001 | evidence | tradeoff | single | 3 | evolve a running system between workflow and agentic patterns | 全体の平均は、性質の違う2種類の要求を隠す。種類ごとに見て、合うほうに振り分ける | chat-assistant | metrics | 全体ではエージェントが勝つが、種類で分けると、良くなったのは手順の決まらない要求だけ | 種類は、始めに見分けやすいと書く。ccarp2612-og-1.5-002（費用の計算で決まる）と分け、計算させない。5.1-006（公開の合否）と分け、方式を振り分ける話にとどめる |
| ccdvp-og-1.3-002 | fit | tradeoff | single | 4 | production cost … data | やり直しの分も、その方式の費用。終わった仕事1つあたりで比べる | background-jobs | cost-usage | 1回の費用は決めた手順のほうが安いが、失敗して何度もやり直すことが多い | モデルは両方とも同じ。計算させない。モデルの段の選び方（6.1）にしない |
| ccdvp-og-1.3-003 | evidence | tradeoff | single | 7 | agent harness、quality data | 別の確認役が役に立つのは、モデルが1人では確かにできない仕事だけ | document-pipeline | eval-results | 契約の要約を、確認役が全部見直す。変更の書類のない契約では何も変わらず、ある契約では本当の誤りを多く直す。外す提案への答え | 切り口5（終わりの状態で比べる）は 5.1-002 と重なるので替えた。難しい種類は、始めに見分けられると書く。判定役の合わせ方（5.2）にしない。004 と、部品を外す・残すの結論を分ける |
| ccdvp-og-1.3-004 | mechanism | symptom | single | 6 | agent harness | ハーネスの部品は、前のモデルの弱さを補うために入れたもの。モデルが変われば、外して測り直す | long-running-agent | trace | モデルを上げたあとも、決まった所で文脈を切り、引き継ぎを書き直している。前のモデルが早く終わりがちだったので入れた | 部品が古いとは書かない。プロンプトの古い指示（2.3 の切り口7）の話にしない |
| ccdvp-og-1.3-005 | fit | tradeoff | single | 10 | selecting the agent harness | 毎回の要求を自分で組み立てたいときは、小さな自前のループが合う | web-application | requirement | 自社のツールが2つだけ。呼び出しごとに目的が違い、送る欄とモデルをアプリが決める。ファイルもシェルも使わない | ガイド外（Agent SDK のループが履歴を持ち続けること）。製品名には役目を添える |
| ccdvp-og-1.3-006 | fit | direct | single | 11 | framework | 要求を隠す層は、原因を見えなくする。短い決まった連なりなら、直接呼ぶ | document-pipeline | architecture | フレームワークを上げたら出力が変わったが、実際に送ったプロンプトが見えない | 連なりが短く決まっていることを書く。フレームワークの名前は出さない |
| ccdvp-og-1.3-007 | fit | tradeoff | single | 12 | reusable-pattern standards | そろえるのは、変わりにくいつなぎ目と、版のある共通部品。ループそのものは、仕事ごとに違ってよい | tool-agent | architecture | 各サービスが同じループを写して直した。ツールの扱いの不具合を、全部で直さなければならない。全部を同じループにする案がある | チームの体制や承認の手続きを決め手にしない。コーディングの設定（8.4）にしない |

### 1.4（8問。`b16`＝001〜004、`b17`＝005〜008）

ほかの自作の試験と筋が重なる切り口は外した：2（古いツールの結果だけを消す。ccdvf2612-og-1.3-009、ccarp2612-og-2.6-002）、3（消すたびにキャッシュが切れる。ccdvf2612-og-6.1-005）、5（始めの文の決まりが圧縮で消える。ccdvf2612-og-2.2-009）、4だけの問題（圧縮で値が変わる。ccdvf2612-og-6.1-003）。履歴の欠け（4.1-008）と、キャッシュの診断の機能（3.1-004）を決め手にしない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.4-001 | fit | tradeoff | single | 1 | context compaction | 会話そのものが中身のほとんどなら、小さくできるのは要約だけ | chat-assistant | trace | 一日続く会話で、ツールはほとんど使わない。上限よりずっと手前で、答えが悪くなっていく | 一字一句の記憶は要らないと書く。ツールの結果を消す手が、いちばん選ばれやすい誤り |
| ccdvp-og-1.4-002 | mechanism | direct | single | 7 | cache-safe instruction changes mid-conversation | システムプロンプトは、履歴の全部より前にある。書き換えると、会話の全部がキャッシュから外れる | web-application | cost-usage | 利用者がモードを変えるたびに、アプリがシステムプロンプトを書き換え、次の要求で会話の全部がキャッシュに書き直される | ガイド外（会話の途中の system メッセージ）。CCDV-F 2612 サンプル2（区切りの置き場所）を避ける。モデルとプラットフォームは対応していると書く |
| ccdvp-og-1.4-003 | mechanism | symptom | multi | 9、4 | large tool catalogs、persistent memory | ツールの定義は、使わなくても場所を取る。圧縮の要約は値を落とすので、要る値は外に書いて読み戻す | tool-agent | trace | 仕事の前から定義が文脈のほとんどを占める。圧縮のあと、自分で測った値を取り違える | 2つの症状に1つずつ手が対応する。サーバーごとにサブエージェントを置く手と、要約の指示を変える手は選択肢に出さない |
| ccdvp-og-1.4-004 | fit | tradeoff | single | 6 | persistent memory | 始めに読むのは短い索引だけ。中身は要るときに開き、ツールで今の値が読めるものは残さない | long-running-agent | trace | 前のセッションの覚え書きを、毎回すべて読み込む。始めの入力が増え続け、古い覚え書きが今のシステムと食い違う | 敵意のある文の話（7.2）にしない。1.2-005（「済み」の印の付け方）と分ける |
| ccdvp-og-1.4-005 | mechanism | symptom | single | 8 | cache-safe instruction changes | 前の注意書きを消すのも、履歴の書き換え。消した所から後ろは、キャッシュに合わない | tool-agent | cost-usage | ツールの結果のたびに注意書きを足し、前の写しを消している。ツールとシステムプロンプトだけがキャッシュから読まれ、会話はほとんど全部が書き直される | `root-cause` で原因を問う（002 と 007 は手を問う）。消すことが履歴の編集になるとは書かない |
| ccdvp-og-1.4-006 | fit | tradeoff | single | 11 | tool-use techniques | ふるい分けだけが要る結果は、コードの中にとどめ、残りだけを文脈に入れる | background-jobs | architecture | 少ないツールで何百もの記録を1件ずつ確かめ、全部の生の記録が文脈に入る。要るのは例外だけ | ガイド外（ツールをコードから呼ぶこと）。確認は互いに独立で、コードを動かす環境がある。誤りは、まとめて並列に取る、古い結果を消す、サブエージェントに分ける |
| ccdvp-og-1.4-007 | mechanism | tradeoff | single | 10 | large tool catalogs、cache-safe | ツールの一覧は、要求のいちばん前にある。一覧を変えると、後ろが全部キャッシュから外れる | multi-tenant-service | cost-usage | 番ごとに要るツールだけを選んで一覧を作り直す。文脈は小さいが、新しいメッセージのたびに会話の全部がキャッシュに書き直される | 003（定義が場所を取る）と、症状と正解の役目を分ける。変えない一覧と、後から見つけるツール |
| ccdvp-og-1.4-008 | mechanism | symptom | single | 12 | approaching context limits or cost ceilings | キャッシュが下げるのは値段だけ。文脈の中の場所は空かない | long-running-agent | metrics | 前の部分をキャッシュにして費用は下がったのに、長い実行は今も文脈の上限で止まる | キャッシュを強める手が、いちばん選ばれやすい誤り。キャッシュした分も場所を取るとは書かない |

数の内訳（D1 の31問）：型は direct 9・symptom 9・tradeoff 12・knowledge 1、形式は single 29・multi 2。形は mechanism 17・evidence 2・control 2・fit 10。「数値」で決まる問題は0。
