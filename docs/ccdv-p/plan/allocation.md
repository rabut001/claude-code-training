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
| ccdvp-og-2.4-001 | evidence | symptom | single | 3 | hybrid search、reranking | recall@k と groundedness を読み分けて、失われた段階を決める | knowledge-assistant | eval-results | recall@150 はほぼ完全、recall@5 は低い。groundedness は高い | **難しさの作り直し（`h2`。2026-12-26 夜）。** ガイド外。**見本の英文（`review/harder-samples.md` の「2.4-001」）をそのまま計画に起こす** |
| ccdvp-og-2.4-002 | fit | tradeoff | single | 7 | agentic search versus RAG | agentic search は、前の結果で次の検索を決められる | tool-agent | trace | 1つの記録が次に見る記録を名指しするのに、検索は1回だけで、答えが途中で終わる | 前の問題（ユーザーは「問題なし」）。件数・時間・順位の数値を言葉にし、業務（加盟店、期限）の話を減らす |

数の内訳（7問）：型は symptom 4・direct 2・tradeoff 1、形式は single 6・multi 1。数値で決まる問題は0。状況は document-pipeline だけ2問で、ほかは1問ずつ。

見本5（time to first token と parallel tool execution）は、6.2 の計画のときに使う。

### D2 の残り（29問。2026-12-26）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。「ガイド外」は、ガイドの本文だけでは解けず、公式ドキュメントの名前かふるまいを知っていることが要る問題（`exam.md` の「7」）。ほかの自作の3試験の正解の文を語で検索し、筋が重なる切り口（2.1 の10・11、2.2 の4・8・10・11、2.3 の7）を外した。

#### 2.1（6問）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.1-004 | mechanism | direct | single | 3 | retry and backoff design | 待つ長さはサーバーが知らせる。全員が同じ間隔で待つと、また同時に断られる | background-jobs | error-log | どのワーカーも決まった秒数だけ待って再送し、そろってまた断られる | 正解の鍵は、知らされた待ち時間に従うこと。ジッターだけで決めない。急な増え方の上限（2.1-009）を混ぜない |
| ccdvp-og-2.1-005 | evidence | symptom | single | 5、Must understand の fallback の表 | cross-region fallbacks | 地域を替える予備は、その地域の容量不足や停止に効く。組織の rate limit は、どの地域の要求も一緒に数える | multi-tenant-service | error-log | 主の要求は `inference_geo: "us"`。429 が返ると、すぐ同じモデルに `inference_geo: "global"` で送り直すが、それも `rate_limit_error` の 429 になる | **難しさの作り直し（`h2`。2026-12-26 夜）。** ガイド外。`root-cause`（予備が効かない理由）。根拠は S12、S88、S10。誤りは、過負荷（それなら 529）、ワークスペースの許可一覧（それなら 400）、使い始めの増え方の制限（モデルごとで、地域ごとではない）など、近い仕組みの取り違えにする。2.1-003（2つのモデルが上限を分け合う）と違い、共有していることは問題文に書かない |
| ccdvp-og-2.1-006 | mechanism | symptom | single | 7 | distinguish … safety refusals | 拒否はエラーでなく、正常な応答の停止の理由で届く。途中までの出力やツール呼び出しは使わない | tool-agent | trace | Claude が断った応答の、途中までのツール呼び出しをエージェントが実行してしまう | ガイド外（途中の出力の扱い）。G-2.1-a を守る。ほかの試験に「停止の理由を見て拒否を別に扱う」だけの問題があるので（ccdvf2612-og-2.4-002、ccarp2612-og-3.8-005）、途中までの出力を使ってしまう症状にする |
| ccdvp-og-2.1-007 | evidence | symptom | single | 8 | distinguish … context-window stops | 文脈がいっぱいのときは、入力を減らす。出力の上限を上げても、送り直しても変わらない | long-running-agent | trace | 長いセッションの後半で応答が途中で終わり、出力の上限を上げて送り直しても同じになる | 停止の理由の名前を出すなら「ガイド外」。止まり方は1種類だけにする（CCDV-P サンプル1を避ける） |
| ccdvp-og-2.1-008 | fit | tradeoff | single | 9 | graceful degradation | 動く部分は残し、落とした部分は落としたと分かる形で出す | web-application | architecture | Claude が止まる間、ページ全体を止めるか、古い答えを黙って出すかになっている | 2.1-002（サーキットブレーカー）と、症状も正解の手も分ける。呼び出しを速く失敗させる話にしない。**捨てた（b01 の3回目。2.1-010 で作り直す）** |
| ccdvp-og-2.1-009 | mechanism | knowledge | single | 12 | cross-model fallbacks | 使用量の増え方には、上限の高さとは別の制限がある | chat-assistant | metrics | 予備のモデルに一度に全部を移すと、上限よりずっと下なのに断られる | ガイド外（増え方の制限）。ccdvf2612-og-2.4-001 は週次の仕事の始め方。ここは切り替え先の話にし、試しの分を流しておく手か段階で移す手の一方だけを正解にする |
| ccdvp-og-2.1-010 | mechanism | symptom | single | 9 | graceful degradation | SDK は、自分の再試行を使い切ってからエラーを渡す。縮退に切り替わるのは、そのあと | web-application | trace | 過負荷のとき、保存ずみの答えに切り替える作りなのに、切り替わるまでに利用者が長く待つ。アプリは最初の例外で切り替えている | **難しさの作り直し（`h2`。2026-12-26 夜）。** ガイド外。`most-effective`（早く切り替える）。根拠は S10、S11、S16。正解は、この呼び出しのクライアントの `max_retries` を下げる手。誤りは `fallbacks: "default"`（拒否のときだけ働く）、`OverloadedError` を名指しで捕まえる手（届くのは同じ時）、ほか1つ。初期の回数は書かない。原因が SDK の再試行だと、トレースの試みの回数と間隔から推理できるようにする（指揮役）。ブレーカーの話（2.1-002）にしない |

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
| ccdvp-og-2.3-004 | mechanism | direct | multi | 5、6 | migration testing against breaking behavior changes | 壊れ方は2種類。要求の形で断られるものと、エラーなしに変わるもの。それぞれ、要求のどの欄が原因かで直す | document-pipeline | eval-results | 新しいモデルでの移行の試しで、最後のメッセージが `assistant` の要求だけが 400 になる。別の仕事は `end_turn` で終わるのに分析が浅く、要求は `effort` を指定していない | **難しさの作り直し（`h2`。2026-12-26 夜）。** ガイド外。2つの症状に1つずつ手が対応する：書き出しの指定（prefill）を structured outputs に替える、`effort` を明示して評価で決める。根拠は S36、S32。誤りは `max_tokens` を上げる（`end_turn` なので長さ切れでない）、`temperature` で深さを戻すなど。版の文字列や初期値を決め手にしない。ccdvf2612-og-5.2-006（古い強い指示をゆるめる）と筋を分ける |
| ccdvp-og-2.3-005 | evidence | direct | single | 8 | model version migrations、prompt updates | 一緒に出した変更は、どちらの影響か分けられない | tool-agent | rollout-plan | 新しいモデルと、関係のないプロンプトの規則を同時に出し、質が落ちた | 切り口7は ccdvf2612-og-5.2-006 と重なるので使わない。規則はモデルの変更と関係ないと書く。いまの利用者への手当ては 4.2 |
| ccdvp-og-2.3-006 | mechanism | symptom | single | 9 | platform-specific configuration parity | 画像は、画像のブロックで渡したときだけ Claude が見られる。コネクターが画像を文に替えるプラットフォームでは、渡し方を自分のコードに移す | chat-assistant | trace | MCP コネクターで図を返すツールを使う。2つ目のプラットフォームの `mcp_tool_result` には、`image` ブロックのところに `text` ブロックが入り、エラーはない | **難しさの作り直し（`h2`。2026-12-26 夜）。** ガイド外。`most-effective`（両方で図を使えるようにする）。根拠は S40、S63、S64。正解は、アプリが自分でツールを呼び、`tool_result` に `image` ブロックで返す手。誤りは、base64 の文字列を文として返す、図の URL を文に入れる、など（Claude は文の中の画像を見られない）。プラットフォームの名前を決め手にしない。正解の形が、そのプラットフォームでも通ることを資料で確かめる |
| ccdvp-og-2.3-007 | mechanism | symptom | single | 10 | gateway/routing architectures | ゲートウェイは、知らないものをそのまま渡す | shared-gateway | config | クライアントを更新したら、新しい欄のある要求だけが断られる。ゲートウェイは決めたヘッダーだけを通す | ガイド外（ヘッダーと欄の組）。ヘッダーを1つ足す手は、次の更新でまた壊れる |
| ccdvp-og-2.3-008 | mechanism | direct | single | 11 | prompt versioning | 「最新」を指す名前では、編集がそのまま本番に出る | web-application | process | 試しの編集が、すぐに本番の答えを変えた。サービスは名前で最新のプロンプトを読む | 社内の承認の手続きを決め手にしない。版を固定して指す設定で決める |
| ccdvp-og-2.3-009 | mechanism | tradeoff | single | 12 | progressive rollout with rollback | 版は要求ごとでなく、会話ごとに割り当てる | chat-assistant | rollout-plan | 小さな割合で新しい版を出すと、長い会話が途中で失敗したり、書き方が変わったりする | ガイド外（履歴の確かめ）。履歴はアプリが自分で送ると書く。モデルだけの変更では失敗しない |

#### 2.4（7問）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.4-003 | mechanism | symptom | multi | 1、11 | hybrid search、uncertainty declaration | 埋め込みは文字の一致を落とす。いつも上位の一節を渡す検索は、答えがないことを伝えられない | knowledge-assistant | eval-results | 部品番号を引く質問だけ recall@20 が低い。手引きにない質問では、関連度のスコアがどれも低いのに上位の一節が渡り、もっともらしい答えが作られる | **難しさの作り直し（`h2`。2026-12-26 夜）。** ガイド外（用語）。2つの症状に1つずつ手が対応する：BM25 を足して rank fusion でまとめる、関連度が低いときは「見つからなかった」と返して「手引きにない」と言わせる。根拠は S204、S67、S69。誤りは、reranker、モデルの自己評価で切る、同じ文書の要約をどの一節にも付ける、など。引用は出さない（2.4-009 と分ける。指揮役）。契約の条項番号にしない |
| ccdvp-og-2.4-004 | evidence | symptom | single | 2 | chunking strategy | 文書をどこで切るかが、1つのまとまりで答えられることを決める | chat-assistant | trace | 番号の付いた手順が途中で切れ、答えが最初の何段かで終わる | 文脈を前に付ける手は、誤りにだけ使う（ccarp2612-og-3.5-004）。出力の長さ切れと読めないようにする |
| ccdvp-og-2.4-005 | evidence | symptom | single | 5 | embedding strategy | 埋め込みのモデルは、その分野の言葉に合っていないと、近いだけのものを返す | web-application | eval-results | 普通の言葉の質問はうまくいき、専門の言葉の質問だけ、関係の薄い一節が返る | 索引の作り直しは選択肢の一部にとどめ、決め手にしない。文字の一致で直る形（記号、部品番号）にしない |
| ccdvp-og-2.4-006 | fit | tradeoff | single | 6、7 と、Must remember の「Choosing the architecture」 | agentic search versus RAG | 知識が文脈に収まるほど小さく、あまり変わらないなら、検索を直す前に、全部をプロンプトに置いてキャッシュすることを検討する | web-application | architecture | 小さい手引きを一節に分けて埋め込み検索している。章をまたぐ質問で、要る一節がそろわない（recall@10 が低い）。直し方の候補が複数ある | **`h10` で作り直す（ユーザー。関門③の1回目）。** 話と証拠は前の版から変えない。問い方を `evaluate-proposal` から `first-step` に替える（ほかの手でも少しは改善するので、「最初に検討すべきもの」を問う。CCDV-P サンプル2と同じ問い方）。選択肢は、どれも改善しうる手にする（文脈つきの埋め込み、agentic search、渡す件数を増やす、など）。正解の根拠は S204（知識が小さければ、全部をプロンプトに入れるだけでよい、RAG は要らない）。recall@10 の意味は、問題文で説明しない |
| ccdvp-og-2.4-007 | evidence | symptom | single | Must understand の「Index time or query time」 | retrieval architecture、reranking | 一節に文脈を足す処理は索引を作る時に1回だけ動き、reranker は質問のたびに動く | web-application | metrics | contextual embeddings・contextual BM25 と、150 の候補を採点する reranker を一度に足した。recall@20 は良くなったが、最初のトークンまでの時間が目標を超えた。Claude の呼び出しの時間は前と同じ | **難しさの作り直し（`h2`。2026-12-26 夜）。** ガイド外（用語）。`most-effective`（待ちを縮め、recall をなるべく保つ）。根拠は S204。正解は、reranker に渡す候補を減らす手（または、質問のたびに動く段に手を付ける手）。誤りは、文脈を書く Claude を小さいモデルに替える、文脈を書くときの文書をキャッシュする、など（どれも索引を作る時の費用と時間）。どの段がいつ動くかは問題文に書かない。古い値の話（4.1-001、5.1-005）にしない |
| ccdvp-og-2.4-008 | fit | symptom | single | 8 | retrieval architecture | 索引は、作った時の中身しか返さない。変わりやすい値は、答える時に元のシステムへ取りに行き、変わらない文書は索引で引く | knowledge-assistant | incident | 製品の問い合わせの窓口。マニュアルについての答えは正しいが、在庫や価格についての答えが、変わったあと、次の索引の作り直しまで誤る。問い合わせの多くはマニュアルの話で、利用者は待っている | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は S202（前もって作る索引と、その場で取りに行くやり方の、使い分けと組み合わせ）。索引が古いことを、原因として書かない（時刻や、値を変えた時期との関係で見せる）。誤りは、作り直しの回数を増やす、reranker、全部を agentic search に替える、など。過去の試験の ccarp2612-og-3.5-003（夜に作る索引）と、場面と問いを分ける。2.4-002・006・007 と分ける |
| ccdvp-og-2.4-009 | evidence | symptom | single | 12 | grounding practices、diagnosing retrieval-quality failures by stage | 要る一節がモデルに届いているなら、直すのは検索でなく、使い方。先に引用を抜き出させ、出典のない主張を外す | knowledge-assistant | eval-results | 規程について答える窓口。recall@20 は、どの種類の質問でも高い。groundedness は、長い文書がいくつも渡る質問で低く、答えに、どの一節にもない条件が付く。チームは、検索の側の改良をいくつか用意している | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は、幻覚を減らす資料（長い文書では、先に引用を抜き出す。引用で裏付け、なければ外す）。`search_result` や `citations` の書式で決めない。recall@20 と groundedness の意味を問題文で説明しない（2.4-001 と同じ書き方）。2.4-001（順位付けを直す）と逆の読みにする |

