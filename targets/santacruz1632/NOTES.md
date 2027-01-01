# Philip IV to the Marquis of Santa Cruz and to Fray Diego de Quiroga, June-September 1632: key B (catalogue 4395, 4396, 4398)

Status: read in part (9 Dec 2026, round 27): three letters in key B, 1,089 of 1,337 cipher words sure (81.5%):
D.61 648 of 788 (82.2%), D.75 363 of 451 (80.5%), D.80 78 of 98 (79.6%). Key B rebuilt by the contributor from
contemporary decipherments of sibling letters in the same unit; written up (`docs/santacruz1632.html`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issues #1545 (catalogue 4395),
#1546 (4396) and #1547 (4398), 9 Dec 2026. Edition: https://github.com/CraigVG/santa-cruz-1632-1634-ciphers
(commit c3084da), copied into `vandergalien/` unchanged (text and key CC BY 4.0, code MIT, per its LICENSE). The fourth
letter of the same issues batch, D.113 of 8 Sept 1634 (catalogue 4401, issue #1548), is in a different key and has its
own folder, `targets/santacruz1634/`. Tools named by the contributor: Anthropic Claude (key B, early transcriptions,
draft readings), OpenAI Codex (key and image checks, recount, edition), Google Gemini (blind transcription of D.61).

## Documents

Archivo Histórico de la Nobleza (AHNOB), Toledo, SANTA CRUZ, C.51, unit D.61-84 (PARES 12877458, 58 frames).

| catalogue | shelfmark | date | from → to | frames | cipher signs | cipher words |
|---|---|---|---|---|---|---|
| 4395 | C.51, D.61 | 24 June 1632 | Philip IV → the Marquis of Santa Cruz (army of Flanders) | 1-5 | 1,759 | 788 |
| 4396 | C.51, D.75 | [blank] July 1632 (16 July in CCE II no. 1909) | Philip IV → Fray Diego de Quiroga (cipher copy in the Santa Cruz papers) | 36-38 | 1,020 | 451 (445 without the six words written twice) |
| 4398 | C.51, D.80 | 30 September 1632 | Philip IV → the Marquis of Santa Cruz | 48 (docket 49) | 170 | 98 |

Sign counts are the cipher tokens of each `transcription.txt` without the clear passages (counted here). Each letter
opens and closes in clear (title, date, signature *Yo el Rey*, countersigned Andrés de Rozas).

What they say. D.61: the quarrel of the field commanders of the army of Flanders over their offices; until the new
military ordinances arrive, custom is to be kept; the soldiers' pay is to start with the common soldier; a long passage
of army costs (men, months, escudos). D.75: the Dutch are besieging Maastricht; the King wants imperial troops sent
against Holland, the Duke of Lorraine restored, and Quiroga to work for it with the Emperor's side, coordinating with
the Infanta, Santa Cruz, Aytona and don Gonzalo de Córdoba. D.80: after the loss of Maastricht the reform of the army of
Flanders is to be treated at court; Santa Cruz is to send returns of men and costs and his opinion.

## The cipher: key B

A homophonic syllabary with a nomenclator: numbers (1-99 letters and syllables, 100-250 words), two- and
three-letter groups (`xel` = en, `sat` = ma, `ab` = la), drawn signs (`TH` = a, `AE` = s, `DEL` = e), marks that
change a value (`91` que, `91:` qui; `bam` alguno, `bam'` alguna) and null signs written above a group that cancel
it (`TRI`, `h4`, `END`). Sign names: `vandergalien/keyB/SIGNS.md`.

Key B is not key A of 1629-1632 (`targets/santacruz1630/`, K6A): of the 46 signs both tables value, 2 agree (`4` = a, `ed` = se; checked
here); the rest differ: `11` = r in key B, a in K6A; `47` = re / mente; `91` = que / pa). Nor is it the 1634 key (`targets/santacruz1634/`:
`42` = en, `16` = r there; de and y here).

## Key and how it was obtained

`vandergalien/keyB/key_v2.json` (table `KEY_B_v2.md`): 164 signs, each with its witnesses, built by
`code/build_keyB.py` from cipher letters of the same unit aligned with their contemporary decipherments
(`keyB/pairs_v2/`): D.66/67, D.68/69, D.70/71, D.76 (the triplicate of D.68) = grade C; D.73 and D.77 (no decipherment,
parallels of D.68's text or sense) = grade P. None of the three letters read here is among the sources.

Per letter, `key_overlay.json` adds values that are not in the pairs:
- 4395: nine values (grade P) from D.62, a second encipherment of the same letter (frames 7-11): where D.61 has an
  unvalued sign and D.62 spells the same word with valued signs, the sign takes that value (`7` = t, `19` = z, `h` = l,
  `f` = l, `72` = re, `hic` = confusion, `136'` = exercita ...; `4395/parallel_values.tsv`). Counted as sure. Three of
  them (`7`, `19`, `h`) recur in D.75 and D.80 in other words, where they also give sense.
- 4396 and 4398: values inferred from the syllable grid (`sut` = mu by the row sat/set/sit/sot = ma/me/mi/mo), from a
  mark (`toc:` = trate from `toc'` = trata) or from context (`tac` = también). Grade I: every word that needs one is a
  hole, not counted.

So the key was not fitted on the text it reads: the counted values come from other letters (C, P) or from the
differently enciphered duplicate of D.61 (the nine P values); the values found on the letters themselves are holes.

Outcome method: key recovered based on plaintext from external sources (contemporary decipherments of other letters of
the same correspondence), as for key A (`santacruz1630`). No held-out test was made: the key was not frozen and tested
on a deciphered letter kept apart.

## Check made here (9 Dec 2026, maintainer review)

- Images: PARES 12877458 frames 1-5, 36-38, 48-49 downloaded (not committed). Frame numbering matches the
  contributor's (frame 48 = D.80, docket "SANTA CRUZ, C.51, D.80"). D.80 compared with the whole frame at reduced size: the clear address (top line cut), nine cipher
  lines and the date, the line breaks and the groups legible at that size as transcribed; not checked sign by sign enlarged. D.75 p. 1 lines 1-9 compared with the image: as transcribed; the
  bar through some 4s, 44s and the AE sign is this hand's way of writing them (44 = do gives *creciendo*, *dudo*), not a
  cancellation.
- Decryption: our own decoder (written here from the rules in `keyB/SIGNS.md` and `code/decode.py`'s docstring, not
  run from the edition) applied `key_v2.json` (+ `grid_v2.json` for D.75 and D.80, + each overlay) to the three
  transcriptions: every line of the three `decryption.txt` files reproduced (89 + 55 + 10 lines).
- Recount by cipher words from `words.tsv` (one row per word): D.61 648 sure, 14 emended, 126 unvalued code or
  unread, 4 clear rows; D.75 359 sure + 4 sure among the six words written twice, 55 inferred, 13 emended, 12 unvalued,
  6 on a doubtful sign (on the 451-word basis with the repeated run: 56 inferred, 14 emended, 12, 6 = 88 holes); D.80 78 sure, 11 inferred, 9 unvalued. These match `count.json`. Holes are counted one per word;
  an unvalued code whose extent is not known counts as one word (the contributor's rule, same as ours).
- Readings: `reading_es.md` read as sentences for all three; the Spanish holds where the words are sure.
- Prior art: Lonchay, Cuvelier and Lefèvre, *Correspondance de la Cour d'Espagne sur les affaires des Pays-Bas*, II
  (1927), p. 630 no. 1896 n. 1 and p. 635 no. 1909, calendar D.61 and D.75 (per the contributor; summaries from other witnesses, not the
  text); the 16 July date of D.75 comes from there. Not seen here (the PDF host refused the connection); taken from the
  contributor. No published text of the three letters is known to the contributor or to us; catalogue entries 4395,
  4396 and 4398 (6 Dec 2026) had none. Issue #183 (Michael Brackx, 28 Oct 2026) listed D.61, D.75, D.76, D.77 and D.80
  as "sin descifrar" in its inventory of the unit.
- Credit correction: the issues credit "Brice Dudout for the fonds inventory and K6A key and issue #183". Issue #183 is
  Michael Brackx's; Brice Dudout's is the K6A key of key A (`santacruz1630`), which is a different key and was not
  used here.

## Found here: the marked sums of D.61 add up

D.61's cost passage writes its figures as numbers with a mark (`250"`, `10+`, `700"` ...). The contributor leaves all of
them as holes (no aligned pair shows the marks). Read as plain figures they close arithmetically: 50,000 [183] at 200,000
escudos a month, 2 million in 10 months; 4,000 [fun] at 40,000 a month plus 30,000 for the [ilt] = 700,000 in ten
months; 2,000,000 + 700,000 = 2,700,000; 3,400,000 - 2,700,000 = 700,000 more than the army formed at court. 29 words of
D.61 are such marked figures. Read as figures, D.61 would be 677 of 788 (85.9%) and the folder 1,118 of 1,337 (83.6%);
the figure of record keeps them as holes, since the marks' function is not attested in a pair.

## Remaining gaps

- D.61: about 95 words with a nomenclator code that has no value in key B (172 ×7, Jug ×6, ac ×5, 13 ×5, sul, sam, faf ×4, and 44 other codes, 60 words) - blocker: open-codes; never in an aligned pair of key B; the clear copies cited by the calendar (Brussels AGR, SEG reg. 205 fol. 64 ff.; AGS Estado leg. 2339) would give them, not consulted.
- D.61: 29 marked figures in the cost passage - blocker: open-codes; the arithmetic closes (above), the marks are not attested in a pair.
- D.61: 14 emended words where the key gives a near-miss (unos/rnos, de/que, maestres/maestris ...) - blocker: needs-physical-access; only a clear copy can check them.
- D.75: 56 words on values inferred from the grid, a mark or context, 12 unvalued codes (130, 113, 190, nul, Luc, Lin, Lin:, PI, pE, may, pat), 14 emended (451-word basis) - blocker: open-codes; the clear copy cited by the calendar (AGR reg. 205 fol. 107 ff.) was not consulted.
- D.75: 6 words on a doubtful sign or mark (`?16` ×2, `?4`, `fer^CAR` ×2, `?he^"`) - blocker: illegible; the marks' function is not known.
- D.80: 11 words on inferred values (trate, reformación ×2, ajustalle, gente, presidios, también, gasta, otra, aviseis, vuestro) and 9 unvalued codes (ple, Jan, plu ×2, ven, faf, ilt, saf, vel) - blocker: open-codes; no clear counterpart of D.80 is identified.

## Escalation

- [x] siblings: unit D.61-84 used: D.66/67, D.68/69, D.70/71, D.76, D.73, D.77 aligned for key B; D.62 (second
  encipherment of D.61) used for nine values. D.63 (same day) not used.
- [x] clear-pages: the three letters are marked undeciphered in the archive inventory; no decipherment on their frames.
- [x] known-keys: key A of 1629-1632 (K6A, `santacruz1630`) compared here, 2 of 46 shared signs agree: a different key;
  the 1634 key differs too.
- [x] print: CCE II (1927) calendars D.61 and D.75 (summaries, not texts); the Brussels and Simancas copies are named
  but not consulted.
- [x] key-rebuild: the syllable grid (`keyB/grid_v2.json`) predicts values by row; used only at grade I (holes).
- [x] retry: every unread word retried with the D.62 values and the D.75/D.80 parallels (contributor's rounds 2-3,
  `4396/ROUNDS.md`, `4398/ROUNDS.md`); the D.61 sums checked by arithmetic here (above), not counted.

## Transcription doubts

- D.61 p2.09 and p5.04 curled endings (duL/dul, yas/ya) - read: unvalued codes; checked: image (contributor), decode, transcription (two transcripts differ); holes.
- D.61 p2.05 barred K - read: Kbar, unvalued; checked: image (contributor), decode, transcription (both transcripts mark it); a hole.
- D.61 p2.11, p2.13 y against barred y - read: y; checked: image (contributor, favours the barred y), decode, transcription; the two words are holes.
- D.61 p2.12 a4 against 4 - read: a4 (compasion); checked: image (contributor), decode, transcription.
- D.61 p2.13 superscript PIbar against h4 - read: unclear mark; checked: image (contributor), decode, transcription; a hole.
- D.61 p3.17 y against g - read: y; checked: image (contributor), decode, transcription; remitieron is a hole.
- D.61 p4.07 END against q - read: END; checked: image (contributor), decode, transcription (D.62 supports the sense); not counted as a full word.
- D.61 p4.13 19 against 15 - read: 19 (image favours 15, no value either way); checked: image (contributor), decode, transcription; a hole.
- D.61 p4.19 g against y - read: g; checked: image (contributor), decode, transcription; not promoted.
- D.61 the rest - read: the blind Gemini transcription as published; checked: decode, transcription (a separate Codex transcription agrees on 1,749 of 1,759 signs, `vandergalien/4395/sign_comparison.json`), image (contributor; not compared with the image here).
- D.75 pp. 1-2 - read: the contributor's single transcription (Claude, not blind to the key); checked: image (p. 1 lines 1-9, here), decode; no second complete transcription of these two pages; page 3 transcribed again independently (`4396/TRANSCRIPTION_DOUBTS.md`).
- D.75 `?16` ×2, `?4`, `fer^CAR` ×2, `?he^"` - read: as marked; checked: image (contributor), decode; the six words are holes.
- D.75 `8bar` (p1.05, p1.06, p1.13, p2.01) - read: a figure 8 crossed by a bar, `dios` by inference; checked: image (contributor), decode; grade I, holes.
- D.80 `?uit:` (c8), `?END` (c9) - read: uit: (avise, inferred), END (null); checked: image (contributor), decode; the word on `uit:` is a hole.
- D.80 the rest - read: as transcribed; checked: image (here, the whole frame at reduced size), decode, transcription (independent re-transcription by Codex, `4398/TRANSCRIPTION_DOUBTS.md`).

## Files

- `vandergalien/`: the contributor's edition as published (README, LICENSE, CITATION.cff, SOURCES_AND_RIGHTS.md).
  `keyB/` (key, table, signs, grid, aligned pairs), `4395/`, `4396/`, `4398/` (transcription, decryption, words.tsv,
  reading_es.md, translation_en.md, doubts, overlay, count.json), `code/` (decoder, key builder, counter, replay).
- Page images are not committed (PARES 12877458).
