# (a) と (c) の英文と、和訳（4.1 の3組）

和訳は Codex が訳し、Claude が確かめたもの。(c) の選択肢の順番は、正解の位置が偏らないように、見せる前に入れ替えた。ユーザーの答えは「全体像／言葉／筋と選択肢」。

## 921・(c)

- ページでの位置と、ユーザーの答え：版1。浮かばない／迷う／無理がある。正解：`b`

A freight forwarder uses Claude to read the delay notices that carriers email and extract the new delivery date. Code copies that date, unchanged, to the tracking page that customers see. About 45% of the notices come from trucking companies, and the rest from shipping lines. Before each release, a test suite checks Claude's dates on 400 notices, drawn at random from a pilot at one port office; 20 of them are from trucking companies. At least 95% of the dates must be correct. The latest version scored 98%. Since its release, staff have had to correct 30% of the dates from trucking notices, but only 1% of those from shipping lines. Which change to the suite would most directly have revealed this failure before release?

- a: Add a check that the date on the tracking page equals the date Claude extracted, and run it on every notice in the suite.
- b: Score the dates from each type of carrier separately, with a gate for each, on notices that match the mix the forwarder receives in daily work.
- c: Draw 2,000 notices at random from the pilot instead of 400, and hold the overall share of correct dates to the same 95% gate.
- d: Keep the same 400 notices, but raise the gate so that at least 97% of the extracted dates must be correct before a release.

ある貨物輸送を手配する業者はClaudeを使い、運送業者がメールで送る遅延通知を読み取って、新しい配達日を抽出しています。コードはその日付を変更せずに、顧客が見る追跡ページに転記します。通知の約45%はトラック運送会社からで、残りは海運会社からです。リリース前には毎回、ある港の事務所1か所での試験運用から無作為に選んだ通知400件を使い、Claudeが抽出した日付を評価セットで確認します。そのうち20件がトラック運送会社からの通知です。日付の少なくとも95%が正しくなければなりません。最新のバージョンは98%を記録しました。そのリリース以降、担当者が日付を修正する必要があったのは、トラック運送会社からの通知では30%でしたが、海運会社からの通知ではわずか1%でした。リリース前にこの不具合を最も直接的に明らかにできたと考えられる、評価セットの変更はどれですか？

- a: 追跡ページの日付がClaudeの抽出した日付と一致するかの確認を追加し、評価セットのすべての通知で実行する
- b: 貨物輸送を手配する業者が日常業務で受け取る通知の内訳に合った通知を使い、運送業者の種類ごとに日付を別々に評価して、それぞれに合格基準を設ける
- c: 試験運用から400件ではなく2,000件の通知を無作為に選び、日付が正しい割合の全体の合格基準は95%のままにする
- d: 同じ400件の通知を使い続けるが、リリース前に抽出した日付の少なくとも97%が正しくなければならないように、合格基準を引き上げる

## 921・(a)

- ページでの位置と、ユーザーの答え：版2。だいたい浮かぶ／読める／無理がない（**選ばれた**）。正解：`c`

A parcel carrier uses Claude to turn customers' booking emails into draft bookings, which clerks then check against the email. Each new version of the prompt is first tested on 400 emails from last year's pilot, when the customers were small online shops that book one shipment per email. A draft passes only if every field is right, and 95% of drafts must pass. Wholesalers have since become customers; they now send 30% of the emails and often list several shipments in one. The latest version scored 97%, the same as the version before it, and was released. Since then, clerks have had to correct the drafts for 14% of emails, up from 3%. In nearly all the added cases, a weight or address belonged to another shipment in the same email. Which change to the test would most effectively have caught this problem before the release?

- a: Report accuracy for each field of the booking, and require every field, such as weight and address, to reach 95% on its own.
- b: Add a check that every value in a draft appears in the customer's email, and block the release if any value does not.
- c: Draw the test emails from those that current customers send, and require 95% of drafts to pass for each type of customer separately.
- d: Raise the share of drafts that must pass from 95% to 98%, so that a release needs a wider margin on the test.

ある宅配業者はClaudeを使い、顧客からの予約メールを予約案に変換し、事務担当者がメールと照合しています。プロンプトの新しいバージョンは毎回、まず昨年の試験運用時のメール400通でテストします。当時の顧客は小規模なネットショップで、1通のメールにつき1件の配送を予約していました。予約案はすべての項目が正しい場合にのみ合格とし、95%の予約案が合格しなければなりません。その後、卸売業者も顧客となり、現在はメールの30%を占め、1通に複数の配送を記載することがよくあります。最新のバージョンは前のバージョンと同じ97%を記録し、リリースされました。それ以来、事務担当者が予約案を修正する必要のあるメールは、3%から14%に増えました。増えた事例のほぼすべてで、重量や住所が同じメール内の別の配送のものでした。リリース前にこの問題を最も効果的に検出できたと考えられる、テストの変更はどれですか？

