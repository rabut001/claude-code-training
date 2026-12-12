# 補足（`supplement`）を付ける問題

レビューやユーザーの確認で、補足があったほうがよいと決まった問題の一覧です。
補足は和訳の工程で、Codex が問題のファイルの `supplement` に書きます（`docs/data-format.md` の「2-4」）。

- 補足の文面は、**ユーザーが確認したもの（状態が「確認済み」）だけ**を書きます。「確認待ち」の行は、和訳の指示書に入れません。
- 書くときは、この表の文面をそのまま使います。直したいところがあれば、書かずに作業メモで知らせます。
- 選択肢は `{a}` のように `id` で指します（問題のファイルの `id`。アプリでの表示の記号ではない）。
- 補足を書いても、`en` は変わらないので sha256（`verdicts.json`）は変わりません。

| 問題ID | 状態 | なぜ要るか | `ja` | `en` |
|---|---|---|---|---|
| ccdvf2612-og-2.4-008 | 確認待ち | 正解の「続きを生成する」のやり方が、Claude 4.6 以降は前と違う。正解の文では、モデルの世代で変わる細部を書かないことにした（G-2.1-c、G-2.1-d）ので、補足で説明する（2026-12-12、ユーザーの確認のとき。構成はユーザーの指定：前置き、4.5 以前、4.6 以降） | {a} の「続きを生成する」は、モデルのバージョンによってやり方が違います。【Claude 4.5 以前（プリフィル。4.6 以降では 400 エラー）】途中までの応答を `messages` の最後のアシスタントのメッセージとして送ると、Claude がその続きを書きます。【Claude 4.6 以降（user メッセージで依頼）】途中までの応答をアシスタントのメッセージとして入れたあと、最後に「Please continue from where you left off.」のような user メッセージを足し、返ってきた続きをアプリで前の文につなげます。 | How to continue the response in {a} depends on the model version. [Claude 4.5 and earlier (prefill; a 400 error on 4.6 and later)] Send the partial response as the final assistant message in `messages`, and Claude writes the rest. [Claude 4.6 and later (ask in a user message)] Include the partial response as an assistant message, then end with a user message such as 'Please continue from where you left off.', and join the returned continuation to the earlier text in the application. |
