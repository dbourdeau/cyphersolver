# Four Series G radiograms intercepted in Ukraine, 1922

Status: read in part.

The number n from 001 through 900 represents the two letters at the row and column of n−1 in a row-major 30-by-30 square. Six digits contain two such numbers. The alphabet follows the Polish analysts’ gloss on no. 32/ch. The extreme tail was partly inferred on no. 30/ch. The sign transcribed э often divides words. The four telegrams share this one key, so they share this folder (submitted as `shklyar1922` in #1868 and renamed after the key). The 1920 NATISK radiograms of the same Polish files use a different table and are in `natisk1920`.

| Catalogue | Date | Correspondents | Cipher words read | Contents |
|---|---|---|---:|---|
| 6959 | 4 Feb 1922 | Mark Shklyar → Revolutionary Military Council member Degtyarev | 153 of 243 | Shklyar asks Degtyarev to replace Dybenko and the divisional chief of staff. He asks for an urgent reply by radio. |
| 6960 | 26–28 Jan 1922 | Kyiv report, UKR → RAK, signatories uncertain | 45 of 117 | The military and civil departments’ losses are valued in rubles. The report says equipment and clothing were valued at the latest Kyiv market prices. |
| 6962 | Feb 1922, probably before 20 Feb | Red Cossack corps, Primakov in signature block → station and divisional officials, via Lwów | 226 of 412 | Seed-grain and food trains bound for the RSFSR are being robbed in transit. The order calls for guards, three-person commissions at junctions and a report by 20 February. |
| 6963 | Early 1922, relay on day 10 | RAT station → recipient unidentified, Division 15 commander mentioned | 20 of 54 | The writer complains of unfit replacements, uniforms and the absence of free rations. He asks the commander of Division 15 to issue instructions. |

In all, 444 of 826 cipher words are read (53.8%), with the 107 verified words of George Lasry's readings (30 Dec 2026, see below; before them 337 of 814, 41.4%). Each exact word is one read word; the other deciphered letters count as one hole per L letters in each run, rounded, where L is the mean length of the telegram's exact words (the divider э is not counted). `replay.py` measures these figures and checks them against profile.json.

## Verification

The gloss on no. 32/ch reproduces 25 calibration values and eight separate letter pairs on its final line. The final pages of 6959, 6960 and 6962 and the last four lines of 6963 retain intelligible passages. On blind samples from 6960, 6962 and 6963 the true alphabet beat all 500 permuted alphabets. The complete corrected copies of 6962 and 6963 also beat all 500. The phrases selected after reading are descriptive checks.

Run `python3 targets/seriesg1922/replay.py` from the repository root. Run `python3 targets/seriesg1922/check_blind.py` to compare the independent numerical transcriptions with random keys. The local freeze has no external timestamp.

The 119 words for 6959 include one disputed segmentation (столь). The stricter alternative is 118. For 6962 the first two glossed rows are excluded. The complete re-collated final page gives примаков. The earlier copy left a divider after примак.

## Transcription doubts

- 6959, p. 72, row 13 — read: ------; checked: image, decode, independent transcription; A dash occupies the third group position. No digits have been supplied. On p. 73 the copyist wrote 163 over the last triple of 162366. The edition follows that correction.
- 6960, pp. 81–82 — read: ambiguous digits as transcribed; checked: image, decode, independent transcription; The independent copy differs in fourteen of 102 sampled body groups. It supports the market-price note. Several estimates and the signatures remain damaged.
- 6962, pp. 106–110 — read: 082250 and 486338, among the recollated groups; checked: image, decode, independent transcription; Raised 8 has two small lobes above the baseline. The first groups give ВЦИК and семз[ерн] where the Polish analysts annotated the same letters. The typescript gives only five digits in 40934. All changed fields are listed in collation.tsv.
- 6963, p. 120 — read: 084326, 133801, 858758; checked: image, decode, independent transcription; The raised 8 recurs in the request to the division commander. Ambiguous digits under ink strokes and dots remain masked. The lower four lines survive independently of the missing opening.

## Remaining gaps

- Digits under pencil strokes, ink dots and typescript damage, and the signatures of the 6960 losses report - blocker: illegible; checked on the scans with the independent transcriptions; the digits cannot be told apart.
- The missing opening of 6963 - blocker: needs-physical-access; the sheet with the opening is not in the scanned file; only the archive could hold it or another copy.
- George Lasry's words where our deciphered letters differ from his (218 in lasry_verification.tsv) - blocker: illegible; mostly digits where his transcription differs from ours (e.g. 6963 783691/793691, 084326/094326, 133801/133901); his readings make sense there, which suggests some of our digits are misread, but they were not re-collated against the scans in this pass, so they are not counted.
- Letter pairs at the extreme end of the alphabet (inferred on 6959) - blocker: too-short; these pairs occur neither in the gloss on no. 32/ch nor often enough in four telegrams to fix them; where the sense suggests a value it is supplied in brackets and counted as a hole.

## Escalation

- [x] siblings — Compared no. 32/ch and the four subsequent bodies.
- [x] clear-pages — The running gloss on 32/ch and the annotations on the first surviving lines of 6962 supplied calibration.
- [x] known-keys — Checked the grid against the period annotations, retaining the provisional divider.
- [x] print — Compared the documentary collections and phrase searches in PRIOR_ART.md.
- [x] key-rebuild — Eight final-line digraph correspondences on 32/ch test the reconstructed order separately from calibration.
- [x] retry — Re-read all five sheets of 6962 and the whole of 6963 from the images and applied the same alphabet.

## Source

The archive, shelfmarks, scan links, page ranges and PDF digests are listed in [sources.tsv](sources.tsv). The Russian editions and English translations are under [telegrams](telegrams/). Brackets mark conjectural letters, words and expansions. A bare ellipsis marks damage of unknown extent.

Polish radio-intelligence personnel supplied the intercepts and the gloss on no. 32/ch. Daniel Bourdeau catalogued and vetted the targets; Marek Grajek described the collection. AI tools (Codex, Claude, Gemini) were used under Craig Vander Galien's direction; responsibility rests with him. Please credit him for these readings.

## Key replay (11 Dec 2026)

`replay.py` also holds the adapter for `python docs/_replay.py seriesg1922` (Cyrillic transliterated; the divider sign passed over). Of 669 words of the four readings, 394 are exactly the key's output and 163 are marked; 78 differ without a mark: telegraphic punctuation words (зпт, тчк, скб) that the readings leave out, and slips corrected without brackets, mostly in 6962 (`replay.tsv`). The readings were not changed. Until they mark these places, the checker's key-replay item stays open.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our counts are raised only by the words of his that we verified (next section).

- Document 6959 = ww1ciphers m/2448: https://www.ww1ciphers.com/m/2448 (Read: ww1ciphers 363 of 374 code groups with a value (reading with 2 gaps); Cyphersolver 119 of 252 words (NOTES.md)). Credit asked: Craig Vander Galien, table/key and first reading (Cyphersolver, 11 December 2026); George Lasry, fuller reading (ww1ciphers, first 2026-12-26)
- Document 6960 = ww1ciphers m/2449: https://www.ww1ciphers.com/m/2449 (Read: ww1ciphers 217 of 231 code groups with a value (reading with 2 gaps); Cyphersolver 38 of 117 words (NOTES.md)). Credit asked: Craig Vander Galien, table/key and first reading (Cyphersolver, 11 December 2026); George Lasry, fuller reading (ww1ciphers, first 2026-12-26)
- Document 6962 = ww1ciphers m/2450: https://www.ww1ciphers.com/m/2450 (Read: ww1ciphers 591 of 653 code groups with a value (reading with 7 gaps); Cyphersolver 165 of 391 words (NOTES.md)). Credit asked: Craig Vander Galien, table/key and first reading (Cyphersolver, 11 December 2026); George Lasry, fuller reading (ww1ciphers, first 2026-12-26)
- Document 6963 = ww1ciphers m/2451: https://www.ww1ciphers.com/m/2451 (Read: ww1ciphers 69 of 73 code groups with a value (reading with 6 gaps); Cyphersolver 15 of 54 words (NOTES.md)). Credit asked: Craig Vander Galien, table/key and first reading (Cyphersolver, 11 December 2026); George Lasry, fuller reading (ww1ciphers, first 2026-12-26)

## Verification of George Lasry's readings (30 December 2026)

His readings of the four telegrams (ww1ciphers m/2448-2451, copied in ww1ciphers_lasry.md) were aligned letter by
letter with our deciphered streams: our transcription (frozen/) through the square (frozen/key.json), nothing taken
from his digits. A word of his counts when every letter of it is our letter at that place, inside one counted stream,
with no divider or unreadable group inside and no overlap with our own exact words; a word of one or two letters also
needs a read neighbour joined to it. Rows: lasry_verification.tsv; summary: lasry_verification.md; merged readings:
telegrams/<doc>/reading_lasry.md (with translation_lasry.md).

| Telegram | Ours before | His words | Verified (key) | Plausible | Not counted | Ours after |
|---|---:|---:|---:|---:|---:|---:|
| 6959 | 119 of 252 | 209 | 34 | 0 | 64 | 153 of 243 |
| 6960 | 38 of 117 | 158 | 7 | 2 | 116 | 45 of 117 |
| 6962 | 165 of 391 | 319 | 61 | 8 | 92 | 226 of 412 |
| 6963 | 15 of 54 | 28 | 5 | 1 | 14 | 20 of 54 |

fraction_read 0.414 -> 0.538; class stays "read in part" (no telegram reaches 95%). The verified words are counted
through telegrams/<doc>/lasry_words.tsv, which replay.py now reads beside strict_words.tsv. Most of what he reads and
we do not rests on digits where his transcription differs from ours; those words were not counted (Remaining gaps).

## Reported, not checked (issue #4163, 26 December 2026)

syberfisherman reports 113 digit corrections on 6959, 6960, 6962 and 6963 and a share of 67.2% with them (41.4% before). The report's DOI did not open on 26 or 30 December. Needed: the table of corrections with what the scan shows, the list of the 498 words counted without corrections, and the script of the controls. Nothing of it is counted here. The issue was closed for want of a reply and can be reopened.