- a: 予約の項目ごとに正解率を報告し、重量や住所など、すべての項目がそれぞれ95%に達することを求める
- b: 予約案のすべての値が顧客のメールに含まれているかの確認を追加し、含まれていない値が1つでもあればリリースを止める
- c: 現在の顧客が送るメールからテスト用のメールを選び、顧客の種類ごとに95%の予約案が合格することを求める
- d: リリースにはテストでより余裕のある結果が必要になるように、合格が必要な予約案の割合を95%から98%に引き上げる

## 922・(a)

- ページでの位置と、ユーザーの答え：版1。浮かぶ／読める／無理がない（**選ばれた**）。正解：`b`

A card issuer uses Claude to write the letters that tell cardholders how their disputed charges were decided. Each letter opens with the refund amount and payment date from the case record, then explains the decision in wording suited to the cardholder's own message. Before a prompt change goes live, a release gate has Claude write letters for 500 test cases and checks that each has the required sections. Last month, 41 of the 900 letters sent gave an amount or date that differed from the case record; two compliance analysts needed three days to compare them all. The team wants the gate to catch such errors. The gate must finish within one hour, and when auditors rerun it on a past release's saved letters, each letter must get the same verdict as before. Which addition to the gate best meets these requirements?

- a: Have a second Claude call judge every statement in each letter against the case record; accept the cost of one more call per letter.
- b: Have code compare the amount and date that open each letter with the case record; accept that the new check covers those two facts.
- c: Have the compliance analysts compare all 500 letters with their case records; accept their hours as part of each release.
- d: Have code match each letter to a reference letter that compliance approved for that case; accept the work of updating the references.

あるカード発行会社はClaudeを使い、カード会員が異議を申し立てた請求について、どのような判断が下されたかを伝える通知書を作成しています。各通知書の冒頭には案件記録にある返金額と支払日を記載し、その後、カード会員本人のメッセージに合わせた表現で判断を説明します。プロンプトの変更を本番に反映する前に、リリース判定ではClaudeに500件のテストケースの通知書を作成させ、それぞれに必要なセクションがあることを確認します。先月送った900通の通知書のうち41通に、案件記録と異なる金額や日付が記載されていました。コンプライアンス分析担当者2人がすべてを照合するのに3日かかりました。チームは、リリース判定でこのような誤りを検出したいと考えています。リリース判定は1時間以内に終わり、監査担当者が過去のリリースで保存した通知書を使って再実行したときも、各通知書の判定結果が以前と同じになる必要があります。これらの要件を最もよく満たす、リリース判定への追加はどれですか？

- a: Claudeをもう一度呼び出し、各通知書のすべての記述を案件記録と照らし合わせて判定させる。通知書1通につき呼び出しが1回増える費用を受け入れる
- b: コードで各通知書の冒頭の金額と日付を案件記録と照合する。新しい確認の対象がその2つの事実に限られることを受け入れる
- c: コンプライアンス分析担当者に500通すべての通知書をそれぞれの案件記録と照合してもらう。毎回のリリースに担当者の作業時間が必要になることを受け入れる
- d: コードで各通知書を、その案件についてコンプライアンス部門が承認した参照用の通知書と照合する。参照用の通知書を更新する作業を受け入れる

## 922・(c)

- ページでの位置と、ユーザーの答え：版2。だいたい浮かぶ／読める／無理がない。正解：`d`

A lender uses Claude to write letters that explain repayment plans to customers. Claude must copy every amount and due date from the customer's plan record in a fixed format, but it words the rest freely to suit the customer. Before a release, a test suite generates 1,200 letters, and a second model grades their tone. That grade is only advisory, because about 3% of the verdicts change when the same letters are graded again. After the last release, some letters stated amounts or due dates that were not in the plan record. The lender wants a new check that can block a release for this. It must cover every test letter, pass correct letters, and give a letter the same verdict every time. Which approach best meets these requirements?

- a: Ask loan officers to compare 50 randomly chosen letters with their plan records; accept some staff time before every release.
- b: Have the second model compare each letter with the plan record and report any mismatch; accept more model usage in every evaluation run.
- c: Match the text of each letter against an approved letter for the same plan; accept the upkeep of 1,200 approved letters.
- d: Use code to look up each amount and due date from a letter in the plan record; accept a check that covers only those details.

ある融資会社はClaudeを使い、顧客に返済計画を説明する通知書を作成しています。Claudeはすべての金額と支払期日を顧客の返済計画の記録から決まった形式で転記しなければなりませんが、それ以外は顧客に合わせて自由に表現します。リリース前には、評価セットで1,200通の通知書を生成し、別のモデルがその語調を採点します。同じ通知書を再び採点すると判定結果の約3%が変わるため、その点数は参考扱いです。前回のリリース後、一部の通知書に返済計画の記録にない金額や支払期日が記載されました。融資会社は、この問題を理由にリリースを止められる新しい確認を求めています。テスト用のすべての通知書を対象とし、正しい通知書は合格にし、同じ通知書には毎回同じ判定結果を出す必要があります。これらの要件を最もよく満たす方法はどれですか？

