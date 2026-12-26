# Claude Certified Developer – Professional（`ccdv-p`）：作問方針の見直しの案（関門②）

- 状態：**案。ユーザーの承認待ち**（2026-12-26）。承認されるまで、`exam.md` や共通の手順書は変えない
- きっかけ：試作7問の作風の確認で、ユーザーから「全体的に、CCDV ではなく CCAR の問題になっている。試験ガイドに載っている用語を理解しているかを、問題を通じて問うのが基本」と指摘された。個々の問題への細かい指摘は、方針が決まるまで置いておく（原文は「5」）

## 1. 目指す問題

**試験ガイドのスキルの説明にある用語（技術や仕組み）を、理解していれば解けて、理解していなければ誤りを選んでしまう問題。**

| | 公式サンプル1（CCDV-P） | 試作の7問 |
|---|---|---|
| 決め手 | 停止の理由3つの違いと、それぞれの正しい扱い | 人手の件数、契約、期限、予備の容量の足し算 |
| 登場するもの | サービス、再試行、応答、トレース | 銀行の窓口、事務員、診療所の職員、加盟店 |
| 仕組みの説明 | しない（知っているものとする） | 問題文で説明している（"a cap reserves no capacity" など） |
| 選択肢 | 呼び出し方と受け方を変える手 | 仕事の割り振り、人への引き渡し、顧客の上限 |
| 長さ | 78〜82語。数字はほとんどない | 7問とも140語。数字が多い |

## 2. なぜ CCAR 寄りになったか（今の決まりのうち、原因と見るもの）

| 今の決まり | 起きたこと |
|---|---|
| `exam.md` の「7」：解くのに要る仕組みは、組織が調べた事実として問題文に書く | **いちばん大きい原因。** 問うはずの知識を問題文で教えるので、残るのは条件の読み取りと計算になる |
| `plan-loop.md` の「1」：半分以上を「覆す」にする。原則がそのまま正解になるスキルには、数字・期限・容量を組み合わせる | 正しい技術が外れる理由を、業務の事情（契約、人手、期限）で作ることになる。7問中6問がこの形 |
| `plan.md` の「1」「3」：現場の流れを先に考える。問題文を読まないと決められない問題にする | 用語でなく、業務の話から問題を作り始める |
| `exam.md` の「3」：現場（業種）× 材料 | 業種の話が必ず入り、長くなる |
| 現場の確認役：その業界の実務者として読む | 業務の事実を足す方向の指摘だけが出る。「CCDV らしいか」を見る役がいない |

## 3. 新しい方針

1. **用語から作る。** 1問ごとに、最初に「問う用語」（ガイドのスキルの説明の語句）と「問う理解」（1文）を決める。割り当て表に、この2つの欄を足す。スキルの説明にある用語を、全体でもれなく割り当てる。
2. **決め手は、Claude の処理と、その直前・直後の技術的なふるまいにする。** 要求、応答、停止の理由、エラー、再試行、トークン、キャッシュ、ツールの呼び出し、検索の段階、トレース、評価の値など。
   - 契約、人員、業務の締め切り、社内の手続きを決め手にしない。「人に回す」を正解にしない。
   - 例外は、ガイドの説明そのものが人の関わりを挙げるスキル（1.1、4.2、7.1、8.2、8.3 など）。そこでも、どの操作に承認をどう組み込むか、という実装の形で問う。
3. **問う仕組みを、問題文で説明しない。** 症状と構成だけを書く。書いてよいのは、プラットフォームや版で変わる事実だけ。
4. **正解も誤りも、開発者がコードか設定で行う手にする。** 誤りは「実在するが、別の仕組みに効く技術」を中心にする（例：順位の問題に、候補を増やす手）。
5. **「覆す」の割合の目標をなくす。** 用語を正しく理解して当てはめれば解ける、でよい。
6. **長さは60〜90語、上限100語。** 業種は、答えに関わらなければ書かない（"A web application calls Claude …" でよい）。
7. **型の配分を変える**：direct 55・symptom 75・tradeoff 40・knowledge 10（今は 45・65・60・10）。CCDV-F 2612（55・70・40・15）に近い。はじめの案の tradeoff 25 は減らしすぎなので取り消す（受験体験記では、選び分けの判断が中心だと書く人が多い。「3-1」）。tradeoff は、技術どうしの選び分け（agentic search と RAG、batch と realtime など）に使う。
   **数値を正解の根拠にしない（計算は0問）。** 程度は言葉で書く（"most"、"far more often"）。数値の読み取りで決める問題は、ガイドが量の分析を挙げるスキル（2.2、3.2、3.3、5.1〜5.3、6.1、6.2）だけで、180問中10問まで。その場合も、足し算や割り算はさせない。背景の数値も、なくて済むなら書かない。
