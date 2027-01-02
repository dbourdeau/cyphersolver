# ronquillo1675 - Pedro Ronquillo to the Marquis of los Balbases, 1675: system A, read in part

Spanish diplomatic cipher of Pedro Ronquillo (Hamburg, Brussels, then London) writing to Pablo Spínola Doria,
marqués de los Balbases, ambassador in Vienna. Archivo Histórico Nacional (Madrid), Diversos-Colecciones 50, N.2
(PARES 3528993) and 155, N.13 (PARES 3688100). Lead 4019, issue #1215 (survey of 6 Dec 2026). Two systems are used
in 1675; this folder covers **system A** only (Hamburg and Brussels letters, January-April 1675). System B (London,
December 1675) is not touched.

**Status in one line: a probable key that reads one letter in part; two pre-registered held-out tests missed their
bars; nothing here is claimed as solved.**

Status: in progress (8 Dec 2026: two more system A letters added from issues #1479 and #1480 by Craig Vander Galien, 9 March 1675 at 1,807 of 2,018 and 21 June 1675 at 521 of 584 cipher words sure, both under the bar; three letters together 2,779 of 3,213 = 0.865. 2 January 2027: the letter of 6 April counted again, 482 of 612 (issue #6149); three letters together 2,810 of 3,214 = 0.874. Integration review, 7 Dec 2026: read in part, 451 of 611 words sure = 0.738 by the strict count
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

**Recount of 2 January 2027 (issue #6149, Craig Vander Galien).** 482 of 612 words (78.8%), 130 holes. Nine words that the
signs do not give became holes (*mas*, *obrar*, *a* twice, *puede*, *diversion*, *las*, *efectivos* once, *tiene*). 38 words were
raised: their values stand at two or more sure places of the other two letters or on the Brussels sheet: 19_ duque, ax señor,
uy hombre, im emperador, 123 proyecto, od campaña, ot lorena, em embaxada, 73 go, 121 obliga, 122 otro, 129 principe,
60_ resolucion, C quenta, ru Munster, si particular, and the rules for TT (repeats the sign before it) and 23 (o for a final a).
129 is the weakest: the sheet has 124 for *principe* and 129 for *Paris*. His figure is 480 of 611. The review found two
words taken off twice in the count of 7 December: *[?Elector]* and *[?buen]* already had a mark (25 supplied words, not 27).
One unread word before *particularmente* (signs `100 85 X a_`) had no place in the count. That gives 482 of 612.
Twelve values stay proposals: 20_, of, 69, H1, L, 71, 116, 76, 29, c_, Bc, fo_.
The letter is above 75%, but it is held at "read in part": no look-alike pair of signs was ever compared with the image, both
held-out tests missed their bars, and the clear copy in the same volume (images 92-97) was not compared with the text.

Subject, as far as it is read: Ronquillo answers Balbases on the rumour that Charles II of England meant to repudiate
the Queen, and says he will open no talk of it; he fears the allied campaign will lose the best of the season in delays;
he then sets out a second plan for the 1675 campaign sent to The Hague: troops of the Duke of Celle and of the
Westphalian circle joined to the Duke of [?Lorraine] for a diversion through Champagne, and a second body of 10 to 11
thousand men of the allies for the Duke of Villahermosa.

## Letters of 9 March and 21 June 1675 (catalogue 4027, 4028; issues #1479, #1480)

From issues #1479 and #1480 by Craig Vander Galien (CraigVG), 8 Dec 2026; filed and reviewed here the same day. His
two editions are in `contributor_vandergalien_4027/` and `contributor_vandergalien_4028/` as sent (CC BY 4.0;
github.com/CraigVG/ronquillo-1675-4027-cipher and -4028-cipher, Zenodo 10.5281/zenodo.24965257 and the 4028 record):
transcription, literal decryption, key, word ledger (one row per cipher word), Spanish partial reading, English
translation, sign doubts, sources. `ciphertext.txt` in each is the cipher tokens without line labels (derived here).

| letter | shelfmark | cipher words | contributor (A+B) | sure only (this folder) |
|---|---|---|---|---|
| Brussels, 9 March 1675 (4027) | AHN Diversos-Colecciones 155, N.13, PARES 3688100 f.33-43 | 2,018 | 1,832 (90.78%) | 1,807 (89.54%) |
| London, 21 June 1675 (4028) | AHN Diversos-Colecciones 50, N.2, PARES 3528993 f.140-144 | 584 | 524 (89.73%) | 521 (89.21%) |

**Key.** A system A key rebuilt from five deciphered siblings, not only the Hamburg gloss: Hamburg 1 Jan 1675
(3528993 f.10-13, marginal gloss), Brussels 16 Feb (3528993 f.49-50 against the clear copy 56-57), 25 March (3688100
f.63 against 70-71), 6 April (3688100 f.88-91 against the clear extract 92-97) and 13 April (3528993 f.84-85 against
98). Layer A is frozen (SHA-256 847e30d7...), Layer B holds 15 values attested in those siblings, and three rules
are declared (TT repeats the preceding sign; 23 gives o for a final a after go or em; 20 gives a for a final o after
122). Values inferred from the target letters (Layer C) are neither applied nor counted. Several of the values this
folder's `key_additions.tsv` proposed from sense (19_ duque, 20_ forma) are in Layer A, now from the siblings. So
the clear counterparts this folder's escalation lists (6 April 92-97, 25 March 70-71, 16 Feb 56-57, 13 April 98) were
opened by the contributor as key sources; the 6 April reading of this folder has not been re-done with them.

**Count.** The word ledgers count a word read only when the aligned A+B output agrees with it, with no unassigned
letter and no unknown code; conjectures, repairs, mismatches, unvalued codes and doubtful signs are holes. The
contributor's primary figure counts tentative ("likely") glyph calls as read; by the 19 Nov 2026 rule they are
probable and counted as holes, so this folder uses his sure-only figures. Both letters are read in part. The history
of the 4027 figure (95.19% Gemini, rejected; 95.49% after 347 Claude sign corrections, only partly confirmed by a
blind Codex check; 90.78% after a blind atlas-calibrated Gemini glyph pass over 270 contested sites) is in the issue
and the edition README. No registered held-out test covers this key; the contributor claims none.

**Integration review (8 Dec 2026).** Layers A+B of each `key.json` applied to the transcription lines of
`decryption.txt` (own script, rules not applied): 4027 4,532 of 4,581 tokens agree, 4028 1,298 of 1,310; every
difference is one of the declared rules (TT, final 23, the contextual endings of go and em) or a null or phantom
mark. The word ledgers were not recounted word by word; the sure-only totals are the contributor's. Images not
re-opened. Prior art: the contributor's searches (catalogue, issues and PRs, Cryptiana, DECODE metadata, indexed
editions; CODOIN not volume by volume) found no earlier reading of either letter; the catalogue vetting says the same.

**Why still in progress.** 211 and 63 holes, mostly doubtful signs on the 1,100-pixel PARES images and words whose
A+B output does not match (151 and 27 "MISMATCH" words in the sure-only count), plus 18 and 11 unvalued codes. They are workable with
better images, a check of the mismatches against the key, and the code values the clear copies of the other letters
can give; they are not blocked from outside. So no write-up yet.

## Mismatch table for 4027 and 4028 (10 Dec 2026)

`mismatch/mismatch.py` (outputs `mismatch/mismatch_4027.tsv`, `mismatch_4028.tsv`, `summary.out`) takes every word Craig
Vander Galien's ledgers class MISMATCH (primary ledger: 126 in 4027, 24 in 4028; the sure-only counts of 151 and 27 add
the words of tentative glyph calls) and checks it against his `key.json` (layers A and B) and his
`TRANSCRIPTION_DOUBTS.md`. Each word gets one class:

