# ronquillo1675b: Pedro Ronquillo to the marqués de los Balbases, London, December 1675 (system B; catalogue 4029-4032)

Status: in progress (18 Dec 2026, intake of issue #2680). Read in part: 2,013 of 2,513 cipher words by the strict count
(0.801), every document over 60% (the 27 Dec letter 0.692). The "read in part, open avenues" tier is within reach
(80% overall, key evidence from a reply), but the transcription has not been compared with the PARES images, so no
write-up yet. Next: a sign check on the images, then `/writeup ronquillo1675b` in that tier.

Contributed by Miguel Vázquez-Prada Baillet (GitHub miguelvb, ORCID 0000-0002-3268-4297), issue #2680 (claim #2453),
with Claude Code sessions under his direction. Full deposit (two readers' copies, method, reviews, code): Zenodo
10.5281/zenodo.25240937 (v1.0.1; v1.0.0 is 10.5281/zenodo.25226879, 15 Dec 2026). The files here are the ones attached
to the issue (`ronquillo_4029-4032_solution_texts.zip`, sha256 599b5728...453a), unchanged.

This is **system B**, Ronquillo's London key of December 1675. System A (Hamburg and Brussels, January-June 1675) is
`targets/ronquillo1675`. The Nijmegen letters of 1676-78 in `targets/ronquillo1676` use the Balbases 1677 key. K2 shares
no values with either (0 of 55 signs in common agree with system A, 1 of 82 with balbases1677) and matches no key file on
main (best overlap 7 of 24 signs, 18 Dec 2026). It is its own entry under the one-key rule.

## Source

AHN (Madrid), Diversos-Colecciones, 155, N.13, PARES unit 3688100
(https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3688100). Images are not kept here.

| piece | catalogue | date | PARES images | cipher | transcription | tokens |
|---|---|---|---|---|---|---|
| A | 4029 | 6 Dec 1675 | 125-128 | 126-128 | `A_acordado_K2_2026-12-14_2045.txt` | 1,233 |
| B | 4030 | 13 Dec 1675 | 109-113 | 110-113 | `B_acordado_2026-12-14_1158.txt` | 1,458 |
| C | 4031 | 20 Dec 1675 | 133-137 | 134-137 | `C_acordado_2026-12-14_1158.txt` | 1,637 |
| D | 4031 | enclosure, docketed on 138 | 138-139 | 139 | `D_acordado_2026-12-14_1158.txt` | 683 |
| E | 4032 | 27 Dec 1675 | 146-148 | 147-148 | `E_acordado_2026-12-14_1314.txt` | 305 |

Tokens measured with `python docs/_check_profile.py --measure <file> --drop-first --skip '^(P:|#)'` (struck signs and
`=` marks included). The decoded group count is 5,299 (the contributor's 5,301). Balbases's plain draft answers in the
same unit (images 129-132, 140-145, 149-152) were used to check the reading.

## Files

- `*_acordado_*.txt`: agreed sign-by-sign transcriptions; `A_acordado_2026-12-14_1146.txt` is the first agreed text of
  A, `A_acordado_K2_...` the re-read used with K2 (two `11?` corrected to `il`). Rules: `LEEME_REGLAS_LECTURA_2026-12-14_1148.md`.
- `key/CLAVE_K2_2026-12-14_2045.json` (the key used; 182 entries) and `key/CLAVE_K1_2026-12-14_1310.json` (the key
  frozen before piece E was copied), their SHA-256 freeze files, `key/ADENDA_K2_2026-12-14_2115.md` (read `ap` as
  unread), `key/G6_CANDIDATOS_HUECOS_2026-12-14_2115.md` (candidates kept out of K2).
- `key/HELDOUT_E_2026-12-14_1314.json` and `key/G5_PRUEBA_PIEZA_E_2026-12-14_1314.md`: the held-back test as registered
  (failed); `key/HELDOUT2_E_POSTHOC_2026-12-14_1444.json`: the declared post-hoc re-score.
- `reading/LECTURA_K2_2026-12-14_2045.txt`: the decryption (unedited key output, line by line, A-E).
- `reading/LECTURA_FIEL_LINEA_A_LINEA_2026-12-15.md`: the faithful reading, every supplied letter or word marked
  (`{…}`, `(?)`, `~~…~~`, `⟨…⟩`, `[…]`). This is the reading the counts are made on.
- `reading/CARTAS_RONQUILLO_DIC1675_LEGIBLES_2026-12-15_1400.md` (modernised Spanish, partly paraphrased) and
  `reading/LETTERS_DEC1675_READABLE_EN_v11_2026-12-15_1400.md` (English): where they differ from the faithful reading,
  the faithful reading counts.

## The cipher

Syllabic nomenclator. Two-digit numbers in rows of five for consonant + vowel (20-24 ra re ri ro ru, 30-34 ma-mu,
35-39 la-lu, 40-44 ta-tu, 45-49 pa-pu ...), letter-pair signs (ul, ux, xi, fu, gu, hu, mu, du ...), families such as
dar/der/dir/dor, per/pir/pur, tar/ter/tor for words, barred numbers (25+ ... 91+) and three-digit numbers for code
words, the lists in alphabetical order. 85, 88, 356 and 756 open paragraphs. The two-sign group `fan el` reads emperador.

## How the key was found (contributor's record)

1. Two AI sessions transcribed the five pieces blind to each other; rules were fixed on piece A and the agreed texts
   built by rule.
2. Simulated annealing for syllabic ciphers (after Lasry, HistoCrypt 2024; own implementation) on pieces A-D (4,996
   groups), seeds fixed in advance, key-free check against a shuffled copy; hand completion into K1 (88 logged changes),
   frozen 14 Dec 2026 13:10 Madrid. Balbases's plain answers for A-D had been read before the hand completion, so the
   A-D matches with them are weak evidence.
3. Piece E (27 Dec) was copied by two readers only after the freeze and decoded once. **The planned test failed**:
   L -2.9535 against -2.8, margin 0.1995 against 0.20 (0 of 1,000 shuffled keys reached L; 0.908 of signs read). A
   review then found the scorer penalised every "y"; the declared re-score (L -2.27, margin 0.55) is **post hoc** and
   not a pass of the planned test.
4. Outside evidence: E decoded with the frozen K1 reports that the king permits the Most Christian King a levy of two
   thousand men for the Scottish regiment; Balbases's plain answer of 30 January 1676 (image 151) has "que ahora quieran
   conceder recluta de dos mil hombres mas para el tercio de Escocia" (quoted by the contributor; not yet seen here).
5. K2 = K1 plus the reviewed context readings (frozen 20:45). It is a reading key, not tested on unseen text.

## Intake review, 18 Dec 2026 (issue #2680)

- K2 applied to the five agreed transcriptions reproduces `LECTURA_K2` on 251 of 252 lines; A45 differs only where
  `fan el` consumes the `el` (the script gives "emperadorce" without the group rule). 111 groups unread (75 distinct), as claimed.
- Strict word count of the faithful reading (a word with a supplied letter or word, a `(?)`, an unread sign `[…]`,
  letters not understood `⟨…⟩`, or a `(?)` gloss on a code word is a hole; words struck with `~~…~~` are not counted):

  | piece | cipher words | holes | read share |
  |---|---|---|---|
  | A 6 Dec | 587 | 116 | 0.802 |
  | B 13 Dec | 698 | 148 | 0.788 |
  | C 20 Dec | 779 | 148 | 0.810 |
  | D enclosure | 303 | 43 | 0.858 |
  | E 27 Dec | 146 | 45 | 0.692 |
  | total | 2,513 | 500 | 0.801 |

  The share sits on the 80% line of the open-avenues tier; a recount with `research/reading_audit/v10_relabel.py` should
  confirm it before a write-up. About 400 key letters (the contributor's ≈406) are dropped between words without a
  mark. They are not counted as holes above, but the decryption rule wants them marked or explained.
- The reading builds sentences, and the events fit the record: Bevil Skelton named envoy to Vienna, Vitry and Colbert
  as French plenipotentiaries for Nijmegen, Parliament prorogued to February 1677, Fürstenberg's custody. Grade B
  (reading_review in profile.json, by a model).
- Not done: the PARES images could not be opened (403 to curl, 429 "Too Many Requests" in Chrome, 18 Dec 2026), so no
  sign was compared with the scans, and the image 151 sentence was not seen.

## Remaining gaps

- 111 groups with no value in K2 (75 distinct, e.g. em, 91+, 171, um, hix, 181, h, 53+, 12+, u, bu, xe) and the code
  words read only from context - blocker: workable (context and Balbases's answers; `key/G6_CANDIDATOS_HUECOS_*` lists
  the candidates kept out).
- About 400 key letters dropped between words without a mark, and the doubtful signs of the copies (4/9, 3/7, 1/2,
  10+/16+/17+, bar or no bar on a lone 4) - blocker: workable (a sign check on the PARES images).
- The 27 Dec letter, 101 of 146 words, with 92 letters supplied - blocker: workable (the doubtful signs on images
  147-148; the short line at the foot of 147).
- Code names `ap` (King of England?), and the two values each of `<u>` and `<140>` - blocker: open-codes.

## Escalation

- [x] siblings: the contributor checked all 696 images of PARES 3688100, 3528993 and 6112888 for another letter in this
  key and found none; the sweep of 6 Dec 2026 (`research/sweep_2026-12-06_pares_ronquillo`) found no reading of the
  December originals.
- [x] clear-pages: Balbases's plain answers in the same unit (images 129-132, 140-145, 149-152) compared with the reading.
- [x] known-keys: K2 compared with system A (`targets/ronquillo1675/key.tsv`), the Balbases 1677 key
  (`targets/balbases1677/key.json`, used by ronquillo1676) and every key file on main (18 Dec 2026): no match.
- [x] print: the contributor searched DECODE, Cryptiana, HistoCrypt, Cryptologia, arXiv, OpenAlex, Dialnet, Scott 1955
  and Bravo Lozano 2018 (Zenodo `SOURCES_AND_RIGHTS.md`); nothing found.
- [ ] key-rebuild: the K2 values marked weak in the addendum (im, san, mus, ot, dor, 175) and the `posible` candidates.
- [ ] retry: a sign check on the images, then a recount.
