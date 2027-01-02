# The Marquis of la Hinojosa to Juan Vivas, Milan, 8 [March 1615] (BNE Mss/1031, ff. 63r-65r)

Status: read. 525 of 569 cipher words (92.3%), 44 holes. Read with known key: the table of `targets/vivas1610` (Brice Dudout), made on letters of 1610 from Turin. Part of the entry `vivas1610`; the profile in force is `../profile.json`.

Carlos Ortega (coforfe), with Claude, found, copied and read the letter (issue #6015, 1 January 2027; https://github.com/coforfe/carta-hinojosa-1615, commit a21b1d9). Text CC BY 4.0. No decipherment stands beside it, and we found no earlier reading.

## Document

Biblioteca Nacional de España, Mss/1031, ff. 63r-65r, images 65-67 of the [viewer](https://bnedigital.bne.es/bd/es/viewer?id=10e18ed7-235b-405b-beb0-5980702f7a70&page=65). Original letter in Spanish, 63 lines of cipher on ff. 63r-64r, with a postscript partly in cipher. The governor of Milan writes to the ambassador in Genoa. The binding hides the month. The letter stands between others of 25 February and 9 March 1615, so March is inferred.

Ff. 71-73 and 74-76 of the same volume are two more letters in this cipher with decipherments of the time. They were used only to check values (`key_evidence.md`). Nobody has copied them whole, and no reading is claimed for them.

## Key

`key.tsv` is the whole table used here, with the source of each value:

- `1610`: the values of `../key.tsv`, and nine of `../key_added_after_test.tsv` (source note "anotado alli despues de la prueba"). Our script compared them row by row: all are equal. Only the spelling of the marks differs (`#` here for the cross stroke `_` there, `+` for the small cross `^`).
- `1615`: `22` = *c*, fifteen new values (175 *V.S.*, 166 *tiempo*, 149 *siempre*, `yel` *Nápoles*, `fon` *empresa*, `pre` *mucho*, `pa` *de*, `for` *que*, `ga` *a*, `ya` *a*, `ye` *e*, 26 *h*, 53 *ge*, 60 *fo*, 56 with a hook *galera*), each with its passage in `key_evidence.md`, and three by rule (2 and 15 with a hook are the numbers; `pru` with a stroke is *misma*).
- `inferido`: eight values known only from the sentence, such as `gol` *conde* and `Zol` *reina*. A word with one of them is a hole.

Underlined signs, and signs with a large stroke above, stand for nothing.

**22 is c, not s.** `../key.tsv` has `22` = *s*, "probable", seen once. That file is frozen and was tested, so it is not changed; see `../ERRATA.md`.

## Count

`decode.py` is ours and was written apart from the contributor's program. It finds the same 569 words and the same text in all lines but one. The contributor counts 526 whole words. We take one more as a hole: *mejoraran* (f. 64r, line 6). It is written with `32` and a small cross, which is *rra* in the table of 1610; *rara* comes from the sense.

Of 1,310 signs with a value, 1,230 use `../key.tsv` as it stands, 8 the values added after its test, 63 the values of 1615 and 9 an inferred value. So 1,238 (94.5%) are read with the two tables of 1610.

**Language test.** `docs/_validate.py vivas1610 --pairs` on `validation.tsv` (1,316 signs, 167 kinds; model `es-golden-age-nospace`): the text scores -2.01 per letter, the best of 200 random keys -3.19, the best key fitted to shuffled signs -2.49. Pass. The table was not made on this letter, but the values of 1615 and the corrections were known.

`python3 decode.py --check` repeats the count; `words.tsv` lists every word. `../replay.py` compares the key with `reading.md`.

## Files

`transcription.txt` (the contributor's copy), `key.tsv`, `key_evidence.md`, `decode.py`, `decryption.txt`, `words.tsv`, `reading.md` (spelling of the signs), `reading_es.md` (modern spelling, the contributor's text), `translation.md`.

## Limits

- One AI transcription with a second enlarged look, not a blind second copy. No person has checked the signs. We did not open the images.
- On f. 63v the binding hides the ends of the lines. Whole words may be lost there; they are not in the count.
- The names *Monton* (Menton), *Onella* (Oneglia) and *Liborno* (Leghorn) are spelled so by the signs and count as read.

## Transcription doubts

- f. 63r, lines 13-20: `80 fir*` (*aquí*), `80* 24+ 20 82 13 xi Ja` (*ofrecida*), `ba*` (*manifiesto*), `43*` (*entonces*) - read: the word of the sense, each a hole; checked: image (contributor), decode; the sign is clear but gives another letter.
- f. 63v, lines 1-17: `le?`, `30?`, `14?`, `po?`, `68*`, `21*`, `32*` - read: as above; checked: image (contributor), decode.
- f. 64r postscript, line 1: `pe?` (*del*) - read: del, a hole; checked: image (contributor), decode.