8. **「CCDV らしさ」の確認を、計画の段階に足す。** 1つでも「いいえ」なら作り直す。
   - 問う用語が、そのスキルのガイドの説明にあるか。
   - その用語を理解していない人は、誤りのどれかを選びそうか。
   - 業種、人、契約の話をすべて消しても、同じ正解になるか。
   - 正解は、開発者がコードか設定で行うことか。

変えないこと：定義をそのまま聞く問題（"What is …?"）は作らない（サンプルも、症状から問う）。値、初期値、番号の暗記では決めない。根拠は公式資料だけ。正解を隠して解く確認と、資料との突き合わせ。

### 3-1. 数値が正解の根拠になる問題は、本番にどのくらいあるか（2026-12-26 に確かめたこと）

公式の試験ガイドのサンプル問題を、手元にある全版で数えた（27問）。

| 試験 | サンプル | 問題文に数値がある | 数値の読み取りが正解の根拠 | 計算が要る |
|---|---|---|---|---|
| CCDV-P v1.0 | 3 | 0 | 0 | 0 |
| CCDV-F v1.1（12/07 以降と、それ以前） | 6 | 1（10,000件の文書。規模を示すだけ） | 0 | 0 |
| CCAR-P v1.1（同じ） | 6 | 1（8,000トークン。同じ） | 0 | 0 |
| CCAR-F v1.1 | 12 | 5 | 1（85%は簡単な確認、15%は深い調査） | 0 |

- CCDV-P のサンプル2は、一致の低さと順番の偏りを「半分を少し超えるだけ」「人よりはるかに多く」と言葉で書く。
- 受験体験記9本（受験したと分かるのは8本）には、計算や数値の読み取りの話が1つもない。書かれていないだけなので、「ない」の証拠にはしない。
- 同じ体験記では、8人中5人ほどが、知識だけでなく「事例を読んで原因を切り分ける」「選び分ける」判断が中心だと書く。用語の理解だけを問うのでなく、**用語の理解を、場面での判断を通して問う**形にする。
- 自作の問題の、問題文1つあたりの数値の数（平均）：CCAR-F 2.6、CCDV-F 2612 2.5、CCAR-P 2612 7.1、CCDV-P の試作 5.6。
- 公開済みの3試験を、選択肢ごとの理由（`note`）で数えると、2つ以上の理由に数値が出る問題は、CCAR-F 6問（3%）、CCDV-F 2612 8問（4%）、**CCAR-P 2612 88問（49%）**。問題文に数値が5つ以上ある問題は、18%・18%・67%。CCAR-P 2612 は、公式サンプル（6問中、数値で決まるもの0）に比べて多すぎる疑いが強い。ただし、CCAR-P のスキルの説明には、費用や応答時間の上限の下で選ぶものがあり、数値がすべて不自然とは言えない。直すかは別の作業として決める。
- 分かること：計算で決まる問題は、公式サンプルでは CCDV にも CCAR にもない。数値の多さは、CCAR らしさというより、自作の決まり（「2」）から来ている。
- 分からないこと：本番での正確な割合（CCDV-P のサンプルは3問だけ）。

### 3-2. どの文書のどこを、どう変えるか

**A. この試験だけ**（`docs/ccdv-p/`。このブランチで直す）

| 文書 | 今の記載 | 変えたあと |
|---|---|---|
| `exam.md` の「1」 | 公式資料に薄い言葉（circuit breaker など）は、仕組みを問題文に書く | 仕組みは書かず、知っているものとする |
| `exam.md` の「3」 | 現場（業種）× 材料。最初の文で「だれが、どんなシステムを持つか」 | 用語から作る。業種は、答えに関わるときだけ書く |
| `exam.md` の「4」、`plan/targets.json` | 型 45・65・60・10 | 55・75・40・10 |
| `exam.md` の「5」、`exam.json` | 80〜120語、上限140語 | 60〜90語、上限100語 |
| `exam.md` の「7」 | 解くのに要る仕組みは、組織が調べた事実として問題文に書く。選択肢は、名前でなく効き目で書く | 問う仕組みは説明しない（書くのは、プラットフォームや版で変わる事実だけ）。選択肢は、用語と効き目の両方で書く |
| `exam.md` の「9」 | 人の承認の決まりだけ | 足す：決め手の範囲（技術のふるまい）、「人に回す」を正解にしない、数値の決まり、「覆す」の割合なし |
| `plan/allocation.md` | 現場、題材、「覆す」のメモ | 「問う用語」「問う理解」の欄を足し、「覆す」をやめる |
| `notes/ts/2.1〜2.4.md` の Question angles | 「ふつうの手と、それが外れる条件」 | 「問う用語、問う理解、取り違えやすい別の技術」。事実の部分は変えない |

