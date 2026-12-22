# 出題計画の書き方（計画を書く役への指示）

計画は、1問1ファイルの JSON。問題の英文は、この計画だけを見て書かれる。計画は英語で書く。

## 読むもの

1. `docs/ccar-p-2612/exam.md`（この試験だけの決まり）
2. `docs/authoring/authoring-guide.md` の「3」「4-1」「5-3」「5-4」「7」
3. `docs/authoring/plan-situation.md`（`situation` の書き方）
4. `docs/authoring/checks.md` の「1」「2」「3」「6」
5. `docs/ccar-p-2612/notes/ts/3.4.md`（スキルのまとめ資料。「Question angles」から切り口を選ぶ）
6. `docs/ccar-p-2612/plan/targets.json` の `settings` と `materials`（現場と材料の ID）
7. `docs/ccar-p-2612/sources.md`（`references` の題名と URL）
8. 根拠を確かめる必要があるときだけ、`.cache/ccar-p-2612/sources/index/<番号>.md` で場所を探し、`.cache/ccar-p-2612/sources/chunks/` の該当のファイルを読む

## 欄

| 欄 | 書くこと |
|---|---|
| `id`、`domain`、`ts` | 指示のとおり（`domain` は `d3`、`ts` は `3.4`） |
| `setting`、`material` | `targets.json` の ID。3問で重ねない |
| `verified` | 資料と突き合わせた日（`2026-12-22`） |
| `type`、`select`、`difficulty` | `single`、`1`、1〜3 |
| `pattern`、`ask` | 型と問い方 |
| `situation`、`show`、`withhold`、`keep`、`question` | `plan-situation.md` のとおり |
| `tests` | 確かめる原則（1〜2文） |
| `correct[]` | 1つ。`point`（選択肢の要点）と `basis`（資料の番号の一覧） |
| `wrong[]` | 3つ。`point`、`why_wrong`、`kind`（`judgment` か `knowledge`）、`trap`（作問ガイドの「7」）、`basis` |
| `references` | 1〜3件。`title` と `url` |
| `avoid` | この問題で避けることと、どの事実がどの誤りを退けるか。数字を使うなら式 |

## 手順

1. 現場の流れ（だれが何を使い、ふだんどう動き、どこで問題が起きるか）を先に考える。
2. 計画を書く。問題文は110語が目安なので、答えに使わない事実を入れない。
3. `checks.md` の「2」「3」を1つずつ当てはめ、崩れていれば、継ぎを当てずに書き直す。
4. `./dev py tools/check_ccar_f.py --exam ccar-p-2612` を実行する。`show`・`withhold`・`keep`・`question` が「知らない項目」になるエラーと、連番・配分の警告は無視する。
