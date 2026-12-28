# Four more pairs for the Hong book (issue #4568, 28 December 2026)

Vincent Johansson, with Google Gemini. `pairs.py` holds the forms and the clear texts, `pairs.tsv` the values.

| Pair | Form | Clear text |
|---|---|---|
| V5-028 | vol. 5 part 16, PDF p. 25 (Huang Gao, Rome, 1907) | 清代軍機處電報檔匯編 vol. 33 no. 920, p. 471 |
| V2-180 | vol. 2 part 11, PDF pp. 25-26 (catalogue 11402) | the same, vol. 31 no. 360, p. 167 |
| V9-Paris1058 | vol. 9 part 15, PDF pp. 20-21 (catalogue 7157) | quotation of the Agriculture Ministry, p. 5221 |
| V7-108-r8r9 | vol. 7 part 04, PDF p. 46, rows 8-9 (catalogue 7150) | 愚齋存稿, vol. 23, already in `qing1909t331/hong7150` |

162 places, 130 with a value, 32 left out with a reason. None of the 130 differs from the values on main (`key.tsv`, `parallels.tsv`, `dudout/clears-2712`). 21 codes are not in those three tables; 但 0419 among them stood in `hong7150` as a correction after its test.
They are 六 0212, 利 0281, 但 0419, 儉 0584, 宗 1333, 宜 1338, 徑 1426, 巴 1684, 地 1730, 境 1829, 民 2283, 旨 3383, 黎 4664, 虞 4749, 興 5008, 荒 5623, 籌 5967, 貴 6371, 賞 6401, 謹 6909, 闢 7127. Each rests on one place.

Seen in the review: rows 8-9 of V7-108 on the form. The other three pairs were not compared with their pages.
"No conflict" holds only because places that differ from an older table were left out (0553, 0674, 0676, 0701, 2731, 2774, 6726, 8091); most of those older values are known to be wrong (`hong7150/data/corrections_after_test.tsv`).

Nothing here is in `key.tsv` yet. V2-180 is the text on which the key was tested; it should stay outside. 虞 4749 closes the telegram of 26 February 1909 (`qing1909t331`), where the code is still open.