**B. 共通**（`docs/authoring/`。`main` からの別のブランチで直し、ユーザーがマージ。★は共通の取り決めで、承認が要る）

| 文書 | 今の記載 | 変えたあと |
|---|---|---|
| `authoring-guide.md` の「5-1」★ | 測った数値を入れる（「ときどき」でなく「12%の実行で」） | 観察できる事実を入れる。数値で書くか言葉で書くかは `exam.md` に従う |
| `plan-loop.md` の「1」の4・5 | 数字・期限・容量を組み合わせる。半分以上を「覆す」 | `exam.md` で決めた試験だけで行う |
| `plan.md` の「1」の2、「3」 | 現場の流れを先に考える。「値で決まる」「計算が1段要る」形 | 何から作り始めるかと、使ってよい形を、`exam.md` で決める |
| `plan-examples.md` | 例1は、CCAR-P 2612 の公開済みの問題の計画（計算で決まる） | 用語から作った、計算のない例を足し、どの性格の試験の例かを書く |
| `notes.md` の「3」 | 切り口に、外れる条件（数字、上限、期限）を書く | `exam.md` の性格に合わせた列を書く |
| `checks.md` の ck33 | 数字・期限・容量を原則と組み合わせる形が効く | `exam.md` で「覆す」を使う試験だけの項目にする。「その試験らしいか」の項目を足す |
| 確認の用紙（`templates/review/plan-check.md`、`realism.md`） | その業界の実務者として読む | 読む立場を `exam.md` で決める（CCDV は、本番のサービスを作り運用する開発者） |

### 3-3. ひな形の考え方への影響（議論する）

今の考え方：進め方は全試験で共通、試験ごとの違いは `exam.md` に**値**（数、語数、型の割合）で書く。

今回分かったこと：試験ごとに違うのは値だけではなく、**問題の作り方**（何から作り始めるか、何で正解が決まるか）も違う。それが共通の側に書かれていたので、`exam.md` を正しく埋めても CCAR 寄りになった。流れ、レビューの役、和訳、ツールには、この問題は見当たらない。

| 案 | 中身 | 良い点 | 弱い点 |
|---|---|---|---|
| **1（推奨）** | ひな形は1つのまま、`exam.md` に「問題の性格」の節を足す（作り始めるもの、決め手の範囲、数値の扱い、「覆す」を使うか、業種の扱い、確認役の立場）。候補に「開発者系」「設計者系」の組を載せる。共通の手順書は、そこを見る | 違いが1か所に集まる。直しが小さい。次の CCDV・CCAR の改訂でも使える | 共通の手順書に「`exam.md` に従う」が増える |
| 2 | ひな形を、開発者系と設計者系の2組に分ける | 書く役が、関係のない決まりを読まずに済む | 共通の直しを2か所に入れることになり、ずれやすい |
| 3 | 試験ごとに、作り方の文書を丸ごと持つ | 自由に変えられる | 過去の3試験の形に戻り、良くした点が次に伝わらない |

どの案でも、次の2つを足すことを勧める。

- **工程0で、公式サンプルから「問題の性格」を読み取る表を作る**（決め手は何か、業種は要るか、数値は要るか、仕組みを説明しているか）。
- **関門①で、見本を3問ほど見せる。** 今回は、まとめ資料、計画、英文、レビュー、和訳を終えた関門②で初めて、方向の違いが分かった。

## 4. 見本（新しい方針で書いた5問）

仮の訳は Claude が付けた（問題のファイルには入れていない）。正解は、どれも最初の選択肢（アプリでは順番が変わる）。題材と用語は D2 と 6.2 から選んだ。