数の内訳（29問）：型は symptom 12・direct 9・tradeoff 6・knowledge 2、形式は single 27・multi 2。「数値」で決まる問題は0。「ガイド外」は10問（ほかに 2.1-007 は、停止の理由の名前を出すかで決まる）。D2 の36問では、型が direct 11・symptom 16・tradeoff 7・knowledge 2、複数選ぶ問題が3問。形は mechanism 21・evidence 9・fit 6・control 0（捨てた 2.1-008 を除く）。

## D1 Advanced Agent Architecture and Orchestration（31問。2026-12-26 夜。並行の「B」）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。スキルのまとめ資料ができた順に、表を足す。業務の要件の比べ合い（CCAR-P の形）にしない。どの問題も、エージェントの実行のしかた（何が渡るか、何を待つか、何が残るか）で正解が決まるようにする。

2026-12-26 の夜に、11問（1.1-001・003・004・007、1.3-001・002・003・006・007、1.4-001・004）を、`exam.md` の「7-1」の難しさに作り直す（`h1a`・`h1b`）。その行は、新しい筋に書き替えた。切り口の番号は「作り直し」とする。

### 1.1（8問。`b11`＝001〜004、`b12`＝005〜009。005 は捨てた）

ほかの自作の試験と筋が重なる切り口は外した：1（あいまいな指示で重なりと抜け。ccdvf2612-og-1.3-003、ccarf-og-1.2-006）、2（会話の条件が作業役に渡らない。ccdvf2612-og-1.3-004、ccarf-og-1.3-003）、3（置き場に保存して参照を返す。ccdvf2612-og-1.3-007）、7（途中で切れた作業役の結果。ccarp2612-og-4.5-003）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.1-001 | mechanism | symptom | single | 作り直し | parallel subagent dispatch | Agent SDK のサブエージェントは、既定では背景で動く。`Agent` ツールの結果は起動の知らせで、報告はあとの番に届く | web-application | trace | アプリの側のコードが `Agent` の結果を報告として集めているが、どれも `async_launched` で、中身がない | `h1a`。ガイド外（S115）。見えたことは、公式の欄の名前で書く。正解は `SubagentStop` のフック。誤りは、`PostToolUse` のフック、`background` を定義で `true` にする、など近い手 |
| ccdvp-og-1.1-002 | mechanism | symptom | single | 10 | inter-agent failures | 同じ指示と同じ材料を持つ複製は、同じ見落としをする。全員の一致は、独立した証拠にならない | document-pipeline | eval-results | 同じ確認役を何体も動かして多数決を取るが、同じ種類の誤りがいつも全員一致で通る | 判定役の偏りの測り方（5.2）にしない。コードのレビューにしない（8.2） |
| ccdvp-og-1.1-003 | fit | symptom | single | 9 | orchestration patterns、inter-agent communication | まとめ役に報告するだけの作業役は、互いの説を試さない。対立する説を確かめるには、作業役どうしがやり取りし、反証し合う形が要る | long-running-agent | trace | 本番の障害の調べで、複数のエージェントが別々の仮説を受け持ち、それぞれが自分の説の証拠を集めて報告する。まとめ役は、いちばん自信のある報告を採る。採った原因が外れて、復旧が遅れることが続く | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠はエージェントチームの資料（対立する仮説を議論させる使い方）と S201。機能の名前や設定の値で決めない。誤りは、作業役を増やす、まとめ役を強いモデルにする、報告の形式をそろえる、など。1.1-002（同じ作りの確認役の全員一致）と、理解を分ける |
| ccdvp-og-1.1-004 | mechanism | symptom | single | 作り直し | parallel subagent dispatch、supervisor/worker hierarchies | Managed Agents のサブエージェントのスレッドは、報告のあとも残る。待機中のものも、同時に持てる数に入る | background-jobs | trace | 仕事の後半で新しい作業役を起動できなくなる。子のスレッドは、ほとんどが待機中 | `h1a`。ガイド外（S95）。上限の数は書かない・問わない。見本（指示をプロンプトに書く）は使わない。誤りは、待機を待ってから次を頼む（待機中も数える）、`user.interrupt` を送る、一覧のエージェントを増やす |
| ccdvp-og-1.1-005 | mechanism | symptom | single | 4 | delegation and context-isolation boundaries | 会話の履歴が分かれていても、ファイルの置き場は分かれていない | document-pipeline | trace | 並んだ作業役がそれぞれ終わったと言うのに、できたファイルには1体の分しか残っていない | ガイド外（スレッドが分けるのは履歴だけ）。確認役から書き込みのツールを外す話（ccarp2612-og-3.1-005、ccdvf2612-og-1.2-008）にしない。リポジトリの話にしない（8.1）。置き場を分け合うことを、原因として書かない。**捨てた（b12 の4回目。1.1-009 で作り直す）** |
| ccdvp-og-1.1-006 | control | direct | single | 8 | supervisor/worker hierarchies | 作業役を増やすかどうかの指示は、促すだけ。深さと同時の数は、実行側の設定で止める | chat-assistant | config | 簡単な質問でも、作業役がさらに作業役を起動することがある。プロンプトには、もう決まりがある | ガイド外（SDK の深さと同時の数の上限）。決まりが守られていないことを書く。プロンプトに規模の目安を足す話（ccarf-og-1.2-007）は誤りの側 |
| ccdvp-og-1.1-007 | fit | tradeoff | single | 作り直し | orchestration patterns、inter-agent communication | エージェントチームのメンバーは、対話のセッションでだけ起動する。SDK のセッションでは、名前と `SendMessage` を持つサブエージェントどうしがやり取りできる | multi-agent | requirement | 障害の説を分けて調べる。調べている間に、ほかの説の発見に反論し、答える必要がある | `h1a`。ガイド外（S131、S132、S147）。計画の時に、原文に合わせて正解を替えた（始めの案はエージェントチーム）。8.1-004（同じ手順の繰り返しは動的ワークフロー）と分ける |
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
| ccdvp-og-1.3-001 | evidence | tradeoff | single | 作り直し | evolve a running system between workflow and agentic patterns | 作業の分け方が入力ごとに変わり、先に決められないなら、orchestrator-workers。決まった分け方で並べる sectioning、種類で振り分ける routing とは違う | document-pipeline | metrics | 決めた分け方で並列に動かす作りの失敗が、分け方の合わない入力に集まる | `h1b`。型の名前は S200 のもの。データの読み取りは、用語のまま見せる。どの型も、別の問題なら正解になる |
| ccdvp-og-1.3-002 | evidence | direct | single | 作り直し | production cost … data | サーバー側の圧縮は、もう1回ぶんの課金される生成をする。上の段の `usage` には入らず、`usage.iterations` に出る | long-running-agent | cost-usage | エージェントのほうが安いという集計が、請求と合わない。集計は上の段の `usage` を足している | `h1b`。ガイド外（S47）。3.1-003（同じトークンが複数の段に出る）と逆の向き。計算させない。方式を比べる前に、集計の何を直すかで問う |
| ccdvp-og-1.3-003 | fit | tradeoff | single | 9 | selecting the agent harness | 要求が終わると消える処理の中では、長い実行を持ち続けられない。実行とサンドボックスと会話の記録を、サービスの側が持つハーネスが合う | web-application | architecture | 既存の基盤は、短い時間で終わる要求の処理だけで動く（長く動くプロセスもディスクも持てない）。そこから、何時間も続き、コードを動かし、途中で利用者の追加の指示を受けるエージェントの実行を始めたい | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は S111・S116（Agent SDK を動かす場所の条件）と、Managed Agents の概要の資料。制限の値や設定名で決めない。誤りは、Agent SDK を要求の処理の中で動かす、自前のループを要求ごとに分ける、Batch にする、など。1.3-005（自前のループが合う話）と逆の条件にする |
| ccdvp-og-1.3-004 | mechanism | symptom | single | 6 | agent harness | ハーネスの部品は、前のモデルの弱さを補うために入れたもの。モデルが変われば、外して測り直す | long-running-agent | trace | モデルを上げたあとも、決まった所で文脈を切り、引き継ぎを書き直している。前のモデルが早く終わりがちだったので入れた | 部品が古いとは書かない。プロンプトの古い指示（2.3 の切り口7）の話にしない |
| ccdvp-og-1.3-005 | fit | tradeoff | single | 10 | selecting the agent harness | 毎回の要求を自分で組み立てたいときは、小さな自前のループが合う | web-application | requirement | 自社のツールが2つだけ。呼び出しごとに目的が違い、送る欄とモデルをアプリが決める。ファイルもシェルも使わない | ガイド外（Agent SDK のループが履歴を持ち続けること）。製品名には役目を添える |
| ccdvp-og-1.3-006 | evidence | symptom | single | 作り直し | framework | 書き込みも読み取りも0なら、区切りが要求に届いていない。一致しないだけなら、書き込みは出る | document-pipeline | cost-usage | フレームワークの設定で `cache_control` を付けたのに、`cache_creation_input_tokens` も `cache_read_input_tokens` も0のまま | `h1b`。ガイド外（S51）。最初に見るのは、フレームワークが実際に送った要求（S200）。寿命を延ばす手、区切りを前へ移す手は、書き込みがある時の手。短すぎて付かない場合は、前の部分が長いと分かるように書く |
| ccdvp-og-1.3-007 | fit | tradeoff | single | 12 | reusable-pattern standards | 長く使える標準は、部品の境目（ツールの呼び方、記録の形）を決め、中の作りは縛らない。モデルが変わると、ハーネスの前提は古くなる | multi-tenant-service | architecture | 多くのチームが、写したエージェントのループをそれぞれ変えて使っている。直しを1つずつ入れて回るのが大変なので、全チームに同じループを1つ使わせる標準の案が出ている。チームの仕事と、使うモデルの更新の時期は、まちまち | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は S218（境目の形にはこだわり、中の作りにはこだわらない。ハーネスの前提はモデルとともに古くなる）。誤りは、1つのループをそろえる、各チームに任せる、枠組みの製品を1つ決める、など。`evaluate-proposal` にするのは、正解が1つにはっきり決まるときだけ。1.3-004 と分ける |

