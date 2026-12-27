# rucellai1482: notes

Status: read in part, open avenues. 200 of 241 cipher words (83.0%) in the five letters without a decipherment, with the key of 26 December 2026 (issue #4290).
Key state: recovered (48 signs, 45 of them from letters with a clear text of the time).

Catalogue 2350 and 2323 (ASF MAP LXXII 196, 200, 202, 206; and LXXII 211, which the PR calls lead 2323): Bernardo Rucellai's 1482 letters from Milan in his "HP" sign cipher. No images: the ASF MAP scans are cited, not reproduced.

## The key and readings of December 2026

Vincent Johansson, with Google Gemini, issue #4290; MIT licence. Files in `v3/`: [key](v3/key.tsv) · [script](v3/decode.py) · [letters with a clear text](v3/witnesses.txt) · [English](v3/translation.md)

| letter | date | read | files |
|---|---|---|---|
| 196 | 3 July 1482 | 54 of 74 (73.0%) | [signs](v3/transcription_196.txt) · [output](v3/decryption_196.txt) · [Italian](v3/reading_196.md) |
| 200 | 19 July 1482 | 34 of 38 (89.5%) | [signs](v3/transcription_200.txt) · [output](v3/decryption_200.txt) · [Italian](v3/reading_200.md) |
| 202 | 11 July 1482 | 19 of 24 (79.2%) | [signs](v3/transcription_202.txt) · [output](v3/decryption_202.txt) · [Italian](v3/reading_202.md) |
| 206 | 4 September 1482 | 39 of 44 (88.6%) | [signs](v3/transcription_206.txt) · [output](v3/decryption_206.txt) · [Italian](v3/reading_206.md) |
| 211 | June 1482 | 54 of 61 (88.5%) | [signs](v3/transcription_211.txt) · [output](v3/decryption_211.txt) · [Italian](v3/reading_211.md) |

**What changed.** The key of 14 November took seven pairs of like shapes together, and needed 13 rules to repair this. Kept apart, each sign has one value and no rule is needed. Examples: q without a bar is h, q with a bar is o; the small circle alone is z.

**The letters with a clear text.** The new key gives 149 of 149 letters of the glosses of 201, 350 of 358 letters of 204/205 and 501 of 522 of 207/208. These letters were transcribed again with the clear text at hand, so this is a fit, not a test.

**An independent check** (review, 26 December). We applied the new key to our own transcription of 14 November, which was made before this key. The text agrees with the new one on 85% (211), 85% (206), 78% (202), 82% (200) and 85% (196) of letters, and gives whole phrases, such as "luigihuomodelduca" and "ascaniofuconfinato" with one or two letters wrong. With the 45 signs from the clear letters only, the repository model `it-cinquecento` gives -1.87 to -2.51 per letter; the best of 300 shuffled tables gives -3.46 to -4.28.

**From the sense only:** RR = rr (8 times), O = Signori (3; a circle with a dot). Words with O are gaps in the count.

**F is not a null** (corrected 27 December). It is a capital T with two bars, and stands twice where a name is needed: 211 "a questa impresa di [F]", 196 "con Aschanio, [F], Genoua". The contributor thinks of Ferrara; this is a guess. Each place is a gap.

**Second look at the images** (contributor, 27 December 2026). Corrected in 196: L03b, L14a, L14b, L15a, L16a; in 202: L05b, L07a, L10a, L10b. New readings: 202 "la prestanza", "S.Lo et Gianagolo Talenti" (the contributor takes him for a ducal councillor in Milan; not checked), "sospetti"; 196 "e tu pensi a te de' rimedi a buonora" (word division of the review; the contributor looked at the end of L15a and the start of L16a again and found no sign left out). In 202 L06a "di Dio" is uncertain (perhaps "nidio") and is now a gap.

**Corrections to the earlier readings.** 196: Pavia, not Parma. 202: dated 11 July. 211: the contributor reads 3 June on the back, where we had "[1]4(?)"; the catalogue entry of the sister letters also has 3 June, from the inventory; not compared with the image.

**Not checked.** The images were not opened in the review, neither on 26 December nor for the corrections. No person has checked the signs or the readings.

The sections below, to "Decrypt audit", describe the state of November.

## Material
- Key pair: LXXII 207 (cipher) and 208 ("Decifrato della n. 207", contemporary decipherment).
- Used up for tests: 204/205 (cipher and contemporary clear, test of 6 Nov 2026) and the glosses of 201 (test of 13 Nov 2026). See validation.txt.
- Bare letters read here: 196, 200, 202, 206, 211 (no decipherment on the leaf or filed with it).

## How the key was built
1. 6 Nov 2026: letter table K_T from 207/208 by EM alignment and greedy tuning; tested once on 204 against 205: 0.6018 (best shuffled 0.2281), not validated.
2. 13 Nov 2026: second transcription pass of 207; second test on 201 against its glosses: 0.5088 (best shuffled 0.2832), not validated.
3. 14 Nov 2026: two proposals from Claude Fable 5.2 runs (lots 11 and 12; used as tools, by Brice Dudout's API runs): rule corrections on 207 (fit 0.770, then 0.778), I, the dot, l with small o, crossed equals, B tried as values.
4. 14 Nov 2026 (this proposal, K_HP_v1):
   - the q-like signs of 207 re-examined one by one at 4x: the old token "g" merged a q with barred descender (now G) and a "g" with open lower loop (now 8); against 208, G = o and 8 = e; plain q stays o, and h before e-signs;
   - the five bare letters transcribed again, blind, with the 207 convention (1320 tokens; 90 % token agreement with the earlier pass); "g" there is always the barred q, and the open-loop "g" had been written c;
   - value changes kept only if they did not lower the 207 fit and raised the Italian likelihood of held-out letters (leave-one-letter-out); I = rr and dot = tt kept from the reading (signs absent from 207);
   - fit on 207: 0.8093 (lot 12: 0.7776); lexical coverage of the four unused bare letters 0.374 against 0.122 for the best of 200 shuffled keys.

## Status and limits
- **Not validated.** No HP passage with a clear is left unused, so no fresh measurement exists for this key. The only protocol figure for the system is 0.6018 against 0.2281 (an earlier key). The figures in validation.txt are consistency checks.
- Readings: sure + probable words cover 52-66 % of the decoded letters of the cipher runs (reading/). Remaining limits: 1272 px images (b/6/t, d/b, o/Q), a nomenclator not in the key (B, ⊙, crossed equals, "e d"), ℓ° (probably "che", restored only).
- Not seen: R. M. Comanducci, *Il carteggio di Bernardo Rucellai: inventario* (Olschki 1996), pp. XXIX-XXXI and Appendix III (Rucellai's keys, printed). The key sheet of Rucellai in P. D. Gabbrielli's volume of Dieci keys (no. 14, 1484-85) belongs to another system (the "##" family).

## Prior art
No decipherment of 196, 200, 202, 206 or 211 found (catalogue vetting of 6 Nov 2026; repository searched 14 Nov 2026: no target, PR or issue on these letters except our status notes). Mallett's edition of Lorenzo's Lettere cites only 204-205.

## Decrypt audit, 16 Nov 2026

`research/decrypt_audit` flagged this target: 18 of 30 words depart (60%), one text compared (206). The flag is an
artefact of the audit.

- Check by hand: a decoder written for this check from `key/K_HP_v1.json` (pairs longest first, the two context rules,
  singles) reproduces the six files of `decryption/` exactly, and the "raw decoding" column of the five reading cards
  is the decryption file line for line (the three "(nulls only)" rows of 200 and 202 apart). All 101 words given as
  sure in the cards of 196, 200, 202, 206 and 211 are the letters of the raw decoding, in order; every other unit is
  in { }, [ ] or ‹ ›. Unmarked letter changes: 0.
- Audit artefact 1: the audit applies `K_HP_v1.tsv` sign by sign. It cannot apply the pair rows (`o o` = i, `X o` = r,
  `H P` = null ...) because the transcription separates signs with spaces, nor the context rows (`q before 7` = h,
  `t before o` = ll), so its decrypt of 206 begins "aapdagaaenoua" where the key gives "dagienoua".
- Audit artefact 2: the line labels `L00:` to `L06:` of `transcription/lxxii206.txt` are not stripped, and their L is
  decoded as the sign L (= a); in the reading card the labels `L02` ... of the table are counted as words.
- Audit artefact 3: the card has two columns, the raw decoding and the reading, and both are taken as published text;
  ‹ › is not a bracket for the audit, so the unresolved stretches copied from the raw decoding count as unmarked.
  The 18 departing "words" are 4 labels, 2 raw-decoding cells and 12 units of the rows L01-L04, each next to one
  of these or to a `?` read [che].
- Changed: nothing in the keys, the transcriptions or the cards. Figures after: the same, 18 of 30. The other four
  letters stay outside the audit for the same reasons. Nothing remains unexplained; whether the key is right is a
  separate question (not validated, see Status and limits).

## Transcription doubts

- `[unk:6/b]` and `[unk:A]` (196, L14a) - read: nothing; checked: image seen twice by the contributor only, decode; two signs
- `RR`, `O`, `F` - read: rr, Signori, a name with no value; checked: image seen by the contributor only (ASF server did not answer us), decode; from the sense only

## Remaining gaps

- 41 of 241 cipher words changed, supplied or not read, most in 196 - blocker: illegible; read twice on the images by the contributor
- Values of RR, O and F - blocker: no-key-material; Rucellai's keys are printed in Comanducci 1996, Appendix III, which is not online

## Escalation
- [x] siblings (26 December 2026): the contributor looked at 60 leaves of MAP XLVIII (docs. 65-124, 125, 140); the 13 letters of 1482 in cipher there use the later "##" system, so they give no test for this key. Earlier note: catalogue 2377 lists Rucellai's pieces in MAP XLVIII with glosses on about 60 pages and four filed decipherments; `targets/mediceo1483` found XLVIII 294 (Feb 1485) in another sign family ("##"), so which XLVIII pieces of 1482 are in the HP cipher is not yet known. MAP LXXII 189-215 and XLVIII have not been surveyed sign by sign (validation.txt, point 5). This is the workable route to a fresh test.
- [x] clear-pages: 208 (of 207) used for the key; 205 (of 204) and the glosses of 201 used for the two failed tests.
- [x] known-keys: MAP LXXII 183 (the Milan embassy key of the 1490s, issue #589) compared by sign description only, see Integration check: same family of conventions, not the same key; not tried on the images. Gabbrielli's Dieci key no. 14 (1484-85) is another system (contributor).
- [x] print: Tomokiyo, DECODE and Mallett's edition searched in November, no reading; still to be seen: R. M. Comanducci, *Il carteggio di Bernardo Rucellai: inventario* (Olschki 1996), pp. XXIX-XXXI and Appendix III (Rucellai's keys), not seen.
- [x] key-rebuild: December 2026, v3/key.tsv.
- [x] retry: the five letters read again with the new key; the weak places of 196 and 202 read again on the images (27 December 2026).

## Open avenues

1. Compare the key, and above all F and O, with Rucellai's printed keys (Comanducci 1996, pp. XXIX-XXXI and Appendix III) in a library.

## Integration check (14 Nov 2026)
- Second decoder, written for this check from `key/K_HP_v1.json` (pairs longest first, the two context rules, singles): identical to all six files in `decryption/` (196, 200, 202, 206, 207, 211; 1608 decoded letters).
- Fit on the training pair: 0.800 by my count (1 - Levenshtein / 535 letters of 208, letters only) against the stated 0.8093; the difference is in the normalisation. It is a fit, not a test, as the contributor says.
- The two failed tests (0.6018 and 0.5088) cannot be rerun: the transcriptions of 204, 205 and 201 and the earlier keys are not in the folder. They are published as failed, by the contributor's record.
- Strict shares, recounted from the cards in `reading/` (sure words only; probable, restored and unresolved are holes; an unresolved stretch counted as one word, so the word shares are upper bounds; clear words of the letters not counted):

  | letter | sure / all units | strict word share | sure letters / decoded letters | contributor (sure + probable letters) |
  |---|---|---|---|---|
  | 196 | 32 / 65 | 49.2% | 119 / 333 = 35.7% | 64% |
  | 200 | 16 / 40 | 40.0% | 64 / 166 = 38.6% | 66% |
  | 202 | 5 / 20 | 25.0% | 27 / 130 = 20.8% | 52% |
  | 206 | 25 / 41 | 61.0% | 100 / 188 = 53.2% | 66% |
  | 211 | 23 / 51 | 45.1% | 96 / 272 = 35.3% | 53% |

  All five are far below the 95% bar: read in part at most, and with a key that is not validated the sure words are words the key gives, not a checked reading. `python docs/_check_reading.py rucellai1482`: clean share 0.473, the raw decodings "not a reading".
- Images: the ASF viewer and its IIP server answered on 14 Nov 2026 (`.../map/riproduzione/?id=79608`, 1272 x 1778 px). LXXII 207 recto, cipher lines 0-2 (about 120 signs) compared with `transcription/lxxii207.txt`: all agree except two doubtful shapes (the sign after `6` in L01, written P, has a barred descender; the two signs after `&` in L02, written c c). The five bare letters were not sampled.
- MAP LXXII 183 (issue #589, Andrew Aymeloglu; key sheet "Cifra con Paulantonio Soderini", used in 1494) against K_HP_v1, by the sign descriptions of the two key files only: shared values for two short strokes = a, pi = o, one short stroke = u, o with a lead-in stroke = e, the n sign (= / ÷); different for 9 (null here, r in 183), looped x (u here, x = m in 183), crossed b (s here, l in 183), B (null or a name here, *che* in 183), and the null pair H P has no counterpart in 183. The Medici chancery conventions are shared; it is not the same key. No other target holds these documents (`mazzinghi1478`, `toledo1479`, `mediceo1483`, `pandolfini1514/1515` are other systems or other documents).
- Catalogue: 2350 and 2323 stay (in progress, claimed from this folder).

## 14 Nov 2026 full-texts audit: 207

207 (the key pair) was a document without texts. Its files were in the folder and are now listed: `transcription/lxxii207.txt`, `decryption/lxxii207_v1.txt`, the word table `reading/lxxii207.md`, and the contemporary decipherment `transcription/lxxii208_clear.txt` under `contemporary`. Added: `reading/lxxii207_reading.md` (208 as sentences, with the decoded letters in brackets wherever the decode differs; no word of 208 changed) and `translation_207.md` (full English; `translation.md` had only a summary for 207). State `read`, read from the decipherment of the time; 114 of 119 words of 208 as typed, 5 uncertain there.

Three places where the decode gives better sense than 208 as typed, to look at on the image of 208: *fermo* / decode *fecene* (fece ne quelli segni), *{uscissimo}* / decode *uiscriueno* (che vi scrivemo), *valere* / decode *uedere* (vedere qualche garbuglio). Also *Crediamo che questa alteratione* / decode *credaamo per*: with *per* the sentence joins the one before (non si è sentito bene, crediamo per questa alteratione). Left as typed; the image was not opened in this session.