確かめたこと：正解を隠した Codex は、選択肢の順番を混ぜた用紙で5問とも正解し、ほかに成り立つ選択肢を挙げなかった。現場の確認役の不合格は1つ（検索の見本の「上位40件を渡すと精度が下がった」が信じにくい）で、その事実を外した。そのあと、ユーザーの指摘で5問の問題文と選択肢から数値をすべて消し、Codex に解き直させた（5問とも正解、確信度5）。数値がなくても正解は決まる。資料との突き合わせは、まだしていない。

### 見本1：circuit breaker（2.1）

- 問う理解：失敗が続くときは待たずにすぐ失敗させ、試しの呼び出しで復旧を見る仕組み。1回ごとの待ちを延ばす再試行とは、役目が違う
- 問題文 61語

A web application calls Claude synchronously, with a long timeout and several retries with exponential backoff. During a platform outage, almost every call timed out. Each request held a server thread until its last retry failed, no threads were left, and even pages that do not use Claude stopped responding. Which change best keeps the application responsive during such an outage?

- Put a circuit breaker around the Claude calls, so that after repeated failures new calls fail immediately, and a test call decides when to resume.
- Add random jitter and lengthen the backoff, so that retries from many threads do not reach the platform at the same moment.
- Raise the retry limit, so that more of the requests last until the platform has recovered.
- Switch the calls to streaming, so that users see the first part of each answer before the whole response is complete.

（仮の訳）ある Web アプリケーションは、Claude を同期的に呼び出しています。タイムアウトは長めで、指数バックオフで数回再試行します。プラットフォームの障害中、ほぼすべての呼び出しがタイムアウトしました。各リクエストは、最後の再試行が失敗するまでサーバーのスレッドを占有し、空きスレッドがなくなり、Claude を使わないページまで応答しなくなりました。このような障害の間も、アプリケーションの応答性を最もよく保てる変更はどれですか。

- Claude の呼び出しにサーキットブレーカーを設け、失敗が続いたら新しい呼び出しを即座に失敗させ、試しの呼び出しで再開の時期を判断する。
  - 正解。長い障害では、待たせずに失敗させて、スレッドを空ける。
- ランダムなジッターを加えてバックオフを長くし、多数のスレッドの再試行が同時にプラットフォームへ届かないようにする。
  - 1回の待ちがさらに延び、スレッドはもっと長く占有される。
- 再試行の上限を増やし、プラットフォームの復旧まで持ちこたえるリクエストを増やす。
  - 同じ。占有の時間が延びるだけ。
- 呼び出しをストリーミングに切り替え、応答全体が完成する前に、回答の最初の部分がユーザーに見えるようにする。
  - 障害中は応答が始まらないので、最初の部分も届かない。

### 見本2：cross-platform fallback と per-platform feature parity（2.1）

- 問う理解：同じモデルでも、プラットフォームごとに使える機能が違う。無効な要求のエラーは、待っても直らない
- 問題文 62語

A service calls Claude through one cloud platform and fails over to the same model on a second platform when the first is unavailable. During the last failover, chat requests succeeded, but every document-extraction request returned an invalid-request error, even after several retries with exponential backoff. The same extraction requests succeed on the first platform. Which change best makes the failover reliable?

- Compare the features each request type uses with those each platform supports, and give extraction requests a tested variant that the second platform accepts.
- Raise the retry limit and lengthen the backoff for extraction requests, so that they have more time to succeed while the second platform takes over the load.
- Fail over to a different Claude model on the second platform, since the current model there rejects requests that it accepts on the first platform.
- Send a small share of the chat traffic to the second platform at all times, so that it has enough capacity ready when a failover begins.

（仮の訳）あるサービスは、1つのクラウドプラットフォーム経由で Claude を呼び出し、そこが使えないときは、2つ目のプラットフォームの同じモデルに切り替えます。前回の切り替えでは、チャットのリクエストは成功しましたが、文書抽出のリクエストは、指数バックオフで数回再試行しても、すべて invalid-request エラーになりました。同じ抽出リクエストは、1つ目のプラットフォームでは成功します。切り替えの信頼性を最も高める変更はどれですか。

- リクエストの種類ごとに使う機能を、各プラットフォームが対応する機能と照らし合わせ、抽出リクエストには、2つ目のプラットフォームが受け付ける、テスト済みの別の形を用意する。
  - 正解。切り替え先が対応する機能に、要求の形を合わせておく。
- 抽出リクエストの再試行の上限を増やし、バックオフを長くして、2つ目のプラットフォームが負荷を引き継ぐ間に成功する時間を増やす。
  - 無効な要求は、何度送っても同じ結果になる。