### 1.4（8問。`b16`＝001〜004、`b17`＝005〜008）

ほかの自作の試験と筋が重なる切り口は外した：2（古いツールの結果だけを消す。ccdvf2612-og-1.3-009、ccarp2612-og-2.6-002）、3（消すたびにキャッシュが切れる。ccdvf2612-og-6.1-005）、5（始めの文の決まりが圧縮で消える。ccdvf2612-og-2.2-009）、4だけの問題（圧縮で値が変わる。ccdvf2612-og-6.1-003）。履歴の欠け（4.1-008）と、キャッシュの診断の機能（3.1-004）を決め手にしない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.4-001 | fit | tradeoff | single | 1、2 | context compaction and editing | 何が文脈を占めているかで、効く方針が違う。古いツールの結果が占めるなら消す、会話そのものが占めるなら要約する | shared-gateway | metrics | 共通の基盤が、すべてのエージェントに同じ文脈の方針を1つ当てている。片方のエージェントは、使い終わったツールの結果が大半を占める。もう片方は、ツールをほとんど使わず、1日続く会話が占める。どちらも、長くなると答えが悪くなる | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は S46（圧縮）、S48（古いツールの結果を消す）、S202。`instructions`・しきい値・欄の名前で決めない。片方では利用者の言葉をそのまま残す必要がある、のような条件を1つ入れてよい。結論（どちらに何が効くか）を問題文に書かず、中身の内訳と使われ方から読み取らせる。過去の試験の ccarp2612-og-2.6-004（しきい値の案の評価）と分ける |
| ccdvp-og-1.4-002 | mechanism | direct | single | 7 | cache-safe instruction changes mid-conversation | システムプロンプトは、履歴の全部より前にある。書き換えると、会話の全部がキャッシュから外れる | web-application | cost-usage | 利用者がモードを変えるたびに、アプリがシステムプロンプトを書き換え、次の要求で会話の全部がキャッシュに書き直される | ガイド外（会話の途中の system メッセージ）。CCDV-F 2612 サンプル2（区切りの置き場所）を避ける。モデルとプラットフォームは対応していると書く |
| ccdvp-og-1.4-003 | mechanism | symptom | multi | 9、4 | large tool catalogs、persistent memory | ツールの定義は、使わなくても場所を取る。圧縮の要約は値を落とすので、要る値は外に書いて読み戻す | tool-agent | trace | 仕事の前から定義が文脈のほとんどを占める。圧縮のあと、自分で測った値を取り違える | 2つの症状に1つずつ手が対応する。サーバーごとにサブエージェントを置く手と、要約の指示を変える手は選択肢に出さない |
| ccdvp-og-1.4-004 | mechanism | symptom | single | 作り直し | persistent memory | メモリーツールは、クライアントの側で動く。Claude は操作を頼むだけで、どこに残すかは、アプリの処理が決める | chat-assistant | trace | 会話の中では `create` が成功するのに、次の会話の始めの `view` は、いつも空の `/memories` を返す | `h1b`。ガイド外（S49）。1.2-001（会話の記録と作業ファイル）と、決め手を分ける。API が覚えていると思う人が選ぶ誤り（利用者の ID を要求に付ける、など）を入れる |
| ccdvp-og-1.4-005 | mechanism | symptom | single | 8 | cache-safe instruction changes | 前の注意書きを消すのも、履歴の書き換え。消した所から後ろは、キャッシュに合わない | tool-agent | cost-usage | ツールの結果のたびに注意書きを足し、前の写しを消している。ツールとシステムプロンプトだけがキャッシュから読まれ、会話はほとんど全部が書き直される | `root-cause` で原因を問う（002 と 007 は手を問う）。消すことが履歴の編集になるとは書かない |
| ccdvp-og-1.4-006 | fit | tradeoff | single | 11 | tool-use techniques | ふるい分けだけが要る結果は、コードの中にとどめ、残りだけを文脈に入れる | background-jobs | architecture | 少ないツールで何百もの記録を1件ずつ確かめ、全部の生の記録が文脈に入る。要るのは例外だけ | ガイド外（ツールをコードから呼ぶこと）。確認は互いに独立で、コードを動かす環境がある。誤りは、まとめて並列に取る、古い結果を消す、サブエージェントに分ける |
| ccdvp-og-1.4-007 | mechanism | tradeoff | single | 10 | large tool catalogs、cache-safe | ツールの一覧は、要求のいちばん前にある。一覧を変えると、後ろが全部キャッシュから外れる | multi-tenant-service | cost-usage | 番ごとに要るツールだけを選んで一覧を作り直す。文脈は小さいが、新しいメッセージのたびに会話の全部がキャッシュに書き直される | 003（定義が場所を取る）と、症状と正解の役目を分ける。変えない一覧と、後から見つけるツール |
| ccdvp-og-1.4-008 | mechanism | symptom | single | 12 | approaching context limits or cost ceilings | キャッシュが下げるのは値段だけ。文脈の中の場所は空かない | long-running-agent | metrics | 前の部分をキャッシュにして費用は下がったのに、長い実行は今も文脈の上限で止まる | キャッシュを強める手が、いちばん選ばれやすい誤り。キャッシュした分も場所を取るとは書かない |

数の内訳（D1 の31問）：型は direct 9・symptom 9・tradeoff 12・knowledge 1、形式は single 29・multi 2。形は mechanism 17・evidence 2・control 2・fit 10。「数値」で決まる問題は0。
## D4 Diagnosis and Operations（18問。2026-12-26）

切り口の番号は `notes/ts/<スキル>.md` の Question angles の番号。目安は `parallel.md` の「4」（direct 5・symptom 9・tradeoff 4、複数選ぶ2）。

- **2026-12-26 夜の作り直し（`h4`。並行の C が担当）**：4.1-001、4.1-003、4.2-002、4.2-004、4.2-005、4.2-006、4.2-007、4.2-009。行は新しい中身に替えた。決め手は、公式のふるまい（資料の番号はメモ）。

### 4.1（9問）

ほかの自作の3試験の正解の文を検索し、切り口3（失敗を隠すツール。ccarf-og-2.2-002、ccdvf2612-og-4.2-008）を外した。切り口5は、CCDV-F 2612 と CCDV-P のサンプル1に近いので使わない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-4.1-001 | evidence | symptom | single | 4 | origin (data) | `cited_text` は、送った文書から API が抜き出す。だから、古い値が引用に出ていれば、モデルの作り話でも検索の漏れでもなく、送った文書そのものが古い | knowledge-assistant | trace | 一部の製品だけ、保証の期間を古い値で答える。答えには引用が付き、`cited_text` も古い値。キャッシュの読み取りは多い | **`h4` で作り直し。** ガイド外（S68、S51）。誤りの例：プロンプトキャッシュが古い文書を返している（キャッシュは、同じ中身にしか当たらない）、同じ要求を何度も送って揺れを見る、答えの前に引用させる。引用の仕組みを問題文で説明しない。3.1-005・2.4-008（引用の番号、単位）と分ける |
| ccdvp-og-4.1-002 | evidence | direct | single | 9 | non-deterministic failures | 保存した同じ要求を何度か送ると、モデルの揺れか、上流の入力の違いかが分かれる | background-jobs | error-log | 同じ仕事がときどき失敗し、やり直すと通るので、終わりにしようとしている | `first-step`。失敗した要求の全文が保存してある。直すのでなく、切り分ける手を問う |
| ccdvp-og-4.1-003 | evidence | symptom | single | 10 | agent harness、origin (tools) | ツールの失敗は `is_error` で伝える。空の結果は「見つからない」に見える | tool-agent | trace | 注文があるのに「ない」と答える。MCP サーバーの記録では時間切れで `isError` が `true`。次の要求には、中身が空の `tool_result` だけがある | **`h4` で作り直し。見本（`review/harder-samples.md`）の英文を計画に起こす。** "loop" は "the application's agent loop" と書く。根拠は S63、S10 |
| ccdvp-og-4.1-004 | evidence | symptom | single | 足した切り口（tools） | origin (tools) | ツールの結果にあるのは、送られた文字だけ。単位のない数を、Claude は確かめられない | tool-agent | trace | 請求の答えの金額だけが、何倍も大きい。呼び出しは正しく、答えの数字はツールの結果と同じ。保存された記録も正しい | 切り口8から替えた（1.1-002 と同じ理解だった）。もとの資料は S203（道具の結果は、読んで分かる形で返す）と S63。どの層が正しいかを証拠で示す。元のデータが違う話（4.1-001）と分ける。計算させない |
| ccdvp-og-4.1-005 | evidence | symptom | single | 11 | origin (model output) | モデルが「した」と言うことは文章で、実行した証拠ではない | web-application | incident | 「受付番号を作りました」と答えたのに、その回のトレースに呼び出しがない | 二重の支払いや冪等キーの話にしない。ほかの回は呼び出しも番号もあると書く |
| ccdvp-og-4.1-006 | evidence | symptom | single | 足した切り口（harness、非決定） | non-deterministic failures、agent harness | 1つの応答の中の複数のツール呼び出しは、終わる順がまちまち。結果は、順番でなく呼び出しの ID で結び付ける | web-application | error-log | 1件ずつ調べると正しいのに、2件を一度に調べたときだけ、ときどき2件の答えが入れ替わる。ツールの記録では、どちらの結果も正しい | 切り口2から替えた（7.1-005 と同じ筋だった）。ガイド外（`tool_use` の ID）。もとの資料は S63。原因を言わずに、入れ替わるのは後から出した呼び出しが先に終わった回だけ、という証拠を見せる |
| ccdvp-og-4.1-007 | evidence | symptom | multi | 6、7 | multi-agent failures | 引き渡しの所を1つずつ見る。まとめ役の書き直しで細部が失われ、断られた応答は「見つからない」に見える | multi-agent | trace | 報告書の1つの節は細かい所が違い、別の節は「情報はない」と書く。前者はサブエージェントの報告が正しく、後者は空の応答と `refusal` の停止の理由が残っている | 2つの症状に1つずつ手が対応する。まとめ役は自分たちのコード。原因の名前を書かない |
| ccdvp-og-4.1-008 | evidence | symptom | single | 1 | multi-turn、agent harness | エージェントが知っているのは、要求に入っているものだけ。履歴の欠けは、モデルが弱くなったように見える | long-running-agent | incident | 別のワーカーに移った会話だけ、済んだ手順をくり返し、自分の決めたことと食い違う | S209 の話を写さない。圧縮は動いていないと書く。文脈の方針は 1.4。履歴の一部が欠けていることを見せるが、答えとして言い切らない。**捨てた（b42 の4回目。選択肢だけで、形から当てられる指摘が2回直しても消えなかった。4.1-010 で作り直す）** |
| ccdvp-og-4.1-009 | evidence | symptom | single | 10 | retrieval-grounding failures、agent harness | 検索が見つけたことと、モデルに届いたことは別。段ごとの記録を比べて、落ちた所を決める | knowledge-assistant | trace | 複数のサービスを通る問い合わせの窓口。検索のサービスの記録では、正しい一節が上位にある。それでも、長い会話の後半では「見つからない」と答える。同じ質問を新しい会話で送ると、正しく答える | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は S202・S205（トレースを段ごとに読む）と、ツールの結果を短くする・消す処理の資料。落ちた所（要求に入る前に、アプリの処理がツールの結果を短くした）は、`withhold` にし、段ごとの記録の並びから推理させる。問いは、いちばんありそうな原因か、最初に比べる所。誤りは、検索の順位、モデルの長い文脈での取りこぼし、断り（refusal）など。4.1-001・003・008 と分ける |
| ccdvp-og-4.1-010 | mechanism | symptom | single | 予備（まとめ資料の表の下の Reserve） | agent harness、multi-turn | サーバー側のツールのくり返しが上限に達すると、応答は `pause_turn` で一度止まる。最後の答えではなく、応答をそのまま送り返すと続きをする | chat-assistant | trace | 調べ物の多い質問でだけ、途中までの調べで答えが終わる。エラーはなく、停止の理由は `pause_turn` | 4.1-008 の作り直し（切り口は別）。ガイド外（`pause_turn`）。資料は S14。出力の長さ切れ（2.1-007）や、空の応答（4.1-009）と、症状も手も分ける。検索などのサーバー側のツールだけを使い、チームのコードが動かすツールはないと書く。意味は問題文で説明しない。Resumable Messages は使っていない筋にする。選択肢は、正解だけが症状を言い直す形にしない |

