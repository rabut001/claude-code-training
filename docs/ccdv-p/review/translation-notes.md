# Claude Certified Developer – Professional（`ccdv-p`）：和訳の申し送り

書くのは Claude。訳す役（Codex）と、和訳の確認役が読む。どの試験でも効く決まりは、ここに書かず `docs/translation-guide.md` に上げる。

## 1. この試験の特徴

- 選択肢には「やり方, so that ねらい」と「やり方; accept 代償」の2つの形がある。後の形は `docs/translation-guide.md` の「2-3」のとおり、文を切って訳す（「2-3」は `exam.md` に形がある試験だけの決まりだが、この試験でも使う）。
- *limit*（レート制限の枠）と *cap*（1つずつに設定する上限）が同じ問題に出るときは、「制限」と「上限」に分ける。
- *refusal*（Claude が答えを断る）は「拒否」。*reject*（レート制限で受け付けない）は「受け付けない」「受け付けられない」とし、「拒否」にしない。
- *job*：動かす処理なら「ジョブ」、人やサービスの受け持ちなら「仕事」。整備や修理の *job* は「作業」。
- 問いの文（*Which change would most effectively …?*）は、比べる基準（最も効果的に、最も適切に）を落とさない。
- 程度の言葉（*most*、*almost always*、*far below*、*very far down*）は、正解を決める事実になる。強さを変えずに訳す（*most* を「多く」、*almost always* を「よく」にしない）。
- **`recall@k` の形（recall@10、recall@150 など）は訳さず、「Recall@k」「Recall@10」と書く**（ユーザー。2026-12-27）。単独の *recall* は「再現率」のまま。
- *precision*、*recall*、*groundedness*、*false-positive rate*、*kappa* などの指標の名前は、`docs/glossary.md` の訳語にそろえ、意味の説明を足さない（読み方を問う問題が多い）。
- API の欄や値の名前（`usage.iterations`、`is_error` など）は原文のまま。その欄が何を表すかを、訳で補わない。
- 用語が日本語だけで通じるときは、カタカナか漢字の訳語だけにする。問題文で仕組みの説明を足さない（問うている知識を教えることになる）。

## 2. 問題ごとの訳し方

