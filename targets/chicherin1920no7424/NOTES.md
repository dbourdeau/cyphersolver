# Moscow to Berlin, SALAMBO radiograms 7424 (2 November 1920) and 7296 (31 October 1920), Chicherin to Kopp: one key (catalogue 6886 and 6716)

Status: in progress. Key recovered (SALAMBO key 02, width 24); 6886 read in part: 74 of 116 words as received (63.8%), 42 corrected, 0 unread. 6716 decoded, not read: 10 of 35 words as received (28.6%), 24 corrected, 1 unread. Submitted by Bryce Adams with Antigravity (Gemini), issues #4804 and #4933; no person has checked the reading.

[Transcription notes](transcription.md) · ciphertext [6886](ciphertext_6886.txt), [6716](ciphertext_6716.txt) · [key](key.json) · [script](decode.py) · output of the key [6886](decryption_6886.txt), [6716](decryption_6716.txt) · words [6886](reading_6886.tsv), [6716](reading_6716.tsv) · [reading](reading.md) · [English](translation.md)

## The documents

Both are in the Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, Moscow (msp) to Berlin (pos), addressed *berlin unter den linden 11 kopp*.

- **6886**, Chicherin's 7424 of 2 November 1920, [PDF pp. 5-6](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=5) (ff. 705-706): Toruń 2301, received 3 November at 19:04 by Grajkowski, Moscow radio 296, indicator *salambo nol dva sem piat dva* (02752), closing `02752 2 november 1920 7424 tschitscherin ar`.
- **6716**, Chicherin's 7296 of 31 October 1920, [PDF p. 14](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=14) (f. 714): Toruń 2241, received 2 November at 09:45, Moscow radio 289, indicator *salambo nol dva dva dva dva chest* (02226), closing `02226 31 october 1920 nummer 7296 - tschitscherin ar`. The text is signed Yakubovich.

The two share the key prefix 02 and one column order, so they are one folder (one key, one entry). The neighbouring Chicherin wires of 2 November, `chicherin1920no7422` and `chicherin1920no7423`, have other keys; their PRIOR_ART.md files say 7424 had no usable reading before this one.

## Key

