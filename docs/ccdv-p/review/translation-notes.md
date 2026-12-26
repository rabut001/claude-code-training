# Claude Certified Developer – Professional（`ccdv-p`）：和訳の申し送り

書くのは Claude。訳す役（Codex）と、和訳の確認役が読む。どの試験でも効く決まりは、ここに書かず `docs/translation-guide.md` に上げる。

## 1. この試験の特徴

- 選択肢には「やり方, so that ねらい」と「やり方; accept 代償」の2つの形がある。後の形は `docs/translation-guide.md` の「2-3」のとおり、文を切って訳す（「2-3」は `exam.md` に形がある試験だけの決まりだが、この試験でも使う）。
- *limit*（レート制限の枠）と *cap*（1つずつに設定する上限）が同じ問題に出るときは、「制限」と「上限」に分ける。
- *refusal*（Claude が答えを断る）は「拒否」。*reject*（レート制限で受け付けない）は「受け付けない」「受け付けられない」とし、「拒否」にしない。
- *job*：動かす処理なら「ジョブ」、人やサービスの受け持ちなら「仕事」。整備や修理の *job* は「作業」。
- 問いの文（*Which change would most effectively …?*）は、比べる基準（最も効果的に、最も適切に）を落とさない。
- 程度の言葉（*most*、*almost always*、*far below*、*very far down*）は、正解を決める事実になる。強さを変えずに訳す（*most* を「多く」、*almost always* を「よく」にしない）。
- 用語が日本語だけで通じるときは、カタカナか漢字の訳語だけにする。問題文で仕組みの説明を足さない（問うている知識を教えることになる）。

## 2. 問題ごとの訳し方

| 問題ID | 英語 | 訳し方 | 決めた人・日付 |
|---|---|---|---|
| ccdvp-og-2.1-001 | fails over / failover / invalid-request error / tested variant | 「切り替える」／「フェイルオーバー」／「無効なリクエストのエラー（invalid-request エラー）」のように、エラーの種類だと分かる形／「テスト済みの別の形のリクエスト」。c の「対応する機能」は、プラットフォームが対応する機能 | Claude・2026-12-26 |
| ccdvp-og-2.1-002 | held a server thread / responsive / test call | 「サーバーのスレッドを占有した」／応答し続けられること／「試しの呼び出し」（ソフトウェアのテストと読ませない） | Claude・2026-12-26 |
| ccdvp-og-2.1-003 | whose results no user waits for / share one limit / so far used only during outages / quota | 結果を待っているユーザーはいない／「1つの制限を共有している」／今まで障害のときに使っていただけ、という事実（「障害時専用」という決まりに読ませない）／「割り当て量」。*limit* は「制限」 | Claude・2026-12-26 |
| ccdvp-og-2.2-001 | binding limit / maximum output set per call / standard sections / *output* のヒント | 「実際に制約になっている制限」／「1回の呼び出しに設定した最大出力」（*limit* の「制限」と混ぜない）／「定型の節」／*Which change relieves …* は、どの制限かを訳で言わない（「出力の制限」と補わない） | Claude・2026-12-26 |
| ccdvp-og-2.2-002 | worker / calls in progress / sustain | 「ワーカー」／「同時に実行中の呼び出し」／レート制限の範囲で続けられる数 | Claude・2026-12-26 |
| ccdvp-og-2.4-001 | passage / candidates / of its source document / passed on | 「一節」／「候補」／「元の文書の短い説明」（チャンクごとに違う説明と読ませない）／Claude に渡される | Claude・2026-12-26 |
| ccdvp-og-2.4-002 | mentions / the others / unrelated to the delay / which mention matters varies by case / payout | 「（ID を）挙げている」／最初の記録のほかの全部（バッチの記録も含む）／「遅れと関係のない」／どの出来事が手がかりになるかは、案件によって違う／「入金」 | Claude・2026-12-26 |
| ccdvp-og-1.1-003 | supervisor / approval passed on / makes that call | 「スーパーバイザー」（人の上司と読ませない。エージェントだと分かる形）／エージェントが伝えた「承認済み」という言葉／ツールを呼び出す。*A person* は「人」と訳し、エージェントと区別する | Claude・2026-12-26 |
| ccdvp-og-1.1-004 | stage / one by one / build on one another | 「段階」／「1つずつ順に」（今は並行していない）／互いの結果を必要とする | Claude・2026-12-26 |
| ccdvp-og-2.1-010 | categorize / typed questions / quality bar / trustworthy | チケットを「分類する」／「入力された質問」／「品質の基準」／（結果を）信頼できる | Claude・2026-12-26 |
| ccdvp-og-5.1-004 | judge model / full suite / release / skip | 「採点役のモデル」／「スイート全体」／リリース／評価を「飛ばす」 | Claude・2026-12-26 |
| ccdvp-og-5.1-007 | turn limit / single API request / grade / setup | 「ターン数の上限」／「1回の API リクエスト」／「採点する」／モデルを動かす構成（プロンプト、ツール、上限の組） | Claude・2026-12-26 |
| ccdvp-og-7.1-001 | payout / draft records / pauses for approval / approver | 「支払い」（2.4-002 の「入金」とは向きが違う）／「下書きの記録」／承認のために「一時停止する」／「承認者」。`auto` が人の承認でないことは、訳で言わない | Claude・2026-12-26 |
| ccdvp-og-7.1-002 | placeholder / trace store / masking / lookup | 「プレースホルダー」／「トレースの保存先」／「マスキング」／「顧客検索ツール」。フックが動く順番（ツール呼び出しの前・後）を取り違えない | Claude・2026-12-26 |
| ccdvp-og-7.1-006 | screening service / verdict / proceed / reads | 「審査サービス」／「判定」／そのまま実行される／「読み取り」。*the overloaded service* は審査サービス | Claude・2026-12-26 |
