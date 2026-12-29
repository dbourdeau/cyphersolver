# Third transcription, by Vincent Johansson (29 December 2026)

Issues #4911 (fr. 15568 ff. 151r-152r) and #4912 (fr. 15567 f. 24r). Vincent Johansson, assisted by Google Gemini. MIT licence for the
transcription, key and text; the BnF images are not included (source gallica.bnf.fr / BnF). Tomokiyo's Matignon's Cipher-1 table is the start of the key.

- `transcription_*.tsv`: one label per sign. `key.tsv`: one value column per document. `python replay.py` writes `decryption_*.txt`, checks the word lists and counts.
- `words_*.tsv`: every word as the key gives it; a word with a note in the column `hole` is not counted, except `clear_text` (the clear copy of f. 24r gives the word).
- `reading_*.txt`, `translation_*.txt`: edited text.

Changes made in the review of 29 December 2026 (AI agent, for the maintainers; not a person), on the Gallica images:

1. **4 with a double bar (`4d`) = *pour*, not *a*.** All nine places want it: *faict pour la ruyne*, *ne se resolue di pourueoir*, *ensemble pour les ruyner*,
   *pour ses uolleurs*, *pour les meurtres*, *pour le suport*, *pour le seruice* (twice), *pour les faire cesser*. The clear text of f. 24r has *p[our] le seruice* at that place.
2. F. 151r l. 15: the sign after *4d oo E* is the omega (s), not a (y): *pour ses uolleurs*, not *asey*.
3. F. 151r l. 19 starts with two signs the issue left out, *de*, written twice (end of l. 18, start of l. 19).
4. F. 24r l. 8: the issue's AVEC (*auec*) is the sign `par2` of ff. 151-152, and the clear text has *p[ar] v[ost]re prudence*. Its `o_q` and `gam` (l. 6, l. 7) are the long-stroke *qui* (`QUI2`).
5. *suire* (f. 151v l. 30) is counted as a hole; *nom* on f. 24r is kept as doubtful.

Count: ff. 151-152 741 of 777 words (95.4 %); f. 24r 124 of 128 (96.9 %), two of them by the clear text only.