数の内訳（9問）：symptom 8・direct 1、evidence 7・mechanism 2、複数選ぶ1（4.1-008 を 4.1-010 に替えたあと）。材料は trace 5・error-log 3・incident 1。「ガイド外」3問。

### 4.2（9問）

ほかの自作の3試験の正解の文を検索し、切り口12（プロンプトの変更を評価の関門に通す。ccdvf2612-og-2.3-008）を外した。「postmortem findings」は、切り口11の問題で一緒に問う。切り口7・8は使わない（7 は 6 と近く、8 は 5.3 と重なりうる）。**切り戻し（rollback）が正解になるのは 4.2-001 だけ。**

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-4.2-001 | fit | tradeoff | single | 1 | mitigation、rollback | 切り戻しに要るのは、よい版であって、確かめた原因ではない | chat-assistant | incident | プロンプトを公開した直後から答えが悪くなった。原因は分からない。前の版はすぐ戻せる | `first-step`。前の版に依存するものがないことを、技術の事実で1つだけ書く。会話ごとに版を固定する話（2.3-009）にしない |
| ccdvp-og-4.2-002 | mechanism | symptom | single | 2 | mitigation、rollback | セッションの更新は、ツールとサーバーの一覧の置き換え。足し込みではない | long-running-agent | config | 誤った記録を返す MCP サーバーを止めようと、開いたセッションにその項目だけの更新を送ったら、ほかのツールも全部なくなった | **`h4` で作り直し（深さの確かめのあと、筋をもう一度替えた）。** ガイド外（S93）。置き換えだとは書かず、見えたことから推理させる。1.2-006（新しいセッションで続ける）は、ファイルがサンドボックスにしかないことでふさぐ |
| ccdvp-og-4.2-003 | evidence | symptom | single | 3 | triage、outage | 変えていないサービスにも同じエラーが出ているなら、原因は公開でなく、共通の頼り先にある | web-application | metrics | プロンプトを公開したあと、過負荷のエラーで失敗し始めた。公開していないサービスも同じように失敗している | 過負荷のエラーだけにする（CCDV-P サンプル1を避ける）。ブレーカーの設計は 2.1。知らせは人向けの話にしない |
| ccdvp-og-4.2-004 | evidence | symptom | single | 4 | triage、quality regression | 履歴から思考のブロックを消すと、前の判断の理由が失われ、同時に、キャッシュの前方一致も崩れる。2つの症状は1つの変更から出る | long-running-agent | trace | 長い作業のエージェントが、公開のあと、自分の決めたことを忘れてくり返す。同じ回から `cache_read_input_tokens` もほとんどなくなった。2つを別の障害として、別の担当に渡そうとしている | **`h4` で作り直し。** ガイド外（S343、S209、S51）。S209 の話（1時間の空き、Claude Code）を写さない。要求の中身に見えることだけを書き、理由は書かない。誤りの例：キャッシュの寿命を延ばす（中身が変われば当たらない）、努力度を上げる、文脈の大きいモデルにする |
| ccdvp-og-4.2-005 | mechanism | tradeoff | single | 5 | mitigation | 自分の設定がないツールは、既定（`default_config`）に従う。だから、あとから足されるツールは、既定で決まる | multi-tenant-service | incident | 複数の顧客が使うエージェントが、配送会社の MCP サーバーを使う。サーバーは公開のたびにツールが増える。前回の公開で増えたツールを Claude が呼び、買い手に誤った通知が送られた。エージェントに要るのは、配送状況を読むツール1つだけ | **`h10` で作り直す（ユーザー。関門③の1回目）。** 問う理解と、正解・誤りの手の形は変えずに、状況を替える。ユーザーの指摘：①復旧の作業中にツールが足されるのは不自然 → ふだんの公開で増える、にする。②データが壊れていると、読むツールの結果も信頼できない → 事故は、データの誤りでなく、余計な送信にする（読むツールが返すデータは正しい、と自然に分かる話）。問いは「この事故を止め、次の公開でも起こさず、ほかの仕事を続ける」。ガイド外（S64、S53）。誤りは、`defer_loading`、1つだけの無効化、一覧の固定。7.1-006 と分ける。場面と材料は、筋に合わなければ替えてよい |
| ccdvp-og-4.2-006 | mechanism | symptom | single | 足した切り口（別に版を持つもの） | rollback | Skill の版は、アプリの公開とは別。`version` を書かない要求は、いつも最新の版を使う | document-pipeline | incident | 公開のあと要約が悪くなり、アプリのコード、プロンプト、モデルを前の公開に戻した。それでも新しい要約は悪いまま。Skill の新しい版が、同じ日に登録されていた | **`h4` で作り直し。** ガイド外（S65、S342）。`version` を書いていないことは、要求の `skills` の欄を見せて分からせ、最新が使われるとは書かない。2.3-008（プロンプトの「最新」）と症状を分け、切り戻しが届かない話にする。前の形（保存ずみの要約）は、常識で選べた |
| ccdvp-og-4.2-007 | mechanism | symptom | multi | 9 | communication | 呼ぶ側の SDK は、エラーの状態コードで、送り直すかを決める。問い合わせには、応答の request ID が要る | shared-gateway | error-log | 障害の間、ゲートウェイは Claude の失敗を全部 400 と文章にして返した。アプリは送り直さずに失敗した。サポートは、時刻とエラーの文からは、その要求を見つけられなかった | **`h4` で作り直し。** ガイド外（S10）。2つの症状に1つずつ手が対応する（元の状態コードと本文をそのまま返す／失敗した応答の request ID を残して渡す）。誤りの例：アプリの `max_retries` を上げる（400 は送り直さない）、メッセージの `id` を渡す（失敗した応答にはない）、200 で返す。2.3-007（ヘッダーと欄を通す）と 2.1-004（待ち時間）と分ける |
| ccdvp-og-4.2-008 | evidence | direct | single | 10 | regression evaluations | 障害から作った課題は、障害を起こした版で失敗して、はじめて役に立つ | eval-pipeline | eval-results | 障害のあとに足した課題が、悪い版でも全部通る。課題は短く、報告は長い会話から来ていた | 原因は分かって直したと書く。判定役が人と合わない話にしない（CCDV-P サンプル2） |
| ccdvp-og-4.2-009 | mechanism | direct | single | 11 | monitoring coverage、postmortem findings | ストリームでは、200 のあとにエラーのイベントが届くことがある。SDK はそれを送り直さず、状態コードの監視にも出ない | web-application | process | 答えが途中で切れたという声が続いた。応答は 200 で、要求は1回だけ、読み取り中に `overloaded_error` が出ている。振り返りの案は、`max_retries` を上げ、5xx の割合で知らせること | **`h4` で作り直し。** ガイド外（S10、S11、S24）。`evaluate-proposal`。評価の対象は「途中で切れた答え」だけ（ほかの呼び出しは 529 で断られうるため）。CCDV-F 2612 サンプル1を使わない |

数の内訳（9問）：tradeoff 3・symptom 2・direct 4、fit 3・mechanism 2・evidence 4、複数選ぶ1。「ガイド外」なし。D4 の18問では direct 5・symptom 10・tradeoff 3、evidence 12・mechanism 3・fit 3、複数選ぶ2（目安は direct 5・symptom 9・tradeoff 4、evidence 11・mechanism 4・fit 3）。
## D3 Observability and Production Monitoring

22問（3.1 が8問、3.2 が7問、3.3 が7問。2026-12-26 夜、並行の「C」）。列の意味は D2 と同じ。切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。

- ほかの自作の3試験の正解の文を語で検索した。CCAR-P 2612 の 3.4（5問）は「何を測って知らせるか」の話なので、同じ筋を使わない：黙って落ちた代わりの経路の割合（001）、ツールごとの失敗率（002）、サブエージェントごとのトークン（003）、テナントごとの合格率（004）、毎日の抜き取り採点を社内だけで行う（005）。
- キャッシュの欄を費用の計算に入れ忘れる話（ccdvf2612-og-5.3-007）も使わない。3.1 の切り口6は、これと重なるので外した。
- 選択肢の長さ、語数、結び方は `parallel.md` の「5」。

- **2026-12-26 夜の作り直し（`h3`）**：3.2-001、3.2-005、3.3-007 を、`exam.md` の「7-1」の難しさに作り直す。行は新しい中身に替えた（下の「数の内訳」は、作り直す前のもの）。

### 3.1（8問。`b31`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-3.1-001 | mechanism | direct | multi | 1、11 | distributed traces for tool calls、content-capture configuration | スパンは、その処理を動かした所だけが記録する。本文を記録しない設定でも、自分で付けた ID の文字はそのまま出る | tool-agent | trace | SDK 側のトレースだけを出していて、API の中で動くツール（MCP connector）の時間が見えない。会話の ID の欄に、客のメールアドレスが見える | ガイド外（API 側のトレース）。会話の ID は SDK 側のスパンにだけ出るので、計画で向きを逆にした。2つの症状に1つずつ手が対応する。片方の手がもう片方の前提にならないこと |
| ccdvp-og-3.1-002 | mechanism | direct | single | 2 | distributed traces | 呼び出しと一緒にトレースの文脈を渡したときだけ、1つのトレースにつながる | web-application | trace | 自作の HTTP クライアントで API を呼び、アプリのスパンと Claude のスパンが、別々のトレースとして届く | ガイド外（`traceparent`）。選択肢には名前と効き目の両方を書く |
| ccdvp-og-3.1-003 | evidence | symptom | single | 4 | token and cost metrics | 同じトークンが、トレースの複数の段に出る | shared-gateway | cost-usage | スパンから作ったトークンの集計が、使用量のレポートよりずっと多い。同じスパンは2度届いていない | 数はスパンのものだと書く。差は言葉で書き、読み手に足し算をさせない。`root-cause` でもよい |
| ccdvp-og-3.1-004 | mechanism | symptom | single | 5 | token and cost metrics | スパンは、直すための記録で、会計の記録ではない。落ちることがあり、標本にすると一部しか残らない。請求は、使用量の記録から出す | multi-tenant-service | cost-usage | 多数のテナントへの請求を、トレースのスパンにあるトークンの数から計算している。通信が増えたので、トレースは一部だけを残すようにした。請求の合計が、Claude の請求書より小さくなり、差はテナントによって違う | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は S80（スパンの送り方）と、応答の `usage`・使用量の資料。欄の名前で決めない。標本にしたことと差が出たことは事実として書き、つながりは書かない。誤りは、割合で割り戻す、送り直す、請求書の合計を等分する、など。6.1-007（予算で止める）、3.2-007（レポートの遅れ）と分ける |
| ccdvp-og-3.1-005 | mechanism | direct | single | 8 | grounding traceability | 引用の位置は、その要求の中でしか意味を持たない | knowledge-assistant | architecture | 数週間後に「どの文章が根拠か」を調べる。残っているのは答えと、引用の文書の番号だけで、文書は改訂された | 正解は「引用ごとに、引用文と、番号が指す規程の ID・版を記録する」。ccdvf2612-og-6.4-004（出典が1つにまとまる）と分ける。検索の誤りは 2.4 |
| ccdvp-og-3.1-006 | mechanism | symptom | single | 3 | distributed traces for agent loops | 1つのセッションは、いくつものトレースに分かれる。長く続くエージェントは、セッションの ID でまとめて読む | long-running-agent | trace | 数日続くエージェントのセッションに、利用者が何度も追加の指示を送る。誤った操作の原因を調べる当番が、その操作のトレースを開いても、判断のもとになった前のやり取りが見えない。どのトレースにもエラーはなく、欠けたスパンもない | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は S80・S82（Managed Agents のセッションとトレース）。属性の名前で決めない（選択肢は「セッションでまとめる」という手で書く）。誤りは、本文も記録する、保存の期間を延ばす、1つのトレースを開いたままにする、など。3.1-002（文脈を渡して1つのトレースにつなぐ）と、原因と手を分ける |
| ccdvp-og-3.1-007 | control | direct | single | 10 | content-capture configuration under privacy constraints such as zero-data-retention | ZDR が守るのは Anthropic の側の保存で、自分たちの監視の基盤への写しは守らない | multi-tenant-service | requirement | ZDR で動くサービスが、遅い要求を調べるために、本文ごと外の監視の基盤へ送ろうとしている | 遅さを調べるだけなら、本文のない記録で足りる。規制の名前、契約の話を書かない。「ZDR なら本文の記録はできない」と書かない |
| ccdvp-og-3.1-008 | mechanism | direct | single | 12 | structured log events | 1件ごとの詳しい記録はログのイベントに置き、メトリクスのラベルは種類の少ないものだけにする | document-pipeline | config | 失敗したツール呼び出しを探すために、要求の ID をメトリクスのラベルに足したら、基盤が遅くなり、1件ずつは追えないまま | 4つの選択肢に「ログ」を出し、正解だけの印にしない |

