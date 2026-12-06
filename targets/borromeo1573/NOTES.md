# A letter mostly in cipher to or from Carlo Borromeo's chancery, 1573 (Milan, Ambrosiana, F 46 inf., n. 275, f. 652v; catalogue 1334)

Status: read in part (`profile.json`). Catalogue 1334, with a supporting partial reading of catalogue 1336 (F 131 inf.,
n. 7, f. 14r). Contributed by Amund S. Erichsen (`uppla`, issue #1357) with Gemini and Claude. The files here are rebuilt
from the issue text: the contributor's files (`key_borromeo1573.tsv`, `transcription_1334_1336.txt`,
`decryption_1334_1336.txt`, `decode_borromeo1573.py`) are in a gist that the review could not open, and the issue
carries the key table, the transcription of every cipher line and the decryption inline. No image of the manuscripts is
in this folder. The image readings were made from the 750 px online previews and checked by AI sessions only; no person
has checked them.

## The documents

- **F 46 inf., n. 275, f. 652v** (catalogue 1334, catalogued "Unknown to Carlo Borromeo, 1573"). 13 lines: L1-L3, L9
  and L13 clear Italian; L4-L5, L8 and L10-L12 clear and cipher mixed; L6-L7 wholly cipher. A confidential memorandum
  that lists grounds for suspicion against a judge in a case in which "so powerful a Prince" (Philip II, the contributor
  proposes) is interested: the public ones (his divulging his vote) and the secret ones to tell the Pope: his
  being "in the same boat" with Maffeo (Cardinal Marcantonio Maffei, the contributor proposes, a member of the
  cardinals' commission on the jurisdiction quarrel of autumn 1573), the "inordinate" desire for the papacy he showed
  during the vacant see of 1572, and an unfavourable opinion the Pope has several times shown of him. The writer says "la mia chiesa" and "mostrato
  meco": Borromeo or his chancery, the contributor argues, writing to a Roman agent (Cesare Speciano is likelier than
  Bernardo Carniglia). Undated; the catalogue's 1573 stands. The identifications are the contributor's inferences
  (Maffeo from Sala's Documenti and the Dizionario Biografico), not checked against a source here.
- **F 131 inf., n. 7, f. 14r** (catalogue 1336, Cesare Speciano to Borromeo, Rome, 4 July 1574): one bracketed cipher
  line of 36 tokens after the clear "Il tutto è", on the Santa Marta case and Mons. Serbelli (Serbello); the clear
  text is not part of the cipher.

## The key

A homophonic substitution with double-letter ligatures (ll, tt, ss) and 7 null signs, 39 signs in all (32 plain signs: 19 plain letters, a, e, i and o with 3-4 signs each, plus the three ligatures; and 7 nulls)
(`key_borromeo1573.tsv`, rebuilt from the issue's table):

- 29 signs attested in **R1**, F 49 inf., n. 18, f. 44r (Borromeo to Speciano, Milan, 2 March 1575, addressed on f. 44v
  to Speciano in Rome): three cipher lines with a contemporary Italian decipherment written under them ("Li nomi di quei
  dua principali nominati nella lettera a Carniglia sono li castellano di Milano et il Presidente del Senato"). The
  contributor fixed these 29 values in advance of looking at catalogue 1334 (a statement we cannot test).
- 8 signs deduced from context on 1334 and 1336, then matched on **R2**, F 47 inf., n. 131, ff. 269r-270r (a 14-line
  cipher sheet, counted here; an Oct 2026 viewing counted about 17; ~750 glyphs, with the contemporary decipherment on f. 270r): `2 = e`, `DDAG = f`, `PLUS = b`,
  `STAR = h`, `O_bar = o`, and the nulls `A_bar`, `R`, `DOL`. R2 was consulted only through 126 tokens of excerpts the
  contributor chose after the fact to test the eight signs; its full transcription is not made.
- `SS_bar = ss`: R2 only (essendo, Grassi). `delta = ss`: 1334 only, once (inordinatissimo).

Caveats: catalogue 1334 writes `c` as an open upward cup where R1, R2 and 1336 write a dotted circle, which the
contributor reads as another hand or habit (the open cup gives c at all eight places); the eight deduced signs rest on
1334 and 1336 themselves and on selected excerpts of R2; `delta` rests on one occurrence.

## Measured here (6 Dec 2026, maintainer review)

- The key table of the issue was applied to the transcribed cipher lines of 1334, 1336 and R1 by a script written in the
  review (not the contributor's): the output agrees with the contributor's decryption in every line (`decryption_1334.txt`,
  `decryption_1336.txt`, `key_source_R1.txt`). The transcription itself was not checked against the images.
- The 1334 cipher spans hold 178 tokens counted from the transcription (word-break marks left out): "161 legible + 11 nulls + 6 damaged",
  which agrees with the contributor's count.
- Read share by words (`research/reading_audit/v10_relabel.py`, cipher words only): 1334 0.765 (26 words read, 8 holes);
  1336 0.667 (4 words, 2 holes). The contributor's own count, 97% of the leaf's words and 88% of its cipher words
  without holes, counts the clear words and treats three slips (intaghimento, cge, buoga) as read; the project counts
  a supplied letter as a hole, so those words are holes here.
- Not repeated: the contributor's shuffled-key sanity check (25 R1 values permuted 100,000 times over the 21 R1-only words
  of 1334, scored against an external Aristide Sala lexicon: real 35 matched letters against a best random 25; bigram
  log-likelihood -479.5 against -524.5, none of 100,000 equal), which needs the script and the corpus.

## Transcription doubts

Checks were on the 750 px previews, by AI readers only.

- `BLOT_STAR` (f. 652v L4, "c[?]e") - read: `[?che]`; checked: image, decode; heavy ink blot or overwriting between `C` and `OM`; the context fits `STAR` (h).
- `DDAG_Q` (L5, "[?f]atto") - read: `[?fatto]`; checked: image, decode; a smudge before `3 OM_bar O_bar` (atto); the context fits `DDAG` (f).
- `WM_1 WM_2` (L10, "opinio[..]") - read: `[?opinione]`; checked: image, decode; two signs under the watermark "Copyright Biblioteca Ambrosiana"; an unwatermarked scan is needed.
- `BLOT_1 BLOT_2` (L11, "di [..]i") - read: `[?lui]`; checked: image, decode; two signs lost to a blot and the watermark between `D I` and `I`.
- `M` (L6, "intaghimento") - read: `t`, `[?invaghimento]`; checked: image, decode; the sign is a plain M (t, five times in R1), not an A (u/v); a scribal slip if invaghimento is meant.
- `D 8` (L6, "de imbarcamento") - read: `[?de]`; checked: image, decode; clear D and 8, not the `8 M` of "et" in R1; either the genitive "de" or a transposition of "ed".
- `q` unbarred (L10 "cge", L11 "buoga", R1 L2 "gella") - read: `g`, kept in the decryption, `[?che]` and `[?buona]` in the reading; checked: image, decode; no crossbar visible at 750 px where the neighbouring `qb` tokens show one; the same slip in R1 L2 is corrected by the contemporary decipherer to "nella".
- `delta` (L5b, "inordinatissimo") - read: `ss`; checked: image, decode; once only, not in R1 or in the R2 excerpts.
- `X M LA` and `M eta pi` (1336 L2, "participatione") - read: r t i and t i o; checked: image, decode; adjacent strokes merge at 750 px and were not seen glyph by glyph.
- `G_9`, `HOLE`, `UNK_STR`, `END_8` (1336 L2) - read: unread; checked: image, decode; a paper burn-through hole and ambiguous strokes.

## Remaining gaps

- Catalogue 1334, four cipher words under a blot, smudge or watermark (`[?che]`, `[?fatto]`, `[?opinione]`, `[?lui]`) and the three slips and `de` - blocker: needs-physical-access; an unwatermarked, higher resolution scan from the library is needed (the online previews are 750 px with a "Vietata la riproduzione" watermark, and the library has not been asked, see Access below).
- Catalogue 1336, the burn-through hole and the strokes around it (about four tokens of 36) - blocker: illegible.
- The eight signs deduced on the targets and the one-off `delta` rest on 1334, 1336 and chosen excerpts of R2; the full transcription of R2 (~750 glyphs) would test them - blocker: needs-physical-access; there is no higher resolution copy and the library's terms on AI use of the previews are unsettled.
- The sender and the date of 1334 and the identification of Maffeo are the contributor's inferences - blocker: no-key-material.

## Escalation

- [x] siblings - The same series was searched: F 49 inf. n. 18 (R1) and F 47 inf. n. 131 (R2) give the contemporary decipherments the key rests on; F 131 inf. n. 7 (1336) is read with it.
- [x] clear-pages - The clear lines of 1334, 1336, R1 and R2 give the cribs (Maffeo, Sua Santita, Carniglia, Frumento, Grassi).
- [x] known-keys - No Borromeo-Speciano sign key is in this repository, on DECODE or in the literature the contributor searched; the Bascape numeric nomenclator (F 57 inf. n. 275, 1580) does not apply.
- [x] print - The contributor searched Aristide Sala, Documenti circa la vita e le gesta di San Carlo Borromeo, vols I-II, for the two shelfmarks: no hit. Sala vol. III (1861), Studia Borromaica and Turchini (2006) not checked.
- [x] key-rebuild - The key was rebuilt from R1's contemporary decipherment and extended by eight signs on the targets; R2 excerpts support the extension. No annealing was run.
- [x] retry - Retried 1334 and 1336 after fixing R1's 29 values; the open pieces are the damaged signs above.

## Access and terms

The images are the 750 px previews of the Veneranda Biblioteca Ambrosiana (`ambrosiana.comperio.it`, `file=11446` and
`11447` for 1334), watermarked "Copyright Biblioteca Ambrosiana / Vietata la riproduzione". The contributor notes that
`ambrosiana.it` forbids using its contents to train generative AI ("divieto di addestramento IA"), that the previews
were used in inference sessions and not for training, and that the Biblioteca has not been contacted. No image is
committed here. The library should be asked before more of its previews are read by models.

## Files

- `key_borromeo1573.tsv`: the 39-sign key.
- `transcription_1334.txt`, `decryption_1334.txt`, `transcription_1336.txt`, `decryption_1336.txt`: the cipher spans as
  transcribed by the contributor and their decryption recomputed in the review.
- `key_source_R1.txt`: the key source R1, its transcription and decryption.
- `reading_1334.md`, `translation_1334.md`, `reading_1336.md`, `translation_1336.md`: readings with their holes and
  English translations (the contributor's, with the holes marked as the project does).

## Tools and limits

Gemini (visual transcription and key reconstruction) and Claude (review of the previews, mechanical and statistical
checks), as the contributor reports. Maintainer review (6 Dec 2026) checked only what is listed under "Measured here".