- 2つ目のプラットフォームでは別の Claude モデルに切り替える。今のモデルは、1つ目では受け付けるリクエストを、そこでは拒否するため。
  - 原因はモデルでなく、プラットフォームが対応する機能の違い。
- チャットのトラフィックの一部を常に2つ目のプラットフォームへ送り、切り替えが始まるときに十分な容量を使えるようにする。
  - 容量の不足なら、チャットも失敗し、エラーの種類も違う。

### 見本3：queueing と backpressure（2.2）

- 問う理解：処理の上限が外部の rate limit にあるとき、働き手を増やしても進まない。同時に出す数を絞り、残りは待たせる
- 問題文 63語

A service puts document jobs in a queue. Each worker takes one job, calls Claude, and retries rate-limit errors with exponential backoff. When the queue grows, an autoscaler adds workers. At the daily peak, many more workers are running, but jobs finish no faster than before, and most calls return rate-limit errors. The queue empties every evening. Which change best handles the peak?

- Limit the number of calls in progress to what the rate limit can sustain, and let the remaining jobs wait in the queue.
- Raise the autoscaler's maximum number of workers, so that enough of them are running to finish the queue during the peak.
- Shorten the backoff between retries, so that workers use the available capacity as soon as the rate limit allows more calls.
- Give each worker its own queue, so that workers stop competing with one another for the same jobs during the peak.

（仮の訳）あるサービスは、文書のジョブをキューに入れます。各ワーカーはジョブを1つ取り出して Claude を呼び出し、レート制限エラーは指数バックオフで再試行します。キューが伸びると、オートスケーラーがワーカーを増やします。毎日のピーク時、動いているワーカーはずっと多いのに、ジョブの完了は前より速くならず、呼び出しの大半がレート制限エラーになります。キューは毎晩空になります。ピークに最もよく対処できる変更はどれですか。

- 同時に実行する呼び出しの数を、レート制限の範囲で続けられる数に抑え、残りのジョブはキューで待たせる。
  - 正解。詰まっているのは rate limit なので、入る量をそれに合わせる。
- オートスケーラーのワーカー数の上限を上げ、ピーク中にキューを処理し終えるだけのワーカーが動くようにする。
  - ワーカーを増やしても完了数は増えず、エラーだけが増えている。
- 再試行の間のバックオフを短くし、レート制限に余裕ができたらすぐに、ワーカーがその容量を使えるようにする。
  - 断られる呼び出しが、さらに増える。
- ワーカーごとに専用のキューを持たせ、ピーク中にワーカーどうしが同じジョブを取り合わないようにする。
  - 取り合いは起きていない。どのワーカーも同じ rate limit に当たる。

### 見本4：hybrid search と reranking、段階ごとの切り分け（2.4）

- 問う理解：最初の検索は候補を見つけ、reranker は候補を並べ直す。落ちている段階に効く手を選ぶ
- 問題文 71語

A documentation assistant uses hybrid search: it merges keyword and embedding results into a long list of candidates and, to keep prompts short, passes only the first few to Claude. In a test set, the correct passage is almost always among the candidates, but often too far down the list to be passed on. When it reaches Claude, the answer is almost always correct. Which change would most improve the answers?

- Add a reranker that scores all the candidates against the question, and pass the highest-scoring few to Claude.
- Retrieve a longer list of candidates, so that the correct passage is found for more of the questions.
- Add a short description of its source document to each chunk before indexing, so that searches can find chunks that lack context.
- Have Claude quote a supporting passage before it answers, so that each statement is based on the passages it received.

（仮の訳）あるドキュメント用アシスタントは、ハイブリッド検索を使います。キーワード検索と埋め込み検索の結果を統合して長い候補の一覧を作り、プロンプトを短く保つため、先頭の数件だけを Claude に渡します。テストセットでは、正しい文章はほぼ必ず候補に入っていますが、順位が低すぎて渡されないことがよくあります。正しい文章が Claude に届けば、回答はほぼ必ず正解です。回答を最も改善する変更はどれですか。

- すべての候補を質問と照らして採点するリランカーを加え、点数の高い数件を Claude に渡す。
  - 正解。候補には入っているので、並べ方を直す。
- 候補の一覧をもっと長くし、正しい文章が見つかる質問を増やす。
  - 候補には、もうほぼ必ず入っている。
- 索引を作る前に、各チャンクに元の文書の短い説明を加え、文脈の欠けたチャンクも検索で見つかるようにする。
  - 見つける段階の対策。落ちているのは、並べる段階。