数の内訳（3.1）：型は direct 5・symptom 2・knowledge 1、形は mechanism 6・evidence 1・control 1、複数選ぶ1、「数値」0、「ガイド外」4。

### 3.2（7問。`b32`）

切り口2（最初の文字までの時間）は 6.2 に近く、4・5・11 は、CCAR-P 2612 の 3.4（テナントごとの合格率、毎日の抜き取り採点）と筋が重なるので使わない。10 は予備。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-3.2-001 | mechanism | symptom | single | 1 | service level indicators (SLIs) | Agent SDK の `ResultMessage` は、最後が API の失敗でも `subtype` が `success` になる。成功したかは `is_error` も見る | background-jobs | metrics | 成功率の指標は `subtype` が `success` の実行を数えていて、ほぼ100%。それでも、答えの所にエラーの文が入った仕事が出ている | **`h3` で作り直し。** ガイド外（S111）。指標が何を数えるかを問う。エラーの文が `result` に入ることは見えたこととして書き、`is_error` の意味は書かない。誤りの例：上限の `subtype`（`error_max_turns` など）を数える、要求ごとの HTTP の状態を数える、`num_turns` を見る |
| ccdvp-og-3.2-002 | mechanism | tradeoff | single | 3 | SLOs、alerting | 呼び出すかどうかは、1件ごとの失敗でなく、エラーバジェットの減る速さで決める | shared-gateway | metrics | 再試行で吸収される短い失敗のたびに呼び出され、何週間も続いた小さな失敗では一度も鳴らなかった | ガイドだけが根拠。減る速さの数値と窓の長さで決めない |
| ccdvp-og-3.2-003 | evidence | symptom | single | 6 | detect quality drift | 決まった評価が横ばいで、本番の点数だけが下がるなら、変わったのは来る質問のほう | chat-assistant | eval-results | 毎日、本番に対して動かす評価は横ばい。生の会話の点数だけが週ごとに下がる。何も公開していない | 正解は、最近の質問を評価の問題と比べること。採点の抜き取り方は 5.3、評価に足すことは 5.1 |
| ccdvp-og-3.2-004 | evidence | direct | single | 7 | dashboards、behavioral regressions | 指標を変更と結び付けるには、どの版が答えたかを、要求ごとに一緒に記録しておく | knowledge-assistant | rollout-plan | プロンプト、設定、振り分けの変更が、別々の利用者へ少しずつ出ていて、質が下がったのがどれのせいか、グラフからは分からない | 1つずつ公開する手は 2.3-005 の答えなので、選択肢に出さない |
| ccdvp-og-3.2-005 | mechanism | symptom | single | 8 | drift after model updates、behavioral regressions | 予備のモデルが答えた要求では、応答に残るのは予備の答えの停止の理由。予備は、断られたときに動き、過負荷では動かない | chat-assistant | metrics | 新しいモデルに移り、予備に前のモデルを指定した。`refusal` は1件もなく、過負荷のエラーは前と同じだけ出ていて、使用量には前のモデルが毎日出ている | **`h3` で作り直し（深さの確かめのあと、筋をもう一度替えた）。** ガイド外（S16、S15、S340、S42）。記録の食い違いを、いちばんよく説明する読み方を問う。何で予備が動くかは、問題文に書かない（S16 で外す）。G-2.1-a は両立 |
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
| ccdvp-og-3.3-007 | mechanism | symptom | single | 足した切り口（11 の近く） | aggregation、quantify | バッチの要求は、API が何度か処理することがあり、試みごとに別のトレースのスパンが出る。失敗した試みは `ERROR` でも、要求はあとで成功しうる | document-pipeline | fleet-telemetry | スパンの `ERROR` の割合から出した失敗の率が高いのに、夜のバッチの結果はほとんど成功している | **`h3` で作り直し。** ガイド外（S340）。何を1件と数え、結果をどこから取るか（`custom_id` とバッチの結果）。`request-id` やトレースでまとめる手は、試みごとに別なので外れる。数は書かない。前の形（セッションと利用者で数える）は、常識で選べた |

数の内訳（3.3）：型は symptom 6・direct 1、形は evidence 4・mechanism 3、複数選ぶ1、「数値」0。

D3 の22問：型は direct 8・symptom 12・tradeoff 1・knowledge 1、複数選ぶ2（どちらも目安どおり）。形は mechanism 13・evidence 8・control 1 で、目安（9・12・1）より `mechanism` が多い。まとめ資料の切り口で、しくみの理解で決まるものが多かったため。「数値」は0（目安は3まで）。
## D5 Evaluation Engineering and Quality Assurance（21問。2026-12-26）

切り口の番号は、`notes/ts/<スキル>.md` の Question angles の番号。ほかの自作の3試験と筋が重なる切り口は `log-d5.md` の表にあり、使わない。程度は言葉で書き、割合や件数の計算で決めない。

### 5.1（7問。`b51`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-5.1-001 | evidence | symptom | single | 4 | contamination | 試行のあとに残った物が見えると、エージェントは解かずに点を取れる | eval-pipeline | trace | 同じ課題を何度も試すうちに点が上がった。トレースでは、前の試行が残したファイルを開いている | 原因の名前（汚染、使い回しの環境）を問題文で言わない。プロンプトで禁じる手がいちばん選ばれそうな誤り |
| ccdvp-og-5.1-002 | evidence | tradeoff | single | 6 | behavioral checks、regression suites | 採点役ごとの結果を分けて見る。手順の並びを照らす採点役だけが落ちるなら、直すのは採点の組み方 | tool-agent | eval-results | どの課題も、最後の状態、必ず守る1手順、ツールの並び（trajectory）の3つの採点役を全部通れば合格。新しいモデルでは並びだけが落ち、合格率が崩れた | **`h5` で作り直す。** 用語で書く（outcome、assertion、exact trajectory match、binary scoring）。正解は、並びの採点役を外し、残り2つを全部通す形のまま残すこと。いちばん選ばれそうな誤りは、重み付きの点としきい値に替える手（必ず守る手順を破っても通る）と、新しいモデルの並びを正解に録り直す手。根拠 S205・S166。本人確認と返金の例は S205 と同じなので使わない |
| ccdvp-og-5.1-003 | mechanism | direct | multi | 1、7 | golden sets、coverage gaps、CI/CD evaluation gates | 一覧にない種類の失敗は見つからない。1回ずつの試行では、下がったのか揺れなのか分からない | chat-assistant | eval-results | 公開のたびに合格するのに、いくつもの用件を混ぜた依頼の苦情が続く。同じ版をもう一度流すと、別の件で落ちる | 2つの症状に1つずつ手が対応する。振り返りの手順（4.2）や、本番の標本の取り方（5.3）を決め手にしない |
| ccdvp-og-5.1-004 | fit | tradeoff | single | 8 | CI/CD evaluation gates | 速くて結果の決まる確認は変更のたびに、遅い採点は公開の前に置く | web-application | process | 判定役を含む全部の評価がコミットのたびに走り、開発者が待ちきれずに飛ばす | 待ち時間の数を決め手にしない。CI の中の置き場所の選び分けで決める |
| ccdvp-og-5.1-005 | evidence | symptom | single | 10 | retrieval precision and groundedness metrics | groundedness は、渡された一節に合っているかだけを見る。一節が正しいかは見ない | knowledge-assistant | metrics | groundedness は高いままなのに、利用者は古い文書や関係の薄い文書からの答えを受け取る | 正解は測り方（検索を別に測る）。検索の直し方（2.4）を正解にしない |
| ccdvp-og-5.1-006 | mechanism | tradeoff | single | 11（向きを替えた） | release criteria for prompt changes | 同じ問いを両方に解かせたら、1問ごとの差で比べる。2つの点の信頼区間が重なっていても、差が本物のことがある | document-pipeline | eval-results | 新旧のプロンプトを同じ評価の組に通した。2つの点の95%信頼区間は重なるが、1問ごとの差の信頼区間は0をまたがない。公開してよいか | **`h5` で作り直す。** 種類ごとの下限の話はやめる。いちばん選ばれそうな誤りは「区間が重なるから差はない」。区間の数字は書かず、重なる・0をまたがない、と書く。計算させない。根拠 S206。5.3-004（本番の通信が少ないときの選び方）とは、出た結果の読み方で分ける |
| ccdvp-og-5.1-007 | mechanism | direct | single | 足した切り口（pass@k と pass^k） | release criteria for prompt, model, and agent changes | pass@k は1回でも通ればよい。pass^k は毎回通ること。いつも頼られるエージェントは後者で決める | chat-assistant | eval-results | 新しいプロンプトで pass@10 は上がり、pass^10 は下がった。公開をどちらで決めるか | **`h5` で作り直す。`review/harder-samples.md` の見本 5.1-007 の英文をそのまま計画に起こす。** 前の話（本番と同じ構成での評価）とは別の理解。ガイド外（S205 の言葉）。`note` か解説で意味を書く。1つの記事だけの言葉は、このスキルでこの1問だけ |

選ばなかった切り口：2（ccdvf2612-og-4.1-008）、5（ccdvf2612-og-4.1-006）、3（ccdvf2612-og-6.2-007 に近い）、9（ccarp2612-og-4.7-003 と 4.3-005 に近い）。

### 5.2（7問。`b52`）

