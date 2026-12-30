# Third transcription, by Vincent Johansson (29 December 2026)

Issues #4911 (fr. 15568 ff. 151r-152r) and #4912 (fr. 15567 f. 24r). Vincent Johansson, assisted by Google Gemini. MIT licence for the
transcription, key and text; the BnF images are not included (source gallica.bnf.fr / BnF). Tomokiyo's Matignon's Cipher-1 table is the start of the key.

- `transcription_*.tsv`: one label per sign. `key.tsv`: one value column per document (four since issues #5191 and #5192). `python replay.py` writes `decryption_*.txt`, checks the word lists and counts.
- `words_*.tsv`: every word as the key gives it; a word with a note in the column `hole` is not counted, except `clear_text` (the clear copy of f. 24r, or on f. 54r the gloss above the signs, gives the word).
- `reading_*.txt`, `translation_*.txt`: edited text.

Changes made in the review of 29 December 2026 (AI agent, for the maintainers; not a person), on the Gallica images:

1. **4 with a double bar (`4d`) = *pour*, not *a*.** All nine places want it: *faict pour la ruyne*, *ne se resolue di pourueoir*, *ensemble pour les ruyner*,
   *pour ses uolleurs*, *pour les meurtres*, *pour le suport*, *pour le seruice* (twice), *pour les faire cesser*. The clear text of f. 24r has *p[our] le seruice* at that place.
2. F. 151r l. 15: the sign after *4d oo E* is the omega (s), not a (y): *pour ses uolleurs*, not *asey*.
3. F. 151r l. 19 starts with two signs the issue left out, *de*, written twice (end of l. 18, start of l. 19).
4. F. 24r l. 8: the issue's AVEC (*auec*) is the sign `par2` of ff. 151-152, and the clear text has *p[ar] v[ost]re prudence*. Its `o_q` and `gam` (l. 6, l. 7) are the long-stroke *qui* (`QUI2`).
5. *suire* (f. 151v l. 30) is counted as a hole; *nom* on f. 24r is kept as doubtful.

Count: ff. 151-152 738 of 777 words (94.98 %); f. 24r 124 of 128 (96.9 %), two of them by the clear text only.

## Two more letters, 29 December 2026

- `*_f54.*`: fr. 15567 f. 54r-v (issue #5191), 1,064 signs, 240 of 255 words. Corrected on 30 December 2026 after his second look (issue #5191): `QUE` for `QUI` (*lequel*), `4z` twice (*quilz*), *mal*, a missed `f` (*monferrant*), and an *a* that the clerk struck out (`dc_del`). The first and last parts of the letter are in clear.
- `*_f85.*`: fr. 3255 f. 85r (issue #5192), 457 signs, 99 of 102 words. `gloss_f85.tsv` has the decipherment that a hand of the time wrote between the lines.
- `key.tsv` joins the tables of both issues with the earlier one. No sign has two different letters in the letters where the issues use it; where a value differs between documents, it stands in its own column. New: `ft` = f, `4o` = ff, `o_h` = h, `pi_g` = g, `OV2` a name code, `iT_x` open, and 16 nulls.
- `o_slip` of f. 151v l. 9 is the same plain oval as `o_h` and now reads h: *cheual*. ff. 151-152 are at 738 of 777 words.
- The texts are as sent. Five changes that the review proposes for f. 54 stand in `../NOTES.md` under "Transcription doubts" and are not applied.