| class | 4027 | 4028 | what it means |
|---|---|---|---|
| glyph call, ledger alternative | 53 | 5 | another reading recorded for one of its signs (Gemini, Claude or Codex) gives the word under the key |
| glyph call, tentative, no fix | 5 | 0 | holds a likely-only sign; no recorded alternative gives the word |
| sign with no value | 32 | 14 | a `?` (12 uses; 6), or one of five signs the key leaves unvalued: e, q_, n, u, 13_ (22 uses; 8) |
| one sign's value differs | 17 | 3 | the word wants another value for one sign (below) |
| spill across the word boundary | 12 | 2 | output right, letters left over or borrowed |
| other / no sign | 6 / 1 | 0 / 0 | several signs, or a draft word with no cipher under it |

So most mismatches are glyph calls on the 1,100-pixel images, which only a better image settles, not key gaps.
The key questions, all from the target letters only:

- **Unvalued signs with one value each, in both letters:** e = i after 79 (*siguiente*, *proseguir*, *siguiendo*,
  *conseguido* ...) and in *destruir*, 10 places; u = e (*llegado*, *llego*, *queden*, *caualleria*), 6; n = ho (*hora*,
  *horas*, *holandesa*, *Holandeses*, *horibles*, *Hosnabruc*), 7; q_ = ru (*grueso*, *arruinar*, *destruir*,
  *Hosnabruc*), 5, against *perdamos*, which would need pe. These look like the contributor's Layer C (target-inferred,
  neither applied nor counted).