公式サンプル2（先に出たほうを選びがちで、人とも合わない判定役。順番を混ぜて測り直し、合うまで合否を任せない）と、筋も正解も重ねない。「人のラベルで測り直す」で正解が決まる問題は2問まで。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-5.2-001 | evidence | symptom | single | 2 | inter-rater reliability | 人どうしが合わないなら、判定役が合うべき的がない。先に基準の意味をそろえる | document-pipeline | process | 要約の判定役がラベルとよく食い違う。同じ要約に2人の専門家が付けたラベルも、同じくらい食い違う | 正解は、基準を決めてラベルを付け直す段を、判定役の調整の前に置くこと。強いモデルに替える手がいちばん選ばれそうな誤り |
| ccdvp-og-5.2-002 | evidence | symptom | single | 7 | judge drift across model versions | 関係のないいくつもの仕事の点が、同じ時に同じ向きへ動いたら、疑うのは仕事でなく、共通の判定役 | eval-pipeline | metrics | 共通の評価の基盤の判定役を、互いに関係のない数個のアプリが使う。同じ週に、どのアプリの点も下がった。どのアプリも変更していない。人が抜き出して見た質は、変わらない。判定役は、ゲートウェイの名前でモデルを指していて、その名前の向き先は基盤のチームが管理する | **`h11` で作り直す（ユーザー。2026-12-27：公式資料の知識だけでは解けない）。** 根拠は S224（もとのモデルが変わると、判定役の厳しさが変わる。点が思いがけず動いたら、まず評価の側を見る。違う判定役の点を比べない）。向き先が変わったことは、原因として書かない。問いは、最初にすること。正解は、固定した人のラベル付きの組で判定役を測り直す。誤りは、各アプリのプロンプトを戻す、標本を増やす、合格の線を下げる、など。過去の試験の ccarp2612-og-4.3-004 と、症状（数個のアプリが一緒に動く）で分ける |
| ccdvp-og-5.2-003 | evidence | symptom | single | 3 | rubric design、inter-rater reliability | 人どうしの一致が高く、判定役の自分との一致も高いのに、人と判定役が合わないなら、ばらつきでなく基準の抜け | web-application | eval-results | 専門家どうしの κ は高い。判定役を同じ答えに何度も使っても結果は同じ。判定役と人の κ だけが低く、食い違いは注意書きの付いた答えに集まる | **`h5` で作り直す。** 用語のまま書き、意味を説明しない（Cohen's kappa、inter-rater、test-retest）。いちばん選ばれそうな誤りは多数決（ばらつきには効くが、同じ偏りは残る）と、専門家のラベルの付け直し（人どうしは合っている）。根拠 S224・S205 |
| ccdvp-og-5.2-004 | evidence | symptom | single | 4 | bias and position effects | 順番を入れ替えても同じ答えを選び、何度やっても同じなら、残るのは答えの中身に付いて動く偏り。長さや見た目との関係を調べる | eval-pipeline | eval-results | 2つを比べる判定役は、順番を入れ替えても、くり返しても、ほぼ同じ答えを選ぶ。それでも専門家の好みと合わない | **`h5` で作り直す。** 名札の話はやめる。公式サンプル2（先に出たほうを選ぶ）と重ねないため、順番の偏りはないと分かる結果を書く。長さは、答えにも問題文にも原因として書かない。いちばん選ばれそうな誤りは「両方の順で同じ答えのときだけ勝ちにする」（順番の偏りにだけ効く）と、多数決。正解は、判定と、長さや書式などの表面の特徴との相関を見て、基準で除くこと。ccarp2612-og-4.3-001 は長さと決まっていて基準を分ける話なので、切り分けの段で分ける。根拠 S224 |
| ccdvp-og-5.2-005 | mechanism | symptom | single | 10 | judge drift across model versions | 出力の上限は、考えた分と本文を合わせて数える。判定が書かれる前に切れた返事は、不合格でなく採点の失敗 | eval-pipeline | trace | 判定役を新しいモデルに替えたら不合格が急に増えた。増えた分の判定役の返事は `stop_reason` が `max_tokens` で、採点のコードは合格の印のない返事を不合格にする | **`h5` で作り直す。** ゲートウェイの別名の話はやめる。上限が考えた分も数えることは書かない（ガイド外。S73）。いちばん選ばれそうな誤りは、基準をゆるめる・合格の線を下げる・新しい判定役を人のラベルに合わせ直す。正解は、上限を上げ、判定のない返事を採点の失敗として数え直すこと。モデルの名前は書かない。根拠 S72・S73 |
| ccdvp-og-5.2-006 | evidence | symptom | single | 11 | calibration against human-labeled data | 判定役の確かめは、確かめた種類の仕事にだけ効く。別の種類に使う前に、その種類の人のラベルで確かめる | eval-pipeline | eval-results | 短い問い合わせの返事で人とよく合った判定役を、共通の評価のサービスにして、ほかのチームにも開いた。長い報告書を作るアプリのチームが使うと、公開の関門は通るのに、利用者の苦情が多い。返事のアプリでは、今も人と合っている | **`h11` で作り直す（ユーザー。2026-12-27：公式資料の知識だけでは解けない）。** 根拠は S224（信じる前に、人が標本にラベルを付け、一致を確かめる）と S72・S205（仕事ごとに、基準と確かめを作る）。合格の線の決め方、順位の相関など、一般の評価の知識で決めない。問いは、最初にすること。誤りは、もっと強いモデル、点の線を上げる、何度も採点して多数決、など。5.2-001・003 と分ける |
| ccdvp-og-5.2-007 | mechanism | direct | multi | 6、9 | calibration、rubric design | 判定役の答えを見せて付けたラベルは、確かめにならない。判定役は、見せられていない根拠を確かめられない | knowledge-assistant | architecture | 採点者は判定役の結果を見てから付ける。判定役は質問と答えだけを受け取り、検索した一節にない主張も合格にする | 2つの欠陥に1つずつ手が対応する。「分からない」を足す手は決め手にしない（ccdvf2612-og-4.1-003） |

選ばなかった切り口：4（サンプル2と ccarp2612-og-4.3-001 に近い）、10、11、12（予備）。

### 5.3（7問。`b53`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-5.3-001 | evidence | symptom | single | 1 | live-traffic sampling | 評価を付ける利用者は、自分で選んで付けている。その点は全体の質を表さない | chat-assistant | metrics | 利用者が評価を付けた会話だけを採点していて、点は悪い。ほとんどの利用者は用が済み、評価を付ける人は少ない | 「無作為に標本を取る」が正解になるのは、この問題だけ |
| ccdvp-og-5.3-002 | mechanism | symptom | single | 足した切り口（S206 の Recommendation #2。まとめ資料の6の、標本での形） | live-traffic sampling | 会話を単位に無作為に取った標本では、同じ会話の返信どうしは独立でない。返信を1件ずつ数えると標準誤差が小さく出すぎ、何も変わっていないのに差があるように見える。標準誤差を会話ごとにまとめて（cluster）出す | chat-assistant | metrics | 毎日、会話を無作為に選び、その返信を全部、判定役に採点させる。返信の点から出した信頼区間は狭い。何も変えていない日にも区間が前の日と重ならず、警告が何度も鳴る | **`h9` で作り直す（ユーザー。正解の手が公式資料にないため）。** 正解の根拠は S206（"clustering standard errors on the unit of randomization"、まとめないと、ない差を見つけてしまう）。誤りは、S206・S224 がほかの場面で勧める手にする：同じ返信を何度も採点して平均する（判定のばらつきを減らす）、同じ項目の対の差で比べる（日ごとに会話が違うので組めない）、同じ会話から取る返信を増やす。返信を全部の通信から1件ずつ無作為に取る手は、正しくなりうるので出さない。5.3-003（A/B を途中で止める）と分けるため、A/B の話にしない。判定役は人と合っていて、版もモデルも変わっていないと書く。計算させない。「独立でない」「まとめる」を問題文に書かない |
| ccdvp-og-5.3-003 | mechanism | direct | single | 足した切り口（S224 の「Preregister」と「Report statistics fully」） | A/B testing | 結果を見てから、勝った指標や区分を選ぶと、偶然の差を選ぶ。何を、どの指標で、どこまで良くなれば出すかを、先に決める | web-application | process | 新しいプロンプトを、利用者を無作為に分けて比べている。終わってから、多数の指標と利用者の区分を並べ、どれかで勝っていれば公開する。ほとんどの版がどこかで勝つが、公開したあと、どの指標も良くならない | **`h11` で作り直す（ユーザー。2026-12-27：公式資料の知識だけでは解けない）。** 根拠は S224（結果を見る前に、主な指標、比べ方、見る区分、しきい値を書く。多く比べたら補正する）。**途中で止める話、逐次の検定、必要な件数の計算を使わない。** 誤りは、S224・S206 がほかの場面で勧める手にする（件数を増やす、区分ごとに分けて報告する、など）。計算させない。5.3-002・004・007 と分ける |
| ccdvp-og-5.3-004 | fit | tradeoff | single | 7 | A/B testing | 通信が少ないときは、分けて比べるより、同じ入力を両方に通して1件ずつ比べる | background-jobs | requirement | 利用の少ない社内の道具で、2つのプロンプトの試験が何週間も決着しない | 1回で終わる出力に限る。使える過去の入力があることを書く。数を書かない |
| ccdvp-og-5.3-005 | mechanism | symptom | single | 8 | metric selection matched to task type（extraction） | 形が正しいことと、値が正しいことは別。抽出の質は、人がラベルを付けた本番の標本で、欄ごとに値を比べて見る | document-pipeline | metrics | 抽出のパイプラインの画面は、スキーマに合った出力の割合を質の指標にしていて、いつもほぼ全部が合格。後ろの工程では、人が同じ欄を直し続けている。文書は多くの取引先から届き、書式がまちまち | **`h11` で作り直す（ユーザー。2026-12-27：公式資料の知識だけでは解けない）。** 根拠は S225（スキーマは、構造として正しいことだけを決める）、S72（値の決まった答えは exact match）、S224（全体の平均でなく、分けて報告する。人のラベルで確かめる）。**適合率・再現率の一般知識で決めない。** 誤りは、スキーマを厳しくする、文書ごとの合格の割合、LLM の判定役に読みやすさを見せる、など。6.1-003 の「スキーマの検証」と、問いを分ける |
| ccdvp-og-5.3-006 | evidence | symptom | single | 11 | metric selection matched to task type（retrieval-grounded） | groundedness は、答えなくなっても上がる | knowledge-assistant | eval-results | プロンプトの変更で groundedness は上がったが、聞き直しが増えた。答えのある一節が渡っているのに「見つからない」と返す | 5.1-005（一節が誤り）と分ける。検索は正しく働いていると書く |
| ccdvp-og-5.3-007 | mechanism | symptom | single | 4 | feedback loops、A/B testing | 同じ時に2つを変えたら、前と後を比べても、どちらの効き目か分からない。同じ期間に無作為に分けて、片方だけを替えて比べる | multi-tenant-service | metrics | 全テナントに、同じ週に新しいシステムプロンプトと新しい画面を出した。報告のボタンは、返事の横からメニューの中へ移った。悪い返事の報告が大きく減り、チームはプロンプトの手柄と見て、ほかの製品にも広げようとしている | **`h11` で作り直す（ユーザー。2026-12-27：公式資料の知識だけでは解けない）。** 状況は前の版を引きつぎ、正解を替える。根拠は S205（A/B テストは、ほかの要因をそろえ、実際の結果（タスクの完了など）を測る。利用者の評価は、まばらで、自分で選んだ人のもの）。正解は、新しい画面のまま、利用者を無作為に新旧のプロンプトへ分け、完了の割合を比べる手。言い直しの割合など、資料にない指標で決めない。ボタンが動いたことと報告が減ったことの関係は書かない。5.3-001・003・004 と分ける |

選ばなかった切り口：3・4・9・10（10 は 5.1-002 に近い）、6（2.3-009 に近い。予備）、12（3.2-004 と重なる）。

D5 の数の内訳（21問。`h5` で8問を割り当て直したあと）：型は symptom 12・tradeoff 5・direct 3・knowledge 1、形式は single 19・multi 2。形は evidence 13・mechanism 6・fit 2。「数値」は0、「ガイド外」は 5.1-007、5.2-005。

- 5.3-005 の状況は document-pipeline。5.1-006、5.2-001 と合わせて、分野で3問まで。

## D6 Cost and Latency Optimization at Scale（14問。2026-12-26）

時間も費用も、程度は言葉で書く。足し算や割り算で決まる形にしない。どのスパンがいちばん長いかを読むのはよい。

