# Two letters of Philip III to the Count of Fuentes, governor of Milan, October 1602, in the cipher Cp.39 (BNE Mss/8695, vol. 1)

**Already solved at the time.** Each letter has a clear leaf beside it in the volume. The texts are the chancery's; no new reading is claimed. The cipher is the one of the parent folder, `vivas1603`, already published in part by S. Tomokiyo and G. Lasry. The two letters give a held-out test of `../key.tsv`, a first check of many values that were only proposed there, and values for signs it did not have. They also show the cipher in use between the King and Milan in 1602.

| here | letter | cipher | clear leaf | groups | use |
|---|---|---|---|---|---|
| n18 | Ventosilla, 19 October 1602, countersigned by Pedro Franqueza | PDF 895-896 (ff. 946-947) | PDF 896-897 (ff. 947-) | 479 | learning |
| n12 | Valladolid, 8 October 1602 | PDF 868 (f. 915) | PDF 869 (f. 916) | 186 | held out |

"PDF" is the page of the library's file; folios are the modern pencil numbers, some hard to read. The numbers 18 and 12 are ours, from an inventory of the volume.

**No. 18.** Francesco Guicciardini, ambassador of the Grand Duke of Tuscany, had proposed that the Grand Duke settle with his brother Don Pedro de' Medici, and has died. "Rodrigo de Mendoça", now ambassador, says he cannot go on with the matter without a commission. Fuentes is to let the Grand Duke understand, as if by way of advice and not in the King's name, that he should end the dispute. (The cipher has *Rodrigo a-lo-di-si-o de Mendoça*. The clear leaf has a struck-out passage after *Rodrigo*, which could not be read with certainty.)

**No. 12.** Thanks to Fuentes for warning Archduke Albert of what Don Juan de' Medici intends in going to Flanders, and of the dealings of the Duke of Aarschot (*Ariscot*) and a Monsieur de "Rossio".

## Test

Rule in `PROTOCOL.md`, hashed with the key and the scorer before no. 12 was opened by the author of the key (`FREEZE.txt`). Bars: those of the parent folder.

| key | coverage | similarity | best of 200 shuffled | |
|---|---|---|---|---|
| 388 values of `key.tsv` as in #3297, plus 58 from no. 18 | 0.790 | 0.714 | 0.292 | **pass** (0.70, 0.60, best + 0.20) |
| the 388 values alone (reported, no bar) | 0.731 | 0.646 | 0.309 | |

Six groups of no. 12 are hidden in a fold (end of L4); they count as groups without a value.

## The values proposed from the Binasco letters

`../key.tsv` had 93 values proposed from context, 81 of them never tested. Twenty occur here:

- **No. 12** (count announced in the protocol): 9 codes, 17 occurrences, all in place: 809, 201, 203:, 228, 243:, 185, 337, 428, 922.
- **No. 18** (the clear had been read before the count was made, but the values were already public): 16 codes, 13 of them always in place. 201 and p miss once each, in *a-lo-di-si-o*, which the clear leaf does not have in its text. One of the five places of 762 *ver* is a word cut in the gutter (`CLEAR-COMPARED.md`). 323 "gar" is right in *encargaros* and wrong in *según*, where "gun" is needed.

Fifteen of the twenty had never been tested, so 66 of the 93 are still untested. The status column of `../key.tsv` is unchanged; the evidence is in its notes.

## New values

79 rows added to `../key.tsv`, with a status that begins with `1602`: 58 from no. 18 and 21 from no. 12, the latter after its test and so untested. 34 of these codes are in the tables of Tomokiyo or Lasry: 32 agree (spelling and gender aside); 956 (*adelante*, Tomokiyo "conto") and 544 (*is*, five places; Lasry "ha") differ. The other 45 are in neither table. Most rest on one place.

- 889 was frozen as *sobre*; Tomokiyo has "bre", and V14 has 665 889, *so-bre*. Corrected in `../key.tsv`; the code is not in no. 12.
- 534 is "s" in `../key.tsv`; it is *os* here, as in both published tables. 726 is "tes" there, *tas* here once. Both are marked in the notes, not changed, because the scripts of the Binasco letters read those values.
- **199: is *dinero*.** The code was open in Binasco's no. 169 (A1.15), where it gives "el dinero que ahora su rey a de ...", just before the French King's millions of revenue. 687 is *sor* here (also Tomokiyo), which does not explain the open 687 of the same line. The Binasco readings and counts are left as they are: `words.py` and `decode.py` now skip the `1602` rows and give the same counts as before.

## Remarks on the system

- A caron over a group and two dots over it mark the same thing: 294, 127, 390, 284, 223 and 414 occur with both, with the same word.
- One word code serves for both genders and numbers (357: *mucha, mucho*); a following 657 makes the plural.
- Signs: p a, V o, b s, barred 7 e. An underlined group doubles its consonant (411_ *lle*, 415_ *llo*, 661_ *sse*, 687_ *ssor*).
- 389: and 115, the first two groups of no. 18, answer nothing on the clear leaf. 654 and 694, in *Ariscot*, stay open.

## Transcriptions

Two of each, by separate AI agents. The second cipher copy was made from the images alone, by form. The two agree wherever both read a number; they differ in doubtful or cut digits (`diff` of the A and B files). The clear leaves have two full copies, B and C, by two agents who did not have the cipher; C was made after the test. They have five disagreements, one of them in the running text (*mons* or *mos*), read again on the images by a third agent: `CLEAR-COMPARED.md`. No new value depends on them. `n18_clear.txt` and `n12_clear.txt` are the same texts with abbreviations expanded and struck words left out, for scoring. In n18_clear.txt, cut line ends are completed. No person has checked the signs or the texts.

Hashes stayed on our machine.

## Prior art, 23 December 2026

This repository, its pull requests and issues: `vivas1610`, `fuentes1605` and `anover1610` use other letters of this volume, in other ciphers; the note of `fuentes1605` lists these two letters as not worked on. Two web searches: neither letter found. The DECODE public list was searched for Mss/8695 the same day for #3283: no entry. Not consulted: Devos 1950, and printed editions of Fuentes's correspondence.

Images: the PDF was downloaded by hand from bnedigital.bne.es on 23 December 2026. It states no licence. No image is in this folder.

`python3 score.py n12_cipher_A.txt n12_clear.txt key_before.tsv new_values_n18.txt` repeats the test (standard library).
