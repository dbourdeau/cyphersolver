# ronquillo1675 - Pedro Ronquillo to the Marquis of los Balbases, 1675: system A, read in part

Spanish diplomatic cipher of Pedro Ronquillo (Hamburg, Brussels, then London) writing to Pablo Spínola Doria,
marqués de los Balbases, ambassador in Vienna. Archivo Histórico Nacional (Madrid), Diversos-Colecciones 50, N.2
(PARES 3528993) and 155, N.13 (PARES 3688100). Lead 4019, issue #1215 (survey of 6 Dec 2026). Two systems are used
in 1675; this folder covers **system A** only (Hamburg and Brussels letters, January-April 1675). System B (London,
December 1675) is not touched.

**Status in one line: a probable key that reads one letter in part; two pre-registered held-out tests missed their
bars; nothing here is claimed as solved.**

Status: in progress (integration review, 7 Dec 2026: read in part, 451 of 611 words sure = 0.738 by the strict count
below, under the 95% read bar; no write-up yet. Three escalation steps are open and one of them can close most of the
holes: the sweep of 6 Dec 2026 reports a clear contemporary copy of this letter on PARES 3688100 images 92-97. Lead 4019
points to this folder.)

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

By words: 611 cipher words, 478 sure by the contributor's count (0.782), 94 doubtful, 39 unread (recounted from the
reading file: 94 `[?word]` marks, 37 unread marks worth 39 words). Read in part.

**Review recount (7 Dec 2026).** Six values proposed from the sense of this very letter (`key_additions.tsv`: 19_ duque,
uy hombres, 20_ forma, of exercito, L he, 76 en) are used in the reading without a mark and are counted as sure. They
are supplied, not keyed, and the second held-out test did not measure them, so they count as holes: 7 + 5 + 5 + 5 + 3
+ 2 = 27 words (counted from the transcription; 20_ at line 62 and L at line 57 are already marked). Sure words
451 of 611 = **0.738**; with every doubtful word granted 0.936 (unchanged). The contributor's 0.782 stands in
`reading_1675-04-06_img88-89.md` as his measure; this folder's figure is 0.738.

Subject, as far as it is read: Ronquillo answers Balbases on the rumour that Charles II of England meant to repudiate
the Queen, and says he will open no talk of it; he fears the allied campaign will lose the best of the season in delays;
he then sets out a second plan for the 1675 campaign sent to The Hague: troops of the Duke of Celle and of the
Westphalian circle joined to the Duke of [?Lorraine] for a diversion through Champagne, and a second body of 10 to 11
thousand men of the allies for the Duke of Villahermosa.

## A clear copy of this letter is reported (found after the reading)

The profile first said "no decipherment with the letter". The PARES sweep of 6 Dec 2026
(`research/sweep_2026-12-06_pares_ronquillo/README.md`, from the public viewer; not seen by the contributor or in this
review) reports, for 3688100: "The 6 April original has cipher on 88-91 and a clear extract on 92-97. Compare the start
of the paragraph on awaiting the Spanish courier near the ends of 90 and 97", and a separate clear reading of the 25
March copy at images 70-79. If the extract is the contemporary decipherment, it (a) answers the contamination question
for this letter (a reading existed in the volume, found after the reading was made, not used), (b) is the check the
sense reading lacks, and (c) can settle the 94 doubtful and 39 unread words and every code value of
`key_additions.tsv`, which would also give a key that has not been fitted to the passage it is tested on. The 16
February, 23 February, 13 April and 4 May letters have clear counterparts in the same two units according to the sweep.
None of this was transcribed here.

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

## Escalation

- [ ] siblings: clear counterparts reported by the sweep and not opened: 3688100 images 92-97 (6 April), 70-79 (25
  March), 31-32 (23 February); 3528993 images 56-62 (16 February), 98-103 (13 April), 108-109 (4 May). Not
  transcribed: the letters of 9 March (catalogue 4027) and 21 June (4028), and images 90-91 of this letter
- [ ] clear-pages: images 92-97 are reported as the clear extract of this letter; not transcribed, so the 133 holes were
  not checked against it
- [x] known-keys: Balbases 1677 key with the ronquillo1676 additions scores 0.06-0.14 on the Hamburg gloss, below its
  controls (issue #1215 note 3); does not fit
- [x] print: Rodriguez Villa 1874 (Polish mission 1674), DECODE, Cryptiana and the ledgers searched, nothing; CODOIN and
  the Nijmegen volumes not searched volume by volume
- [x] key-rebuild: key v5 from the Hamburg gloss plus six post-hoc corrections; `key_additions.tsv` (18 values from
  sense) is proposed, not adopted
- [ ] retry: not done; wait for the clear copy and a better image

## Transcription doubts

The transcription is a model's, from 1,100-pixel PARES images, and no person has checked it against them. None of these
was settled on an image in this review (the images were not opened); each keeps its mark.

- 39 / 79 / 99 (un, gu, su) (line-wide) - read: as decoded; checked: decode only; open, a better image is needed
- g / gp / y (several lines) - read: t, tr or y by context; checked: decode only; open
- F / FI / Fn (several lines) - read: as decoded; checked: decode only; open
- s / S (several lines) - read: as decoded; checked: decode only; open
- X / Xo (re / os) (lines with subsidios, Osnabruck) - read: re or os; checked: decode, sense; open
- 68 / 88 (no / co) - read: as decoded; checked: decode only; open
- 51 / 59 (me / mu) - read: as decoded; checked: decode only; open
- 89 and a neighbour (cu / du) - read: as decoded; checked: decode only; open
- the sign written like "xun" (`nur`) (six places) - read: inglaterra in the gloss, sobre in this letter; checked: decode, sense; open (one sign or two)