### 6.2（7問。`b61`）

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-6.2-001 | evidence | symptom | single | 予備（セッションごとのコンテナの起動） | latency profile against a latency target、time-to-first-token | 最初の1語までの時間には、最初の要求を送る前の準備も入る。推論とサンドボックスを切り離し、コンテナは、ツールが初めて要るときに作る | multi-tenant-service | architecture | 多くの顧客が使うエージェントの基盤。セッションごとにコンテナを作り、その中でエージェントのループとコードの実行の両方を動かす。最初の1語の目標を外していて、最初の要求が出るまでが長い。ほとんどのセッションは、コードを実行しない | **`h10` で作り直す（ユーザー。関門③の1回目：「CCDV-F っぽい」）。** 前の筋（`tool_result` の返し方）は使わない。規模、基盤の構成、性能の目標から、設計の直しを選ばせる。根拠は S218（"Many brains"）。誤りは、別の部分に効く手にする：キャッシュを前もって温める、effort を下げる、速いモデルにする、など（最初の要求のあとにしか効かない）。余分なコンテナを前もって動かしておく手は、効いてしまうので出さないか、事実1つで外す。1.2-008（コンテナが失われたときの復旧）と、症状と理解を分ける。計算させない |
| ccdvp-og-6.2-002 | evidence | symptom | single | 2 | parallel tool execution | 並列には2つの半分がある。Claude がまとめて頼むことと、アプリが同時に動かすこと | tool-agent | trace | 1つの応答に `tool_use` がいくつもあるのに、ツールのスパンはどれも重ならない | **`h6` で作り直す。`review/harder-samples.md` の見本 6.2-002 の英文をそのまま計画に起こす** |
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
| ccdvp-og-6.1-003 | fit | tradeoff | single | 3 | model routing and cascades across the Claude model family | 段を重ねるには、終わったあとの失敗が確かに分かること。振り分けるには、始める前に難しさが分かること | shared-gateway | eval-results | 共有のゲートウェイに、2つのアプリがある。修正は、小さいものも大きいものも似た報告から始まり、テストに合格したときだけ取り込む。要約は、受付で種類が付き、スキーマの検証のあとに人が一部を見る。小さいモデルの不合格の要約は、2つの種類に集まる | **`h10` で作り直す（ユーザー。関門③の1回目）。** カッパ係数など、統計の指標を使わない（公式資料では、採点役と人の一致にしか使っていない）。証拠は言葉で書く。根拠は S32（"Re-run failures at higher effort"：結果を確かめられる仕事は、軽い設定で始め、失敗だけをやり直す）と S200（"Routing"：分類を正しく行えるときに向く）。router と cascade の意味は書かない。規模や運用の条件（要求の量、待つ人がいるか、費用の目標）を、答えに効く事実として1つ入れてよい |
| ccdvp-og-6.1-004 | evidence | symptom | single | 4（向きを替えた） | model routing and cascades across the Claude model family | 段を重ねた構成の質は、次の段へ回すかを決める確認の質で決まる。見逃された誤りは、次の段に届かない | document-pipeline | eval-results | 小さいモデル → 確認 → 大きいモデルの順にしたら、費用は下がったが、最終の誤りが増えた。次の段へ回る割合は低く、回った分はほぼ全部正しい。確認が落とした結果は、ほとんどが本当に誤り | **`h6` で作り直す。** 指揮役の依頼で、advisor の使用量の筋（1.3-002 と同じ仕掛け）から替えた。証拠は用語で書く（escalation rate、確認の precision は高い、第2段の正解率）。確認の recall が低いことは書かず、推理させる。正解は、いくつかの確認を動かし、1つでも拒否したら次の段へ回すこと（過半数で回す手が誤り）。確認には、迷ったら拒否するよう、もう指示してある。いちばん選ばれそうな誤りは、第2段をもっと強いモデルにする・effort を上げる（回った分はもう正しい）、確認をもっと厳しくせずに precision を上げる、第1段の出力に確信度を付けて回す。6.1-003（どの仕事に cascade が合うか）と、動いている構成のどこが悪いかで分ける。根拠 S32・S224 とガイド |
| ccdvp-og-6.1-005 | mechanism | symptom | single | 6（向きを替えた） | cost modeling and forecasting | キャッシュは、使われる間は延び、間が空くと消える。同じ番の数でも、利用者の返事の間が長いと、履歴を書き直す費用になる | chat-assistant | cost-usage | 試用の会話から立てた予測が、本番で外れた。会話の長さ、番の数、1番あたりの出力は試用と同じ。試用では担当者が続けて打ち、本番の利用者は長く間を空けて返す | **`h6` で作り直す。** ガイド外（寿命が使うたびに延びること）。間が空くことは事実として書き、キャッシュが消えることは書かない。使用量は `cache_read_input_tokens` と `cache_creation_input_tokens` の割合が入れ替わったことを、名前で書く（それだけで答えにならないよう、問いは「予測に足す要因はどれか」）。誤りは、同時に開いている会話の数（いちばん選ばれそう）、最小の長さに届かない要求の割合、トークンの見積もりの API。6.2-008（遅さの原因）とは、予測に何を入れるかで分ける。計算させない |
| ccdvp-og-6.1-006 | evidence | direct | multi | 8、12 | cache diagnostics、fleet-level optimization using usage and cost data | 効く手は、増えているトークンの種類で決まる。診断の種類は、最初に食い違った所を指す | web-application | cost-usage | 毎回キャッシュを書き直していて、診断は `tools_changed` を返す（登録したツールは同じ）。答えは利用者が読むよりずっと長い | ガイド外（診断の種類の名前）。2つの事実に1つずつ手が対応する。3.1-004（診断の頼み方）と分ける。寿命を延ばす手と、出力の上限を下げる手を誤りに置く |
| ccdvp-og-6.1-007 | fit | tradeoff | single | 10（向きを替えた） | per-tenant budget enforcement | 上限は、それを分け合う全員を止める。テナントごとに止めるには、テナントが分かる所で、呼ぶ前に数える | multi-tenant-service | architecture | 1つのテナントが使い切ると、組織の支出の上限に当たり、全テナントが止まった。小さいテナントが多数ある | 使用量のレポートが遅れることは決め手にしない（3.2-007 と重なる）。順番の公平さ（2.2-005）の話にもしない。ワークスペースを分ける手は誤りに置くなら、退ける理由を1つ書く |

選ばなかった切り口：5（1.3-002 と重なる）、7・11（予備）、9（6.2-005 と同じ事実）。

D6 の数の内訳（14問。`h6` で5問を割り当て直したあと）：型は symptom 8・tradeoff 4・knowledge 1・direct 1、形式は single 13・multi 1。形は mechanism 6・evidence 5・fit 3。「数値」は0、「ガイド外」は 6.1-002・005・006、6.2-001・006・008。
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
| ccdvp-og-7.1-006 | control | symptom | single | 6 | approval gates、hook-based policy enforcement、deterministic enforcement for irreversible actions | `allowed_tools` は自動の承認で、承認済みの呼び出しは `canUseTool` に届かない | tool-agent | config | 削除は方針のサービスの判定が要るのに、サービスに問い合わせのない削除が見つかった | **難しさの作り直し（`h7`）。`review/harder-samples.md` の見本をそのまま計画に起こす。** ガイド外。はじめの話（判定が返らないときの扱い）は使わない。7.1-001（Managed Agents の `always_ask`）、7.1-003（フックの失敗）とは、決め手が「許可の判定の順番」である点で分ける |
| ccdvp-og-7.1-007 | mechanism | direct | single | 足した切り口（審査役に見せる記録） | false-positive/false-negative tuning | 呼び出しを審査するモデルに、エージェント自身の文を見せると、その言い訳に引きずられて見逃しが増える。見せるのは、利用者の発言と、呼び出しの中身 | tool-agent | eval-results | ツールの呼び出しの前に別のモデルが審査するが、頼まれていない操作を通す見逃し（false negative）が多い。見逃しの記録では、Claude の文が「利用者は先に承認している」と述べている | **難しさの作り直し（`h7`）。** ガイド外（S211 の "Why we strip assistant text and tool results"）。いちばん選ばれそうな誤りは「もっと文脈を渡す」（会話の全部、Claude の理由、ツールの結果）。しきい値、モデルを大きくする手も誤りの候補。ツールの呼び出しだけを見せる手は、利用者が頼んだものまで止める（S211）。値や率は書かない |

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
| ccdvp-og-7.2-007 | mechanism | direct | single | 3、10 | red-team exercise design、data exfiltration paths | 許可したホストへの通信は、そのホストでできることを全部許す。よその鍵で送られたデータも、ふつうの許された通信に見える | background-jobs | red-team | 目印の記録を仕込んだ演習を、`allowed_hosts` にないホストへの通信があったかで採点していて、全部「防いだ」になる。採点が見落とす成功を、どう見つけるか | **難しさの作り直し（`h7`）。** 攻撃の手順と文面は書かない。正解は「許したホストへの要求も、目印と、自分たちのものでない資格情報で調べる」。いちばん選ばれそうな誤りは「言い換えて何度も試す」（正しい原則だが、同じ採点では同じく「防いだ」になる）。返事を判定役に読ませる手（前の筋）は誤りの側。7.2-003（取得のツールが外への口になる）と分ける |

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
| ccdvp-og-8.1-002 | evidence | symptom | single | 4 | parallel agents on isolated worktrees、fleet-level failure modes | worktree が分けるのはファイルだけ。同じ機械のポート、データベース、キャッシュは分かれていない | coding-agents | fleet-telemetry | 多数のコーディングエージェントが、1台の大きな機械で、それぞれの worktree で動く。結合テストは、エージェントの数を増やすほど、でたらめに落ちる。落ちるテストは毎回違い、1つだけで動かすと通る。変更の間に、同じファイルを触ったものはない | **`h11` で作り直す（ユーザー。2026-12-27：システムを替えても正解が変わらず、細かい内容を聞いている）。** 根拠は worktree の資料（S133）と、並行の作業の記事。worktree の設定の名前で決めない。共通のサービスを使っていることは、構成の1文として書いてよいが、原因とは書かない。誤りは、ファイルの分担を厳しくする、テストをやり直す、ブランチのもとを新しくする、など。8.1-001・003 と分ける |
| ccdvp-og-8.1-003 | evidence | direct | multi | 2、9 | merge and conflict strategy | worktree が分けるのは編集だけ。同じ所の変更は合わせるときにぶつかり、ぶつからない変更どうしも、合わせると壊れることがある | coding-agents | fleet-telemetry | 多くのプルリクエストが同じ共有ファイルの衝突で捨てられ、衝突なしに入ったものも、本線のテストを壊す | 2つの症状に1つずつ手が対応する。どのエージェントも自分の worktree を持つこと、レビューは早く済むことを書く。入る速さはふつうの規模にする |
| ccdvp-og-8.1-004 | fit | tradeoff | single | 6 | parallel fan-out patterns | 同じ手順を多くの物にくり返すときは、計画をモデルの文脈でなくスクリプトに持たせる | coding-agents | fleet-telemetry | 1つのセッションが何百ものファイルに同じ変更を頼み、途中から抜けと重複が出る | どのファイルも同じ手順で、互いに頼らないと書く。数の上限では決めない |
| ccdvp-og-8.1-005 | mechanism | symptom | single | 8 | fleet telemetry、fleet-level failure modes | まとめて動かした結果の一覧には、失敗したエージェントの分も空の要素として入る。取り除くと、抜けが見えなくなる | coding-agents | fleet-telemetry | 多くのモジュールを調べるワークフローが completed で終わり、例外もないのに、報告にないモジュールがある | **難しさの作り直し（`h8`）。** 暗記でなく、証拠から推理できる形にする：スクリプトの短い抜粋（`parallel()` に1件ずつ渡し、`results.filter(Boolean)` のあとで報告を書く）と、「返った要素の数はモジュールの数と同じ、報告の件数は少ない」という記録を見せる。空の要素が失敗を表すことは、言葉で書かない。誤りの候補：`try`/`catch` で囲む（例外は出ていない）、止まったと見なすまでの時間を延ばす、completed 以外の終わりで知らせる |

数の内訳（5問）：形は evidence 2・mechanism 2・fit 1、型は symptom 2・direct 1・tradeoff 1・knowledge 1、複数選ぶ問題が1。状況は、この分野では `coding-agents` がほとんどになる（ガイドの分野が、開発の仕事のエージェントに限られるため）。

### 8.2（4問。`b82`）

