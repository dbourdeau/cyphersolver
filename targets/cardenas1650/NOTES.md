# cardenas1650: Alonso de Cárdenas, London, to the Duke of the Infantado, 1650 and 1653

Status: already solved. A decipherment of the time follows every letter; new here are the key of the letters from 11 November 1650 on (table B) and the system.
Found by Carlos Ortega (coforfe), with Claude (issue #4794, 28 December 2026), CC BY 4.0. Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Signs](transcription.txt) · [table A](key_A.tsv) · [table B](key_B.tsv) · [script](decode.py) · [key output](decryption.txt) · [decipherments of the time](period_text.txt) · [Spanish](reading.md) · [English](translation.md)

## The letters

Toledo, Archivo Histórico de la Nobleza, OSUNA,CT.13,D.1(1-37), [PARES 3939367](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3939367), 198 images: 37 weekly letters.

- Letters 1-18, September to December 1650, received in Rome, where the Duke was ambassador.
- Letters 19-37, 4 July to 26 December 1653, received in Palermo and Messina.
- Letter 36 (5 December 1653) is all in clear and is not included here. Letter 2 has 7 September on the cover and 9 September at its foot. Dates marked (?) are hard to read on the covers.

Each letter begins and ends in clear; the middle is in cipher. The decipherment is on the leaves after it, in another hand. The clear parts were not transcribed, only described in the contributor's files.

## What they say

1650: the English republic does not recognise Cárdenas as ambassador and opens his post; his letter of credence comes at the end of December. He follows Cromwell's campaign in Scotland, the anger over the killing of the English Resident in Madrid, and the envoys of Portugal and France. 1653: the peace talks with the Dutch, Spanish silver taken by English ships, the Representative Body of July, and in December the end of Parliament and Cromwell as Lord Protector.

## The two tables

Both have written syllables that stand for another syllable with the same vowel, two-figure numbers in rows of five (the place gives a, e, i, o, u), single letters, and signs for whole words.

- **Table A**, letters 1-10 (to 4 November 1650): *no* = do, *ma* = ca, *el* = es; 35-39 = la le li lo lu; 207 *señor*, 75 *consejo*, `dil` *Su Magestad*.
- **Table B**, letters 11-37 (from 11 November 1650): *no* = co, *pe* = de, *ga* = la, *et* = es; 50-54 = na ne ni no nu; 60 *que*, 173 *rey*, 168 *paz*; the crossed 8 has no meaning and opens and closes the passages.

Example, letter 11, line 2: `et 60 es 173 53 40 55 gi po pe et no ni L? 56 lu a go r` = *es que el rey no a sa li do de es co ci a se gu n lo s*.

The values of table B are as the alignment program gave them. Some were pieces of words, spread over neighbouring signs. On 29 December 2026 the contributor joined 14 of them, each time only if the match with the decipherments rose: 113 *go*, 118 *ingles*, 141 *mento*, 143 *ministro*, 144 *negocio*, 145 *acion*, 156 *tro*, 161 and 162 *portugues*, 167 *probincia*, 180 *Su Magestad*, 193 *tiempo*, 196 *tambien*, 611 *trata*. Two pairs are read together and are not in `decode.py`: `ro ro` is *to* once, and 169 after 120^+ is *r* (*per*). This was fitted to the letters and is not a test.

### Table A is the key K2 of albornoz1648

Found in the review. Brice Dudout rebuilt K2 in October 2026 from a paper of Luis de Haro of 25 September 1649 ([albornoz1648](../albornoz1648/NOTES.md)). Of the 91 signs that have a value in both, 81 have the same value; with the values shuffled, at most 5 in 2,000 trials. Five of the ten others differ only as b and v (*da* = ba, va). K2 as it stands gives 0.76 to 0.86 of the lettering of letters 1-10. So Cárdenas in London used the cipher of the embassy in Rome until November 1650. The contributor rebuilt table A without knowing K2, so each confirms the other. `key_A.tsv` has the K2 values in its last column. K2 has values for five signs that table A left open. The contributor tried them on 29 December 2026: `pe` ye, `2` n and `4` s raise the match a little and are now in `key_A.tsv`; `a` h and `12` d change nothing and are left out.

Table B agrees with no key in this repository: the files with *key* in their name in every target folder were compared by script. The key of the Marquis of Grana to the same Duke, April 1650 ([grana1650](../grana1650/NOTES.md)), is alphabetical and also different.

## Tests

By the contributor, with the predictions saved first: table A, closed after letters 1 and 2, gives 0.891, 0.886 and 0.898 of the lettering of letters 3, 4 and 5 (threshold 0.688). Table B, made from 24 other letters, gives 0.810 and 0.805 for letters 13 and 26, which had been set aside before any transcription (threshold 0.531). Table A gives 0.19 on letter 13.

These tests, and the figures of the review below, were made with the tables of 28 December 2026, before the additions of 29 December.

Review, with its own script: all 36 figures of the contributor's list come out the same. With the values shuffled among the signs, 100 times each, letters 3, 4, 5, 13 and 26 give at most 0.26.

`python decode.py --check` counts more strictly, with abbreviations written out:

| | signs | without a value | letters given by the key | words given exactly |
|---|---|---|---|---|
| table A, letters 1-10 | 7,713 | 331 | 82.5% | 69.0% |
| table B, letters 11-37 | 15,400 | 423 | 78.9% | 62.8% |

This table is not a test: the tables were made from most of these letters.

## What was checked

- Lines 1-5 of image 63 (letter 11) agree with the crop that the contributor published; no difference seen. PARES answered 403 to the review's script, so nothing else was compared with the scan.
- 9,867 of the 10,065 words of the decipherments are without a doubt in the copy (98.0%); 9,708 of 10,053 before 29 December 2026.
- **Second look at 14 decipherments** (letters 6, 7, 19, 23-31, 34, 35; contributor, 29 December 2026): 186 doubtful places compared with the photograph, with the key output beside them. 73 are settled by the photograph and the key together, 67 by the photograph alone, 46 stay doubtful. The 140 are now in `period_text.txt`; those that the contributor calls probable keep their [?]. The reasons are in the [contributor’s table](https://github.com/coforfe/cartas-cardenas-1650/blob/main/resultados/descifrados_revision_v1.tsv). The review did not see the photographs. 13 of the 14 letters are now above 95%; letter 23 has 91.5%. These 14 are not translated.
- One reader (a model) for each letter. No person has checked the signs, the text or the translation.

## Prior work

No earlier edition of the letters or of table B found by the contributor. Not searched in the review: the literature on Cárdenas's embassy. The unit was item 3 of the leads in issue #4743.

## Remaining gaps

- 102 of the 251 signs of table A (331 places) and 158 of the 397 of table B (423 places) have no value - blocker: workable (most stand once or twice; the word signs of table B need an alignment word by word)
- 198 doubtful or illegible words in the copies of the decipherments - blocker: workable (a second reader; 46 places stayed open after a second look at the images)
- no translation of letters 6, 7, 19, 23-31, 34 and 35 - blocker: workable (all but letter 23 are now above 95%)

## Escalation

- [x] siblings: all 36 letters of the unit are in; other papers of the Duke's embassy in these keys not searched
- [x] clear-pages: the decipherments of the time
- [x] known-keys: table A is K2 of albornoz1648; table B fits no key here
- [ ] print: the literature on the embassy not searched
- [x] key-rebuild: both tables
- [x] retry: the 14 letters with doubtful words and K2's five extra values (contributor, 29 December 2026)