- 回答の前に、根拠となる文章を Claude に引用させ、各記述が受け取った文章に基づくようにする。
  - 届いたときは、もう正しく答えている。

### 見本5：time-to-first-token と parallel tool execution（6.2）

- 問う理解：最初の1語までの待ちは、その前のモデルとの往復で決まる。独立した呼び出しは、1回にまとめられる
- 問題文 67語

A support assistant uses three read-only tools to look up a customer's order, delivery status, and warranty before it answers. Answers are streamed, but users wait a long time for the first word. Traces show that Claude requests one tool, receives the result, and only then requests the next. No lookup needs another's result, and each one returns almost instantly. Which change would most reduce this wait?

- Have Claude request all three lookups in one turn, run them in parallel, and return the results together.
- Store recent lookup results in the application, so that repeated lookups for the same customer return faster.
- Set a lower limit on the length of each answer, so that Claude finishes generating it sooner.
- Send the streamed text to the page in smaller pieces, so that each word appears as soon as possible.

（仮の訳）あるサポート用アシスタントは、回答の前に、読み取り専用の3つのツールで、顧客の注文、配送状況、保証を調べます。回答はストリーミングされますが、ユーザーは最初の1語まで長く待ちます。トレースを見ると、Claude はツールを1つ要求し、結果を受け取ってから、次のツールを要求しています。どの照会も、ほかの照会の結果を必要とせず、それぞれほぼ一瞬で返ります。この待ち時間を最も短くする変更はどれですか。

- Claude に3つの照会を1回のターンで要求させ、並列に実行して、結果をまとめて返す。
  - 正解。時間を使っているのはモデルとの往復なので、その回数を減らす。
- 最近の照会の結果をアプリケーションに保存し、同じ顧客についての2回目以降の照会を速く返す。
  - 照会はほぼ一瞬で返るので、待ちの原因ではない。
- 各回答の長さの上限を下げ、Claude が回答を生成し終えるまでの時間を短くする。
  - 縮むのは最初の1語より後の時間。
- ストリーミングするテキストをより細かく分けてページに送り、各単語ができるだけ早く表示されるようにする。
  - 最初の1語が作られる前の待ちには効かない。

## 5. ユーザーの指摘（原文）

- 根本的に作問の方法を見直す必要があります。とにかく、全体的にCCDVではなくCCARの問題になってしまっています。CCDVの問題は、基本的に、試験ガイドに載っている用語を理解してるかを問題を通じて問うのが基本であるはずです。
- CCDVには、何件・何パーセントのような、数値計算が正解の根拠になる問題も少ないような気がします。しかし、見本にはその傾向があるように見えます。
- 問題の確認結果の細かい指摘はいったん置いておいてください。まず、CCDVっぽい問題を作成する、という点にフォーカスしてください。ここが最重要です

問題ごと（あとで扱う）：

- 2.1-002：指摘あり。「most were refusals」だけだと、技術用語としてのrefusalなのかが分かりにくい。感染症の質問が多発することでrefusalが起こる理由がよくわからない。職員を待たせないためにサーキットブレーカーが設置されている理由もよくわからない（下書きが5分遅れる段階で止めるのはやりすぎ）。CCDVはAI自身の処理や、その直前直後の呼び出し方・受け方にフォーカスした問題を作るべき。回答が「人間に回す」になっている点に違和感。
- 2.1-001：指摘あり。CCARっぽい。運用を含めたシステム全体の構成の仕方を問う問題になっている。合格は与えられるレベルだが、違和感は残る。
- 2.2-002：指摘あり。「既存の20社それぞれの上限を50,000に下げる」は、普通に考えて認められない。
- 2.4-001：指摘あり。CCARっぽい。CCDVの問題に見えない。
- 2.1-003、2.2-001、2.4-002：問題なし。

## 6. 承認されたあとの順番

1. `exam.md`・`exam.json`・`plan/targets.json` を直す（この試験のブランチ）。
2. 共通の手順書は、「覆す」の割合や現場の決まりを `exam.md` で変えられるようにする所だけを、`main` からの別のブランチで直す（ユーザーがマージ）。
3. D2 の割り当て表を、用語から作り直す。まとめ資料は、事実の部分をそのまま使い、Question angles だけを直す。
4. 試作の7問を新しい方針で作り直し、もう一度、作風を確かめてもらう。それまで量産に進まない。
