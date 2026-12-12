# 補足（`supplement`）を付ける問題

レビューやユーザーの確認で、補足があったほうがよいと決まった問題の一覧です。
補足は和訳の工程で、Codex が問題のファイルの `supplement` に書きます（`docs/data-format.md` の「2-4」）。

- 補足の文面は、**ユーザーが確認したもの（状態が「確認済み」）だけ**を書きます。「確認待ち」の行は、和訳の指示書に入れません。
- 書くときは、この表の文面をそのまま使います。直したいところがあれば、書かずに作業メモで知らせます。
- 選択肢は `{a}` のように `id` で指します（問題のファイルの `id`。アプリでの表示の記号ではない）。
- 補足を書いても、`en` は変わらないので sha256（`verdicts.json`）は変わりません。

| 問題ID | 状態 | なぜ要るか | `ja` | `en` |
|---|---|---|---|---|
| ccdvf2612-og-2.4-008 | 確認済み（2026-12-12） | 正解の「続きを生成する」のやり方が、Claude 4.6 以降は前と違う。正解の文では、モデルの世代で変わる細部を書かないことにした（G-2.1-c、G-2.1-d）ので、補足で説明する（2026-12-12。文面はユーザーの原案を校正したもの） | {a} の「続きを生成する」は、モデルのバージョンによって指定方法が異なります。Claude 4.5 以前は、途中までの応答を、`messages` の最後の assistant のメッセージとして送ります。Claude 4.6 以降は、その assistant のメッセージのあとに、「Please continue from where you left off.」などの user のメッセージを足して送ります。Claude 4.6 以降に前者の形式で送ると、会話の最後が user のメッセージではないため、400 エラーになります。 | How to continue the response in {a} depends on the model version. For Claude 4.5 and earlier, send the partial response as the final assistant message in `messages`. For Claude 4.6 and later, add a user message such as 'Please continue from where you left off.' after that assistant message. If you send the former format to Claude 4.6 or later, the request fails with a 400 error because the conversation does not end with a user message. |