切り口1・3・4・5・6・7・8・12は使わない（3・4は 5.2-007・5.2-002 と重なる。6は2と、12は1と近い。8は 10 と一緒の複数選ぶ問題の案だったが、複数選ぶ問題は 8.1 に置いた。7は ccarf-og-4.6-001・006、5は ccarf-og-4.1-003 と重なる。1は ccarp2612-og-7.3-002 と重なる）。公式サンプル2（2つを比べる判定役）に近づけない。「一致を測るまで任せない」だけを正解にしない。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-8.2-001 | mechanism | direct | single | 2 | AI code review introduced in shadow mode | 過去の不具合での試しでは、よい変更を止める誤りが見えない。効き目を持たせずに本番で動かして見る | coding-agents | rollout-plan | AI のレビュー役が過去の不具合のほとんどを見つけたので、すぐにマージを止める力を持たせる案が出ている | shadow mode の説明はしない。試しの集まりに何が入っているかは書く |
| ccdvp-og-8.2-002 | evidence | symptom | single | 11 | calibration against human review before merge gating | 決まりのよしあしは、その決まりを書くもとにしなかった不具合で測る | eval-pipeline | eval-results | AI のレビュー役が見逃すたびに決まりを足し、同じ過去の変更で測り直す。点は上がるのに、本番の見逃しは減らない | 過去の変更と、人が見つけた不具合の印で測っていると書く。決まりが、その見逃しに合わせて書かれたことは事実として書いてよいが、点が当てにならないとは書かない。切り口4は 5.2-002 と、3は 5.2-007 と重なるので使わない |
| ccdvp-og-8.2-003 | evidence | direct | single | 足した切り口（recall と noise の読み方） | calibration against human review before merge gating | recall が見るのは、分かっている不具合だけ。健全とされた変更での指摘が減ったとき、消えた指摘に本物の不具合があったかは、recall には出ない | eval-pipeline | eval-results | AI のレビュー役に決まりを足したら、健全な変更への指摘（noise）が大きく減り、分かっている不具合の recall は変わらなかった。すぐにマージを止める力を持たせる案が出ている | **難しさの作り直し（`h8`）。** Claude Approvals を使わない（指揮役の指示）。根拠は S142（"If noise drops … Some may have been real bugs"）。recall と noise は、測る相手（不具合を入れたと分かっている変更／健全とされた変更）だけを書き、読み方は書かない。誤りの候補：recall が保たれたので任せる、分かっている不具合をもっと足して測る、同じ評価をもう一度流す。8.2-001（本番の変更で見る）、8.2-002（決まりを、もとにした不具合で測る）、5.2 の問題と分ける。製品のコマンドの名前では決めない |
| ccdvp-og-8.2-004 | evidence | symptom | single | 予備（別のリポジトリのコードが要る不具合を、レビュー役が見逃す） | calibration against human review before merge gating | レビュー役が見つけられるのは、渡された文脈の中で見える不具合だけ。見逃しが、リポジトリの境目に集まるなら、直すのは決まりやモデルでなく、渡す文脈 | coding-agents | eval-results | サービスごとにリポジトリが分かれた大きなシステム。コーディングエージェントが多数の変更を出し、AI のレビュー役が、変更のあるリポジトリだけを読んで判定する。過去の変更での測り直しでは、1つのリポジトリの中の不具合はほとんど見つけるのに、障害になった見逃しは、変えたサービスを呼ぶ別のリポジトリのコードを見ないと分からないものに集まる | **`h10` で作り直す（2回目）。** 1回目の作り直し（`REVIEW.md` がどのブランチから読まれるか）は、システムに依存しない機能の知識で解ける「CCDV-F っぽい」問題だったので替える（`exam.md` の「7-2」）。根拠は S209（障害の報告。関係するリポジトリも文脈として渡すと、レビューが、人と自動のレビューを通りぬけた不具合を見つけた）。S209 の話（キャッシュ、思考、モデルの版の比べ）は写さない。誤りは、`allowed_tools` で読む許可を広げる、決まりを足す、サブエージェントに分ける。同じ文脈では見えないことで外れるようにする。原因を問題文に書かず、証拠の並びから推理させる。リポジトリが分かれている理由は書かない。Claude Approvals は使わない。8.2-001〜003 と重ねない |

数の内訳（4問）：形は mechanism 1・evidence 1・control 2、型は direct 2・symptom 1・tradeoff 1、複数選ぶ問題は0。

### 8.3（4問。`b83`）

切り口2・3・4・5・6・9・11・12は使わない（2・5は 8.1-005 と「終わりの状態は、仕事ができたことではない」で近い。6は7と、9は8と、11は10と近い。3・4・12は、この4問で説明の語句が足りている）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-8.3-001 | mechanism | direct | single | 1 | agents running toward goals | 目標を判定する役は、会話に出たものしか見ない | coding-agents | incident | 夜通しの実行が「達成」と判定されたが、記録には「テストは通った」という Claude の言葉だけで、CI は落ちる | ガイド外（目標の判定のしかた）。観察された事実として書く。フックでテストを動かす手も正しいので、選択肢に出さない |
| ccdvp-og-8.3-002 | mechanism | symptom | single | 4 | event-driven responders such as CI/CD incident first response | 外から渡した文は、命令でなく資料として届く。保存したプロンプトがそれを使えと言わなければ、エージェントは使わない | background-jobs | incident | 監視の仕組みが、警報の文を付けてクラウドの定時の仕事を API で始める。毎回始まるのに、警報に触れず、ふつうの健康診断だけをして終わる | **難しさの作り直し（`h8`）。** 根拠は S135。初出は "cloud scheduled task (formerly routine)"。暗記でなく、証拠から推理できる形にする：保存したプロンプトの文（警報に触れていない）と、記録に警報の文が `<routine-fire-payload>` の中にそのまま届いていることを見せる。それが信用しないデータの印であることは、言葉で説明しない。敵意のある文は使わない。誤りの候補：警報の文を命令の形で書く、JSON にして欄を分ける、ほかのきっかけに替える。はじめの話（人の承認）は使わない |
| ccdvp-og-8.3-003 | mechanism | knowledge | single | 7 | notification | 知らせの配達は、何度か失敗すると捨てられる。抜けは、状態を見に行かないと分からない | long-running-agent | incident | 呼び出しのサービスが止まっていた間に、終わったか答えが要るので止まった（idle の）セッションだけ、だれにも知らせが届かないまま | ガイド外（webhook の配達）。呼び出しのサービスは直っていると書く。配達の回数は書かない |
| ccdvp-og-8.3-004 | mechanism | direct | single | 8 | agents on schedules、checkpointing | 決まった時間の幅だけを見る仕事は、飛ばされた回の分を失う | background-jobs | incident | 前の24時間にマージされた変更を読んで、ドキュメントの更新を出す夜の仕事が何晩か飛ばされ、その間の変更は反映されないまま | 飛ばされた（途中で落ちたのではない）と書く。広い幅で重複を除く手は、選択肢に出さない。はじめの題材（課題に印を付ける）は、「印のない課題を読む」で済むので替えた。同じ操作のくり返し（1.2-003）にしない |

数の内訳（4問）：形は mechanism 3・control 1、型は direct 2・tradeoff 1・knowledge 1、複数選ぶ問題は0。

### 8.4（5問。`b84`）

切り口1・4・5・6・9・11・12は使わない（1は2と、4〜6は3と「方針が効いていない」で近い。9は8と近い。11は 7.2-006 と、12は 2.3-008 と近い）。

| 問題ID | 形 | 型 | 形式 | 切り口 | 問う用語 | 問う理解 | 状況 | 材料 | 題材（1行） | メモ |
|---|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-8.4-001 | control | direct | single | 2 | MCP allowlists | サーバーの名前は、使う人が付けるもの。何につながるかは示さない | mcp-service | config | 許可の一覧は組織が固定しているのに、未承認のサーバーが、承認ずみの名前で動いた | 一覧がすでに固定されていると書く。7.2-002（説明が変わる）と分ける |
| ccdvp-og-8.4-002 | mechanism | symptom | single | 3 | managed settings and policies | 管理設定の出どころは、1つだけが丸ごと使われる。初期の設定では合わさらない | coding-agents | config | 各端末のファイルで配った拒否の規則が、別のチームが管理画面でお知らせを1つ設定したあと、効かなくなった | ガイド外（出どころの優先順位）。拒否の規則で書く。1つの出どころがほかを隠すとは書かない。ccarp2612-og-7.1-001・002（組織の方針とリポジトリの設定）と分ける |
| ccdvp-og-8.4-003 | mechanism | symptom | single | 6 | gateway routing、managed settings and policies、telemetry | 接続先を変えると、設定の届き方も変わる。ほかの接続先を指定したセッションは、管理画面の設定を取りに行かない | shared-gateway | incident | 新しい LLM ゲートウェイの住所を、開発者がシェルで export した。Claude の呼び出しは動くのに、管理画面で有効にした利用の記録（OpenTelemetry）が、その人たちからだけ届かなくなった | **難しさの作り直し（`h8`）。** 根拠は S152・S151。暗記でなく、証拠から推理できる形にする：`/status` の `Setting sources` を、ほかの端末では `Enterprise managed settings (remote)` があり、この人たちの端末ではその行がない、と見せる。取りに行かないことは、言葉で書かない。誤りの候補：起動の前に取得を必ず待つ設定（管理画面から配るので、届かない人には効かない）、ゲートウェイの住所を管理画面の設定に入れる（同じ理由）、ゲートウェイで記録を取る権限を足す。正解は、端末に直接配る管理設定（MDM かファイル）に置く。8.4-002（管理画面の設定が、ファイルを使わせなくする）とは、症状を「記録が届かない」にして分ける。2.3-007（ヘッダーを通さない）にも近づけない |
| ccdvp-og-8.4-004 | mechanism | direct | single | 8 | telemetry | ツールの名前と引数は、求めないかぎり記録に入らない | coding-agents | config | 許可の一覧を作る前に、どの MCP サーバーが使われているかを見たいのに、どのイベントも同じ一般的な名前になる | ガイド外（記録の中身の設定）。その中身を持ってよい収集先だと書く。3.1 の問題（記録の設計）と分ける |
| ccdvp-og-8.4-005 | evidence | symptom | single | 10 | governance with a quality and safety bar for sharing prompts, Skills, and MCP servers | 1つだけで試して合格した Skill も、ほかの Skill の仕事を取ることがある | coding-agents | eval-results | 新しい共有の Skill を出してから、前からある Skill がほとんど使われず、その仕事に新しい Skill の出力が出る | 説明の文どうしが競うことは書かない |

数の内訳（5問）：形は control 2・mechanism 2・evidence 1、型は direct 3・symptom 2、複数選ぶ問題は0。D8 の18問では、形が mechanism 8・evidence 4・control 5・fit 1、型が direct 8・symptom 5・tradeoff 3・knowledge 2、複数選ぶ問題が1。
数の内訳（9問）：tradeoff 3・symptom 2・direct 4、fit 3・mechanism 2・evidence 4、複数選ぶ1。「ガイド外」なし。D4 の18問では direct 5・symptom 10・tradeoff 3、evidence 11・mechanism 4・fit 3、複数選ぶ2（目安は direct 5・symptom 9・tradeoff 4、evidence 11・mechanism 4・fit 3）。
D6 の数の内訳（14問）：型は symptom 7・tradeoff 4・direct 2・knowledge 1、形式は single 13・multi 1。形は mechanism 6・evidence 5・fit 3。「ガイド外」は 6.1-002・006、6.2-006・008 の4問。「数値」は0。`parallel.md` の目安より tradeoff が1つ少なく、symptom が1つ多い。

### 難しさの作り直しのあとの数（D7・D8。2026-12-26 夜）

`parallel.md` の「9」で、7.1-006・007、7.2-007（`h7`）と、8.1-005、8.2-003・004、8.3-002、8.4-003（`h8`）を、同じ問題ID で作り直した。上の表の8行は、作り直したあとのもの。**各スキルの「数の内訳」は、作り直す前の数。** 作り直しのあとの数は、`log-d7.md`・`log-d8.md` に書く。

- まとめ資料で使わないとした切り口のうち、7.1 の6、7.2 の3、8.3 の4、8.4 の6を、ここで使った。8.2-003・004 は、はじめに Claude Approvals（ガイドにない製品）のふるまいで割り当てたが、指揮役の指示で別の筋に替えた。承認が push のあとも残ることと、機械のアカウントが人の席を埋めることは、台帳ではその製品のページ（S145）にしか根拠がないため。
- どの問題も、公式ドキュメントの1文を覚えているかだけで決めない。見せた記録や設定から推理できるようにする。
- 7.1-006 の見本は、ccdvf2612-og-1.2-005（事前に許可した一覧から外し、承認のコールバックに届かせる）と、正解の手が近い。はじめの割り当てで外した理由と同じ。ユーザーが「ちょうどよい」とした見本なので、そのまま使い、`log-d7.md` に書いて知らせる。
