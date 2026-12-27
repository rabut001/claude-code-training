# CCDV-P：CCDV-F 寄りの問題を探した記録（2026-12-27）

きっかけ：関門③の1回目で、6.2-001 が「CCDV-P というより CCDV-F の問題」とされた（`style-check.md`）。決まりは `exam.md` の「7-2」。

- 見た問題：176問（作り直しが決まっていた4問を除く。8.2-004 は `h9` の版）
- やり方：2つの試験の性格（ユーザーの言葉をもとに書いた）を示し、公式サンプル6問、CCDV-F 2612 の自作12問、指摘された 6.2-001 を伏せて混ぜ、新しい `exam-reader` に見分けさせた。1回目は4つの用紙に分けて1回ずつ。F 寄りと出た45問は、P 寄りの20問と混ぜて、別の2つにもう一度見せた
- ものさしの確かめ：公式の CCDV-P 3問は、6回とも P。CCDV-F は、2問が6回とも F、1問は割れた。6.2-001 は4回とも F2。P 寄りの20問が F に変わったものは0
- F1＝はっきり F、F2＝F 寄り、P2＝P 寄り、P1＝はっきり P。「システムの事実で決まるか」が no のものは、システムを替えても正解が変わらない
- **目安。** 判定したのは Claude で、ユーザーが「問題なし」とした問題も F 寄りに入っている

## 1. 3回とも F 寄りで、システムの事実で決まらない（21問）

| 問題ID | 判定（3回） | システムの事実で決まるか | ユーザー |
|---|---|---|---|
| 1.1-003 | F1 F2 F2 | no no partly |  |
| 1.1-006 | F2 F2 F2 | no no no |  |
| 1.3-003 | F2 F2 F2 | no no no |  |
| 1.3-007 | F2 F1 F1 | no no no |  |
| 1.4-001 | F2 F1 F1 | no no no |  |
| 1.4-004 | F2 F1 F1 | no no no |  |
| 2.1-006 | F2 F2 F2 | no no no |  |
| 2.4-008 | F2 F1 F1 | no no no |  |
| 2.4-009 | F1 F1 F1 | no no no |  |
| 3.1-004 | F2 F1 F1 | no no no |  |
| 3.1-006 | F1 F1 F1 | no no no |  |
| 3.2-001 | F2 F2 F1 | no no no | ok |
| 4.1-003 | F2 F2 F2 | partly no no | ok |
| 4.1-009 | F1 F1 F1 | no no no |  |
| 4.1-010 | F1 F1 F1 | no no no |  |
| 7.1-001 | F2 F2 F2 | no no partly | ok |
| 7.1-005 | F2 F2 F2 | no no no |  |
| 7.1-006 | F1 F2 F1 | no no no | ok |
| 8.1-002 | F2 F2 F2 | no no no |  |
| 8.3-001 | F2 F2 F2 | partly no no |  |
| 8.3-002 | F2 F1 F1 | no no no |  |

## 2. 3回とも F 寄りだが、システムの事実も少し使う（12問）

| 問題ID | 判定（3回） | システムの事実で決まるか | ユーザー |
|---|---|---|---|
| 1.1-001 | F2 F2 F2 | partly partly no |  |
| 1.1-004 | F2 F2 F2 | partly partly partly | ok |
| 1.1-007 | F2 F2 F2 | partly partly partly |  |
| 1.1-008 | F2 F2 F2 | partly partly partly |  |
| 1.2-002 | F2 F2 F2 | partly partly partly |  |
| 2.1-010 | F2 F2 F2 | partly partly partly |  |
| 2.3-004 | F2 F2 F2 | partly partly partly |  |
| 4.1-004 | F2 F2 F2 | partly partly partly |  |
| 7.1-003 | F2 F2 F2 | partly partly no |  |
| 8.1-004 | F2 F2 F2 | partly partly partly |  |
| 8.1-005 | F2 F2 F2 | no partly partly |  |
| 8.2-004 | F2 F2 F2 | no partly partly |  |

## 3. 判定が割れた（12問）

| 問題ID | 判定（3回） | システムの事実で決まるか | ユーザー |
|---|---|---|---|
| 1.1-009 | F2 F2 P2 | partly partly yes |  |
| 1.2-005 | F2 F2 P2 | partly partly partly |  |
| 1.3-006 | F2 P2 F2 | partly yes partly |  |
| 1.4-008 | F2 F2 P2 | partly partly partly |  |
| 2.1-004 | F2 P2 P2 | partly partly partly |  |
| 2.3-006 | F2 P2 F2 | partly partly partly | ok |
| 4.1-006 | F2 P2 F2 | partly partly yes |  |
| 6.1-006 | F2 F2 P2 | partly partly yes |  |
| 6.2-003 | F2 P2 P2 | partly partly yes |  |
| 6.2-006 | F2 P2 F2 | partly partly partly |  |
| 6.2-007 | F2 F2 P2 | partly partly yes |  |
| 6.2-008 | F2 P2 P2 | partly partly yes |  |