- **90 = b, read as m before p or b:** *tampoco* (twice), *desampara*, *comuenientes*, *cumpla* (twice), *cumplirle*,
  *cumple*, and *Sanbra* (the Sambre), 9 places. The key has no single-letter m.
- **pais** is written F E2 (three times) or F B6, where the key gives *patu* and *pate*.

No code value is adopted: the read bar takes a value from the key or from a parallel clear text, and the witnesses here
would be the clear copies of 16 Feb, 25 March, 6 April and 13 April. Those are on PARES, which this session's network
refuses, and they are not transcribed in the repository. The ledger alternatives are not adopted either, because each
needs its crop looked at. **Recount: unchanged**, 1,807 of 2,018 (4027) and 521 of 584 (4028) sure words.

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

## An original key sheet compared, 29 December 2026

An original key sheet (AGR Brussels, SEG 2560; private images) was transcribed twice by AI agents and compared with the
system A keys (`original_key_agr2560/`, PR #5012, Brice Dudout): 110 of 138 shared signs have the same value as in the
4028 key (79.7%), 74 of 100 as in `key.tsv`. The bar fixed in advance (80%) is not met; the best other sheet of the same
bundle has 3 of 86. The sheet has `nur` = Inglaterra and `xun` = sobre as two signs, which answers the last point under
Transcription doubts if it is the same key. Nothing was applied to the letters; no key or count is changed.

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
- Images 90-91 (end of the 6 April letter) are not transcribed.
- 9 March 1675 (4027): 211 holes of 2,018 cipher words (151 mismatched words, 25 of them from tentative glyph calls; 18
  unvalued codes; 29 doubtful signs; 13 probable or emended); 21 June 1675 (4028): 63 of 584. The mismatches are now
  sorted (section "Mismatch table", 10 Dec 2026): 58 settle with a recorded alternative glyph reading (needs the
  crops on a better image), 46 hold a `?` or one of five signs the key leaves without a value (e, q_, n, u, 13_, each
  with one value from context in both letters), 20 differ in one value (90 as m before p/b, 9 places). The values need the clear copies of
  16 Feb, 25 March, 6 April and 13 April as witnesses - blocker: workable; PARES is refused by this session's network
  only, and the clear copies are not transcribed in the repository.

## Escalation

- [ ] siblings: the clear counterparts of 16 Feb, 25 March, 6 April and 13 April were used by Craig Vander Galien as key
  sources for the 9 March and 21 June letters (transcribed, 8 Dec 2026, both read in part); still not used to re-read
  the 6 April letter of this folder; 23 February (3688100 f.31-32) and 4 May (3528993 f.108-109) not opened; images
  90-91 of the 6 April letter not transcribed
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
