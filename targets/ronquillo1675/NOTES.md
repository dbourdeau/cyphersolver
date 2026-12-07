# ronquillo1675 - Pedro Ronquillo to the Marquis of los Balbases, 1675: system A, read in part

Spanish diplomatic cipher of Pedro Ronquillo (Hamburg, Brussels, then London) writing to Pablo Spínola Doria,
marqués de los Balbases, ambassador in Vienna. Archivo Histórico Nacional (Madrid), Diversos-Colecciones 50, N.2
(PARES 3528993) and 155, N.13 (PARES 3688100). Lead 4019, issue #1215 (survey of 6 Dec 2026). Two systems are used
in 1675; this folder covers **system A** only (Hamburg and Brussels letters, January-April 1675). System B (London,
December 1675) is not touched.

**Status in one line: a probable key that reads one letter in part; two pre-registered held-out tests missed their
bars; nothing here is claimed as solved.**

## What is in the folder

| file | what |
|---|---|
| `transcription_1675-01-01_glossed.txt` | Hamburg, 1 Jan 1675 (PARES 3528993, images 10-13): cipher lines with the clerk's marginal decipherment (G: lines). The only source of the key. |
| `key.tsv` | system A key v5: 147 values, from the glosses of the Hamburg letter, plus six corrections taken from the first held-out passage after it was measured (listed in the header). |
| `key_additions.tsv` | values proposed from the sense of the 6 April letter, after the second measurement. Not in `key.tsv`. |
| `transcription_1675-04-06_img88-89.txt` | Brussels, 6 April 1675 (PARES 3688100, images 88-89): blind transcription, frozen before decoding. |
| `decode.py`, `decryption_1675-04-06_img88-89.txt` | mechanical decipherment, unedited. |
| `reading_1675-04-06_img88-89.md`, `..._en.md` | the partial reading (Spanish, English), with every hole marked. |
| `verification/` | the two held-out tests: protocols, manifests, RFC 3161 stamps, frozen inputs, results. |

Images are not in the folder: PARES images may not be republished. Open
https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3688100 (images 63, 88-91) and
https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3528993 (images 10-13).

## The system

Numbers 1-159, letter pairs (ga, mo, mi, ge, fu ...), single letters and about twenty special signs, some of them
crossed (written `_` in the transcriptions: `m_`, `a_`, `o_`). Values are open syllables, single letters and a small
list of words and names (Francia, Inglaterra, Holanda, Brandemburg, orden, noticia ...). `24` (written N+) opens and
closes a cipher passage and is a null; an arrow-struck sign (`X_`) follows it. Numbers of men and dates stay in clear.

## The two held-out tests (both failed their bars)

Both were pre-registered, hashed and RFC 3161 stamped (DigiCert) before the passage was decoded, and run once with
`tools/holdout/measure.py`. Nothing was re-measured.

| test | passage | key | metric | score | bar | best of 200 controls | verdict |
|---|---|---|---|---|---|---|---|
| v1 | Brussels 25 March 1675, glossed lines, PARES 3688100 image 63 (94 groups) | v4 | char, against the clerk's gloss | 0.757 | 0.85 | 0.373 | not validated |
| v2 | Brussels 6 April 1675, PARES 3688100 images 88-89 (1,252 groups, no gloss) | v5 | lex, Spanish word list, unknown codes counted as failures | 0.440 | 0.45 and control + 0.30 (0.467) | 0.167 (z = 15.7) | not validated |

- v1 reserve: fragments of the marginal gloss were visible at the edge of the crops before the transcription was
  frozen.
- v2: the 0.45 bar was calibrated on the training letter only (lex 0.535 there) and fixed before the images were
  opened. The result misses it by 0.010 and the margin by 0.027.
- **The bars were not lowered after the fact.** A threshold moved once the score is known proves nothing; the
  honest statement is that the key is clearly not random (no control comes near, z above 10 in both tests) and not
  yet at the level set in advance. The likely causes are in the open: 33 codes of the letter have no value in the
  key, and on the 1,100-pixel PARES images several pairs of signs are not told apart (faint, crossed or overwritten
  signs).
- Erratum: the `name` field of `PROTOCOL_v1.json` and `PROTOCOL_v2.json` gives "Diversos-Colecciones 50" for PARES
  3688100; the shelfmark of that unit is Diversos-Colecciones 155, N.13. The frozen files are left as they are.

## Reading of 6 April 1675 (after the second measurement)

By words: 611 cipher words, 478 sure (0.782), 94 doubtful, 39 unread. Read in part. Subject, as far as it is read:
Ronquillo answers Balbases on the rumour that Charles II of England meant to repudiate the Queen, and says he will
open no talk of it; he fears the allied campaign will lose the best of the season in delays; he then sets out a
second plan for the 1675 campaign sent to The Hague: troops of the Duke of Celle and of the Westphalian circle
joined to the Duke of [?Lorraine] for a diversion through Champagne, and a second body of 10 to 11 thousand men of
the allies for the Duke of Villahermosa.

## Remaining gaps

- **Validation.** A third held-out test on a fresh passage (images 90-91 of the same letter, or the letter of 9
  March, catalogue 4027) with a better image. Needs high-resolution images from the AHN.
- **Signs not told apart in the transcription** (to settle on a better image, then re-decode): 39 / 79 / 99 (un,
  gu, su); g / gp / y; F / FI / Fn; s / S; X / Xo (re / os); 68 / 88 (no / co); 51 / 59 (me / mu); 89 and a
  neighbour (cu / du).
- **The sign written like "xun"** (`nur`): the training gloss gives *inglaterra*; in the 6 April letter *sobre*
  fits all six places. One sign or two?
- **Codes with no value**: 116 (a country or "materia": three places), im (a person, after `ax` = [?señor]: three
  places), J, 60_, c_, xe, eA, em, 121, 122, 129, Bc, Ho, C, ru, mes, si, 29, 96 outside *efectivos*.
- **69**: lu in the key, nu wanted by *numero*, *nuestra*, *insinua*.
- **Prior editions.** No printed edition of these letters was found (Rodríguez Villa 1874 covers the Polish mission
  of 1674); CODOIN was not searched volume by volume.
- Images 90-91 (end of the letter) and the other system A letters (9 March, catalogue 4027; 21 June, 4028) are not
  transcribed.