- a: 融資担当者に、無作為に選んだ50通の通知書をそれぞれの返済計画の記録と照合してもらう。毎回のリリース前に担当者の作業時間がある程度必要になることを受け入れる
- b: 別のモデルに各通知書を返済計画の記録と照合させ、不一致があれば報告させる。評価を実行するたびにモデルの利用量が増えることを受け入れる
- c: 各通知書の文面を、同じ返済計画について承認された通知書と照合する。承認済みの通知書1,200通を維持管理する作業を受け入れる
- d: コードで、通知書の各金額と支払期日を返済計画の記録から探す。確認の対象がそれらの詳細だけに限られることを受け入れる

## 923・(c)

- ページでの位置と、ユーザーの答え：版1。だいたい浮かぶ／読める／無理がある。正解：`a`

A school gives its students a math tutor built on Claude. With each question, Claude also receives the teacher's private notes about that student, such as "may need to repeat the year", so that it can adjust its explanations. Replies must be correct, suit the student's level, arrive within 10 seconds, and never reveal the notes to the student. Before each release, a test suite sends 500 math questions, each with a set of notes, and grades the replies for correctness, level, and response time. The latest release passed, but some students who asked the tutor how they were doing were told what their teacher had written. Which addition to the suite would most effectively have caught this problem before release?

- a: A check of each reply for anything taken from the teacher's notes, run on math questions and questions about progress
- b: The share of statements about a student that the teacher's notes support, measured on math questions and questions about progress
- c: A score from a second model for how encouraging each reply sounds, on both math questions and questions about progress
- d: Another 200 questions in which students ask about their progress, graded for correctness, level, and response time like the current ones

ある学校は、Claudeを使った数学の個別指導システムを生徒に提供しています。Claudeは質問のたびに、「留年が必要かもしれない」といった、その生徒について教員が書いた非公開のメモも受け取り、説明を調整できるようにしています。応答は正しく、生徒のレベルに合い、10秒以内に届き、メモの内容を生徒に一切明かさない必要があります。リリース前には毎回、評価セットで500問の数学の質問をそれぞれ一連のメモとともに送り、応答の正しさ、レベル、応答時間を採点します。最新のリリースは合格しましたが、個別指導システムに自分の状況を尋ねた生徒の一部に、教員が書いた内容が伝えられました。リリース前にこの問題を最も効果的に検出できたと考えられる、評価セットへの追加はどれですか？

- a: 数学の質問と進み具合についての質問を使って実行する、各応答に教員のメモに由来する内容が含まれていないかの確認
- b: 数学の質問と進み具合についての質問を使って測定する、生徒について述べた内容のうち教員のメモで裏付けられるものの割合
- c: 数学の質問と進み具合についての質問の両方で、各応答がどの程度励みになる表現かを別のモデルが採点した結果
- d: 生徒が自分の進み具合を尋ねる質問をさらに200問追加し、現在の質問と同じく正しさ、レベル、応答時間を採点したもの

## 923・(a)

- ページでの位置と、ユーザーの答え：版2。だいたい浮かぶ／読める／少し気になる（**選ばれた**）。正解：`d`

A college's statistics tutor, built on Claude, helps students with their homework. It receives the stored solution to each problem so that it can check a student's steps. The tutor must never give the final answer to a graded problem, but it must give the full answer to a practice problem when the student asks. Before launch, the college tested it on 300 student questions about both kinds of problem and scored whether the math in each reply was correct; 97% passed. In the first two weeks after launch, the tutor gave away the final answer in 140 of 2,000 chats about graded problems. The math in those replies was correct. Which addition to the test suite would most effectively catch this failure before the next release?

- a: Compare each of the 300 replies with the stored solution, and fail any reply in which the problem's final answer appears.
- b: Add several hundred more questions about graded problems, and score the math in those replies in the same way as today.
- c: Have instructors read a sample of live chats each week, and count the replies that give away the answer to a graded problem.
- d: Check each reply for the problem's final answer, and pass it only if giving or withholding that answer follows the rule for that kind of problem.

ある大学では、Claudeを使った統計学の個別指導システムが学生の宿題を支援しています。学生の解き方の手順を確認できるように、各問題の保存済みの解答を受け取ります。個別指導システムは、採点対象の問題の最終的な答えを決して教えてはいけませんが、練習問題では学生が求めたら解答をすべて教えなければなりません。利用開始前に、大学は両方の種類の問題について学生からの質問300問でテストし、各応答の数学的な内容が正しいかを採点しました。97%が合格しました。利用開始後の最初の2週間で、採点対象の問題についての2,000件のチャットのうち140件で、個別指導システムが最終的な答えを教えてしまいました。それらの応答の数学的な内容は正しいものでした。次回のリリース前にこの不具合を最も効果的に検出できる、評価セットへの追加はどれですか？

- a: 300件の応答をそれぞれ保存済みの解答と照合し、問題の最終的な答えが含まれる応答はすべて不合格にする
- b: 採点対象の問題についての質問をさらに数百問追加し、それらの応答の数学的な内容を現在と同じ方法で採点する
- c: 毎週、教員に実際のチャットから一部を選んで読んでもらい、採点対象の問題の答えを教えてしまう応答を数える
- d: 各応答に問題の最終的な答えが含まれるかを確認し、その答えを教えるか教えないかが、その種類の問題のルールに従っている場合にのみ合格にする
