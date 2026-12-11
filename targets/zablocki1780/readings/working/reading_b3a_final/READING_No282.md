# Reading of No 282 (Bernard Zabłocki, Berlin, 25 Aug 1792)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

Source: cipher despatch in AGAD, Zbiór Popielów 14, as transcribed in `<workdir>/zablocki1780/stamp_read_b3_zab_read_b3_w1_113959/CIPHER_No282.txt` and decoded in `<workdir>/zablocki1780/stamp_decode_b3_fix2_114612/DECODE_No282.txt` with key v6.3 (`key_v6_3.tsv`). No clear copy of this despatch is known to this project; this is a first reading. The key was recovered by AI tools and no person has checked each group by hand; the same holds for this reading. No outside source was consulted for it.

**How to read the text.** Plain words rest on key values of status S or P. A word followed by ° contains one group read with a tentative (T) key value (°° = two). `<word?|code>` is a guess for a group that has no key value or is doubtful in the transcription: it is not a reading. `<word??|code>` is a guess from the sentence where the key's alphabetical order only roughly agrees. `<word?|Tcode>` replaces a T value that breaks the sense. `[code]` is a group left open; `[?code]` a doubtful group left open. «x» is a decoded value kept as it stands because it gives no word; ‡ marks an S/P value that breaks the sense (listed in the notes). Letters in square brackets, as in mora[le], are supplied by the editor. `{…}` is clear text in the original that was not transcribed (section 4). `[--]` is a dash written in the line which the decode counts as a group; it is carried as an open group so that the counts agree. Punctuation groups are set by sense; quotation marks stand where the key gives them. Spelling follows the key (étoit, tems, connoissance). Capitals and accents on names are editorial.

## 1. French text

`[s383R]` Mr le marquis° Luchesini est déjà parti de Berlin <mardi?|376> dernier et ne s'est arrêté° ici en tout que <24?|3426> <heure?|T21>s. Mr Buchholtz° m'a dit aussi par occasion que Luchesini iroit à Pyrmon°[t], je crois cependant plutôt qu'il est allé° en droiture trouver sa Majesté le Roi de Prusse. {…}

## 2. English translation

Same gaps and the same tags as the French; the word inside a tag is the English for the guess. T marks (°) are not repeated in the English.

The Marquis Lucchesini already left Berlin last <Tuesday?|376>, and stopped here in all only <24?|3426> <hour?|T21>s. Mr Buchholtz also told me in passing that Lucchesini would go to Pyrmont; I rather believe, however, that he has gone straight to find His Majesty the King of Prussia. {…}

## 3. Counts

Counted by `build.py` from the transcription, the key and the tagged text; the first two lines were checked against `COVERAGE.tsv` of the decode and agree.

- Groups in cipher: 68. Punctuation and paragraph marks: 3. Word groups: 68 - 3 = **65**.
- Check: S 51 + P 6 + T 6 + no key value 2 + doubtful in the transcription 0 = 65 (= 65).
- Read from S/P key values: 51 + 6 = **57** of 65 = 87.7%. Of these, 0 place(s) in the French text carry ‡ (value breaks the sense; a place can cover more than one group).
- T (tentative) values used: **6** of 65 = 9.2%. Kept as decoded (°): 5. Replaced by a guess (`|T…` tags): 1. 5 + 1 = 6.
- Gaps (no key value or doubtful): 2 + 0 = **2** of 65 = 3.1%.
  - Bounded guesses, key order and sentence agree (B): 2.
  - Sentence guesses, key order only approximate (W, shown with ??): 0.
  - Doubtful groups where the key value of the digits as read fits (D): 0.
  - Doubtful groups read with one digit changed (D2): 0.
  - Guesses in all: 2 + 0 + 0 + 0 = **2**.
  - Left open: 0 in the sentence + 0 opening/closing groups = **0**.
  - Check: 2 + 0 = 2 (= 2).
- None of the 2 guesses is counted as read. Read on S/P alone: 57/65 = 87.7%. With T: 63/65 = 96.9%. If every guess were right: 65/65 = 100.0%.
- This is not the project's "read" bar: that needs a measured share of tokens read as sense, which was not measured here.

### Guesses and their bounds (B, W, D2)

Neighbours are taken from `key_v6_3.tsv` in code order (H to Y run from 1 to about 1776; A to G from 1806 to about 3334; numbers above 3400). T neighbours can themselves be wrong, so the nearest S/P neighbours are given too.

| group | guess | class | times | nearest valued code below | nearest valued code above | nearest S/P below | nearest S/P above | remark |
|---|---|---|---|---|---|---|---|---|
| 376 | mardi | B | 1 | 375 Maréchal (T) | 377 mari- (S) | 374 marche (P) | 377 mari- (S) | also No 274 and No 270 in batch 2 |
| 3426 | 24 | B | 1 | 3423 21 (T) | 3427 25 (P) | 3416 15 (P) | 3427 25 (P) | number run: 3416 = 15, 3427 = 25; also No 248 in batch 1 and No 265 in batch 2 |

### Doubtful groups taken at the key value of the digits as read (D)

None.

### Groups left open

None.

## 4. Clear passages in the original (not transcribed)

Opening words as recorded in the header of the transcription file. These passages were not transcribed and are not part of this reading.

- s383 R, from line 05, straight after one cipher group (a full stop): 5 lines of French in clear, signed "Zablocki". Opening words as recorded: "J'ose me referer entierement sur mon rapport a Monsieur le Vice Chancelier Chreptowicz et je suplie meme Votre Majeste instamment ...".
- Not transcribed. It is shown as `{…}` in the text above.

## 5. Notes

**What the text says (people, places, events).**
- Four lines of cipher, then clear text (section 4).
- Lucchesini left Berlin "last Tuesday" (bounded guess; by the editor's reckoning 21 August 1792, not checked) after stopping 24 hours in all (number a bounded guess, hours a T replacement).
- Buchholtz said in passing that Lucchesini would go to Pyrmont (spelt -p- -y- -r- mon-). Zabłocki thinks he went straight to the King of Prussia.

**Places where the decode looks wrong (candidates for key review).**
- 21 "-eu-" (T), s383R02: "24 ..-s": *heure*, as in No 279 ("6 heures").
- 136 "-mis-" (T): marqu-is, *-is* again.
- 457 "mon-" (T): -p- -y- -r- mon-: fits Pyrmont, the final t not written.
- 2064a "allé-" (T), s383R04: "il est allé" fits.
- 3426, s383R02: 24 by the number run (3416 = 15, 3427 = 25), as in No 248 of batch 1 and No 265 of batch 2. The transcription notes that the 2 and 6 are joined.