`key.json`. Single columnar transposition, width 24; the last row is short (752 = 24 × 31 + 8, 226 = 24 × 9 + 10), the first columns are the long ones. Sending slot of each column, from 0: `2 17 7 18 8 5 10 0 20 3 14 1 15 6 21 19 9 4 16 13 23 22 11 12`. `python decode.py` writes the two outputs and recounts the two ledgers. The order is in no key file of the repository (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 18-30 on the copy of 6886 made without the key gave all 24 columns at width 24 (+1.01 a letter; every other width negative); 0 of 10,000 random keys and 0 of 10,000 shuffles with the same mask as high, and no swap or insert improves. The same order, unchanged, gives the Broido request on 6716, a second telegram: that is the control that could have failed. Review: our own script gives the issue's two outputs letter for letter.

## Reading

6886: Eiduk reports that the German government, to keep up the winter evacuation of prisoners of war across the Baltic, asks for an icebreaker to sail under the German flag and to be returned in the spring; Chicherin doubts it because of the Entente's control of German tonnage under the Treaty of Versailles (a discrepancy between flag and owner would be a serious offence in maritime law) and asks Kopp to discuss it with the German government and get its decision.

6716: Broido, son of a staff member and a Red cadet, asks to go to Germany on a month's leave; a guarantee is needed that he will come back to the military courses; will Kopp stand surety? Signed Yakubovich.

Counting rule as in kopp1920no745: a word counts only when the key output gives all its letters; a corrected or supplied letter makes a hole. Most holes of 6886 are one Morse or hand slip (s for h, u for v). 6716 lost line 2 to interference.

## Transcription doubts

- The re-check with the key known changed 8 letters of 6886 and 5 of 6716 (listed in transcription.md). The review compared p. 5 with the scan: the q/g distinction of this clerk is plausible as stated; in the group the issue gives as `noytk` the sheet has `neytk` (e), which the key gives as *reshenie*; the review uses the sheet's letter.
- Issue #4933 (29 Dec 2026): ten more letters of 6886 changed by the contributor with the key known. The review saw all ten on the scan (pp. 5-6), and they raise the count from 67 to 74 of 116 words. Five proposed letters taken from the clerk's small upper variants are not counted (transcription.md gives the reason).
- On p. 14 the group the issue gives as `oolra` looks like `odra` on the sheet; the key needs five letters there.

## Remaining gaps

- 42 corrected and 0 unread words of 6886, 24 and 1 of 6716 - blocker: workable; a blind re-reading of the places on the scan and a reader of period Russian.
  George Lasry's readings (m/15628, m/15629; checked 30 Dec 2026) make the same corrections for 6886 and do not close the gap. For 6716 they rest partly on a different transcription (nstdp kept twice), so a blind re-reading of lines 3-5 of 6716 on the scan is still owed.
- Line 2 of 6716 (40 cells) - blocker: illegible; interference, only a few strokes.
- The ten letters of the clerk's marked gap in 6886 - blocker: illegible; no second copy known.

## Escalation

- [x] siblings: Chicherin 7422 and 7423 of the same day have other keys; 6716 of 31 October shares this one and is read with it.
- [x] known-keys: compared with the repository's key files; no match.
- [x] key-rebuild: ciphertext-only fit at width 24 on 6886 (contributor).
- [ ] print: *Dokumenty vneshnei politiki SSSR* III and German files on the prisoner-of-war transports (Eiduk) not searched.
- [ ] retry: blind re-reading of the corrected places on the scan.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, key 02, reading and translation (issue #4804, CC BY 4.0); re-reading of 6886 on the scan (issue #4933, CC BY 4.0). Daniel Bourdeau: catalogue 6886 and 6716.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- ww1ciphers m/15628: https://www.ww1ciphers.com/m/15628 (Groups read: site 150 of 171 (first reading in site commit 2ddd194d3 2026-12-29 15:31:11 ); Cyphersolver: CS 74/116 words (64%)). Credit asked: Bryce Adams (key 02 and first reading, 28 Dec 2026); George Lasry (extended reading, 29 Dec 2026)
- ww1ciphers m/15629: https://www.ww1ciphers.com/m/15629 (Groups read: site 0 of 78 (first reading in site commit ); Cyphersolver: CS 10/35 words, "decoded, not read"). Credit asked: Bryce Adams (key 02, 28 Dec 2026); George Lasry (first reading, Dec 2026)

## Verification of George Lasry's readings (30 December 2026)

Both readings were checked word by word against the output of key 02 on our transcriptions (`decode.py --check`).

- **6886 (m/15628).** His 116 words are our ledger's readings word for word. The 42 words we count as holes carry
  the same corrections in his reading (s/h, u/v, lost cells), and the key does not give them, so 0 are verified. His
  "none unread" counts corrected words as read; this target's rule does not.
- **6716 (m/15629).** His transcription differs from ours: `nstdp` is kept twice and lines 3-5 have other letters.
  - Rejected: отсутствует, наверно остался, его … бегство and Германии, which conflict with our key output.
  - Plausible: 14 other words, our own corrections or words that need lost cells.
  - Verified: 0.
- **Counts.** Unchanged: fraction_read 0.637931, class "read in part", 6886 "read in part", 6716 "decoded, not read".
- **Files.** [lasry_verification.tsv](lasry_verification.tsv) and [lasry_verification.md](lasry_verification.md).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Georgy Chicherin, Moscow, to Viktor Kopp, Berlin, 31 October 1920](https://www.ww1ciphers.com/m/15629). 40% of the words of his text stand without brackets. Our own key on our own transcription gives 22% letter for letter. State kept.