| 問題ID | 英語 | 訳し方 | 決めた人・日付 |
|---|---|---|---|
| ccdvp-og-2.1-001 | fails over / failover / invalid-request error / tested variant | 「切り替える」／「フェイルオーバー」／「無効なリクエストのエラー（invalid-request エラー）」のように、エラーの種類だと分かる形／「テスト済みの別の形のリクエスト」。c の「対応する機能」は、プラットフォームが対応する機能 | Claude・2026-12-26 |
| ccdvp-og-2.1-002 | held a server thread / responsive / test call | 「サーバーのスレッドを占有した」／応答し続けられること／「試しの呼び出し」（ソフトウェアのテストと読ませない） | Claude・2026-12-26 |
| ccdvp-og-2.1-003 | whose results no user waits for / share one limit / so far used only during outages / quota | 結果を待っているユーザーはいない／「1つの制限を共有している」／今まで障害のときに使っていただけ、という事実（「障害時専用」という決まりに読ませない）／「割り当て量」。*limit* は「制限」 | Claude・2026-12-26 |
| ccdvp-og-2.2-001 | binding limit / maximum output set per call / standard sections / *output* のヒント | 「実際に制約になっている制限」／「1回の呼び出しに設定した最大出力」（*limit* の「制限」と混ぜない）／「定型の節」／*Which change relieves …* は、どの制限かを訳で言わない（「出力の制限」と補わない） | Claude・2026-12-26 |
| ccdvp-og-2.2-002 | worker / calls in progress / sustain | 「ワーカー」／「同時に実行中の呼び出し」／レート制限の範囲で続けられる数 | Claude・2026-12-26 |
| ccdvp-og-2.4-002 | mentions / the others / unrelated to the delay / which mention matters varies by case / payout | 「（ID を）挙げている」／最初の記録のほかの全部（バッチの記録も含む）／「遅れと関係のない」／どの出来事が手がかりになるかは、案件によって違う／「入金」 | Claude・2026-12-26 |
| ccdvp-og-5.1-004 | judge model / full suite / release / skip | 「採点役のモデル」／「スイート全体」／リリース／評価を「飛ばす」 | Claude・2026-12-26 |
| ccdvp-og-7.1-001 | payout / draft records / pauses for approval / approver | 「支払い」（2.4-002 の「入金」とは向きが違う）／「下書きの記録」／承認のために「一時停止する」／「承認者」。`auto` が人の承認でないことは、訳で言わない | Claude・2026-12-26 |
| ccdvp-og-7.1-002 | placeholder / trace store / masking / lookup | 「プレースホルダー」／「トレースの保存先」／「マスキング」／「顧客検索ツール」。フックが動く順番（ツール呼び出しの前・後）を取り違えない | Claude・2026-12-26 |
| ccdvp-og-1.1-004 | session's agent / subagent / thread / trouble / frees no place | 「セッションのエージェント」と「サブエージェント」を区別する／「スレッド」（サブエージェントのスレッド）／新しく起動することを「断られる」（*refusal* の「拒否」にしない）／枠が空かない | Claude・2026-12-27 |
| ccdvp-og-2.3-006 | image block / left out / on the second | 「`image` ブロック」／画像が「省かれた」。2つ目のプラットフォームではエラーになっていない、という事実を落とさない | Claude・2026-12-27 |
| ccdvp-og-2.4-001 | source chunks / labeled / list is cut to five / misses the point | 「根拠となるチャンク」／正解のラベル付きの質問／5件に「絞り込む」前に／（答えが）要点を外している | Claude・2026-12-27 |
| ccdvp-og-2.4-003 | no manual answers / hold back / rank fusion | どのマニュアルにも答えがない質問／答えを「出さずに保留する」／「順位の統合（rank fusion）」 | Claude・2026-12-27 |
| ccdvp-og-2.4-006 | while they wait / spread over several / consider first / cached prefix / retrieval step | 答えが出るまで従業員が待っている（すぐ返す必要がある）／根拠のチャンクが複数の章に散らばっている／「最初に検討すべき」変更（*most effective* ではない）／「キャッシュされるプレフィックス」／検索のステップ。recall@10 は「Recall@10」 | Claude・2026-12-27（作り直した版） |
| ccdvp-og-3.2-001 | indicator / good / worked around / turn limit | 「指標」（SLI のこと）／良好な実行として数える／失敗を「回避して」最後まで進めた／「ターン数の上限」 | Claude・2026-12-27 |
| ccdvp-og-3.2-005 | stop reason / decline / over the same weeks | 「停止理由」／*decline* は、Claude が答えを断る意味で「拒否する」（`refusal` と同じことだと分かる形）。*overload* の失敗と混ぜない／「先週」などと補わない | Claude・2026-12-27 |
| ccdvp-og-3.3-007 | request span / attempt / outcome / delivered twice | 「リクエストのスパン」／1回の「試行」／最終的な「結果」（*result* と区別が要る所は「最終的な成否」）／同じスパンが2回「届いた」 | Claude・2026-12-27 |
| ccdvp-og-4.1-003 | agent loop / origin / lookup / pass on | 「エージェントループ」（アプリケーション自身のもの）／誤った答えの「原因となっている箇所」／「照会」／失敗も（Claude に）「伝える」 | Claude・2026-12-27 |
| ccdvp-og-4.2-004 | thinking / prune / effort level / lacks one block | `thinking` は「思考」、コードの形は原文のまま／古い思考を「取り除く」／「effort のレベル」／直前のリクエストにあった `thinking` ブロックが1つない、という事実を弱めない | Claude・2026-12-27 |
| ccdvp-og-4.2-005 | parcel carrier / toolset entry / most releases / nobody asked for / contain / pin | 「配送会社」／ツールセットの「エントリー」／「ほとんどのリリースで」（強さを変えない。正解を決める事実）／だれも頼んでいないテキストメッセージ（配達が存在しない、と読ませない）／インシデントを「食い止める」／ツールの一覧を「固定する」 | Claude・2026-12-27（作り直した版） |
| ccdvp-og-4.2-006 | build / custom Skill / leads to / still | 「ビルド」／「カスタム Skill」／ID が今も指している先／選択肢 a・b・d の *still* の「今も・まだ」を落とさない（c には *still* がない） | Claude・2026-12-27 |
| ccdvp-og-5.1-006 | paired per-report differences / gain / excludes zero / chance | 「レポートごとに対応づけた差」／「改善」／信頼区間が「0を含まない」／「偶然」 | Claude・2026-12-27 |
| ccdvp-og-5.3-002 | picks random chats / reply / standard error / cluster … by chat / interval / overlap check / steady quality | 会話を「無作為に選ぶ」（返信を選ぶのではない）／「返信」／「標準誤差」／標準誤差を「会話ごとにクラスター化する」。意味の説明を足さない／「区間」（信頼区間）／「重なりの確認」／「品質は安定している」。*over all reply scores* は「すべての返信のスコアから」（計算のもとが返信だと分かるように。正解を決める事実） | Claude・2026-12-27（作り直した版） |
| ccdvp-og-6.1-003 | cascade / route / read alike, similar reports / intake / ship / its summaries that reviewers rejected | 「カスケード」「ルーティング（する）」（仕組みを補わない）／小さい修正も大きい修正も、似たような報告から始まることが多い／「受付時に」種類が付く／要約は、スキーマの検証を通ると「送り出される」。そのあと人のレビュー担当者が「一部を抜き出して」判定する、という順番を崩さない（正解を決める事実）／不合格にされた要約が小さいモデルのものだと分かるように。検証を通っていたとは補わない | Claude・2026-12-27（作り直した版） |
| ccdvp-og-6.2-001 | opens a session with its first message / from first message to first token / once sent / time to first token / agent loop / fast mode | 最初のメッセージでセッションが始まる／最初のメッセージから最初のトークンまでの時間（準備を含む）と、各 API リクエストの「最初のトークンまでの時間」（送信してから）を、起点の違う2つの測り方だと分かるように訳し分ける。準備が原因だとは補わない（問うている知識）／「エージェントループ」／「fast mode」 | Claude・2026-12-27（作り直した版） |
| ccdvp-og-6.2-002 | turn / tool spans / overlap / time to first token | 「ターン」／「ツールのスパン」／時間が「重なる」／「最初のトークンまでの時間」 | Claude・2026-12-27 |
| ccdvp-og-7.1-006 | verdict / policy service / read freely / unlisted | 「判定」／「ポリシーサービス」／許可なしに読んでよい／`allowed_tools` に載せていないツール | Claude・2026-12-27 |
| ccdvp-og-8.2-003 | noise / recall stayed level / known to have introduced bugs / goes quieter | 「ノイズ」（1件のプルリクエスト当たりのコメント数）／recall は「横ばいだった」／不具合を持ち込んだと分かっている／指摘が減る | Claude・2026-12-27 |
| ccdvp-og-8.2-004 | reviewer / clone / matched only the changed service / missed the same pull requests / callers / rule | 「レビュー役の AI」（人と混ぜない）／「クローンする」／変更したサービスの中だけで一致した／毎回「同じプルリクエスト」を見逃した／「呼び出し側」／レビュー役への指示に足す「ルール」。呼び出し側のコードがその場にないことを、訳で補わない（問うている理解） | Claude・2026-12-27（h10 の版） |
| ccdvp-og-1.3-003 | request handler / shut down / outside a request / start each run as a session / resume / on the existing platform | 「リクエストハンドラー」／応答のあと「停止される」／「リクエストの外で」コードを動かす手段がない（正解を決める事実）／実行ごとに Managed Agents のセッションを開始する／*Users … may return to send a correction while it is still going* は、実行の途中で訂正を送ること／「既存のプラットフォームで」を落とさない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-2.4-009 | the answer needs many of them / span several policies / told to use only those / word-for-word quotes / name a source section | 渡すのはいつも20件で、変わるのは長さ／複数の規程に「またがる」質問／「渡されたセクションだけを使うように指示されている」／「原文どおりの引用」／出典の「セクション名を挙げる」。recall@20 は「Recall@20」。groundedness の意味を足さない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-5.2-002 | judge / alias / fell and stayed down / held steady / as it is now / the original human-labeled responses | 「採点役」／「エイリアス」／下がったまま戻らない／「横ばいだった」／「現在の状態のままの」採点役／最初の確認に使った、人がラベルを付けた応答。採点役が変わったとは補わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-5.2-006 | validated / opened it to other teams / with its own rubric / send many back / first / verdicts hidden | 人のラベルで「妥当性を確かめた」／ほかのチームにも「使えるようにした」／2つ目のチームが自分で作った評価基準／「差し戻す」／「最初に」取るべき対応／採点役の「判定を隠して」。κ は「コーエンのカッパ係数」 | Claude・2026-12-27（h11 の版） |
| ccdvp-og-1.1-003 | outage / stalled message queue / backlog / on time throughout / listed no faults / leading causes / contradicts | 「障害」／「滞留した」メッセージキュー／「バックログ」／障害の間「ずっと時間どおりに」届いていた／「不具合を1つも挙げていない」／「有力な」原因／「矛盾する」記録。メール担当のログが、選ばれた原因と食い違うことを、問題文の訳で補わない（問うている理解） | Claude・2026-12-27（h11 の版） |
| ccdvp-og-1.3-007 | agent loop / fresh contexts / checking pass / tried each other's loops / run records / standard / pin the version | 「エージェントループ」／新しいコンテキストに引き継ぐ／「確認の処理」／ほかのチームのループを「互いに試したところ」評価スコアが下がった／「実行記録」／「標準」／版を「固定する」 | Claude・2026-12-27（h11 の版） |
| ccdvp-og-1.4-001 | Agent A / Agent B / exactly as typed / jump / grow slightly with each exchange / tool result clearing / compaction | 「エージェント A」「エージェント B」／「入力されたとおりに」／（読み込むたびに）「大きく跳ね上がる」／やり取りのたびに「少しずつ増える」／「ツール結果のクリア」／「コンパクション」（用語集に合わせる）。入力のほとんどが何かを、訳で言わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-2.4-008 | parts supplier / one more model turn / seldom revised / repeat the record exactly / a run / step by step | 「部品販売会社」／モデルのターンを「あと1回」増やせるが、何回も増やすことはできない／「めったに改訂されない」／正しい部品の記録を「そのまま」返している／週1回のジョブの「実行」／「1段階ずつ」調べる。索引の値が古いとは補わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-3.1-004 | passes the cost on to its tenants / span / tracer / keep only some traces / swing / requests barely change / durable billing store | テナントに「請求する」／「スパン」／「トレーサー」／「一部のトレースだけを残す」／月ごとに「大きく上下する」／リクエストが「ほとんど変わらない」テナント／「永続的な請求用のストア」。スパンが欠けていることを、問題文で補わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-3.1-006 | steer / hands work to subagents / spans / begins with / group by session / on-call engineer | 「指示を出す」／作業をサブエージェントに「任せる」／「スパン」／トレースは「…で始まり」／「トレースごとではなくセッションごとに」まとめる／「当番のエンジニア」。前のやり取りが別のトレースにあることを補わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-4.1-009 | orchestration service / passes on / budget / omit message content / total input tokens grow far less / trims / drops | 「オーケストレーションサービス」／検索結果を「渡す」／入力トークンの「予算」／メッセージの本文を「記録していない」／入力トークンの合計の増え方が「はるかに小さい」（強さを変えない。正解を決める事実）／「切り詰める」／（古いターンを）「落とす」。切り詰めたことを、問題文で補わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-8.1-002 | worktree / integration suite / committed / one host / stay low / separate places for the suite to write to | 「worktree」（英語のまま）／「結合テストスイート」／リポジトリに「コミットされた」設定ファイル（正解を決める事実）／「1台のホスト」／CPU とメモリの使用率は「低いまま」／テストスイートの「書き込み先」をエージェントごとに分ける。同じデータベースを共有しているとは補わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-5.3-003 | runs to its planned size / any result shows a gain / excludes zero / passes / when a test is repeated / main metric | 「予定の規模まで」実施する／「いずれかの結果で」改善が見られれば／信頼区間が「0を含まない」／（ほぼすべてのプロンプトが）「合格する」／「同じテストをもう一度行うと」／「主な指標」。偶然だとは補わない | Claude・2026-12-27（h11 の版） |
| ccdvp-og-5.3-005 | payment terms / share of outputs that match the schema / holds a payment / go straight to the bank / write in / label | 「支払条件」／スキーマに合う出力の「割合」／支払いを「保留にする」／そのほかの支払いは「そのまま銀行へ送られる」（だけ、と限らない）／「問い合わせてくる」／「ラベルを付ける」 | Claude・2026-12-27（h11 の版） |
| ccdvp-og-5.3-007 | file support requests / completed / redesigned page / credits the new prompt / serve either version | 「サポート依頼を出す」／依頼が「完了したか」／「デザインを変更したページ」／新しいプロンプトの「成果だと考えている」／どちらの版も「今も提供できる」。ボタンが見つけにくいとは補わない | Claude・2026-12-27（h11 の版） |
