# SWET radiogram no. 182, Kopp (Berlin) to Chicherin (Moscow), 4 April 1921

Status: decoded, not read. No write-up.

NARA RG 59, CDF 861.00, M316 roll 41, frame 0794; last 33 groups again at the foot of frame 1066: an American typed copy of the intercept, 190 groups. It is one message of the file catalogued as no. 669. The text is a report on Polish politics and the Riga treaty.

First read by Daniel Bourdeau, 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`). This folder adds a transcription, a decode that can be replayed, and a word-by-word comparison of two readers.

Transcription, decode and reading were made by AI agents (Claude). **No person has checked them.** The state "decoded, not read" is our proposal.

## Why "decoded, not read"

The message passed the criterion set before the decode, but only 70 of 99 words (70.7%) are sure for both readers, under the 80% we ask. The indicator and the order used also disagree (see Key).

The criterion was written and hashed before the decode and measured once. No. 182 **passed** it, the lead only just.

| | Required | No. 182 |
|---|---:|---:|
| Q (known four-letter runs, last 60% of the pairs) | at least 0.85 | 0.915 |
| Lead over the best of 200 random orders (best 0.612, mean 0.502) | at least 0.30 | 0.303 |

`measure.py` repeats the measurement. The threshold inside Q (a run counts when the model has it 8 times or more) was set on 124 published SWET texts before the hash. The hash (SHA-256 `997e80f9bef0df189b468861606a3bdffe00de4e5d5163ead793b7aa4ecca4a0`) covers four messages (nos. 174, 182, 222 and 256) and was not published before the measurement, so the order "hashed, then measured" rests on our own record. Of the four, only no. 182 passed.

## The draft of 22 December 2026 and this folder

| Part of the text | Draft of 22 December 2026 | This folder |
|---|---|---|
| Extent | a few phrases on Polish politics; the rest called garble in the typed copy | running text with gaps, and a class for each of the 99 words |
| Lost group | restored "at position 175" | at its printed place, right after the counter due as 00050 (body place 50) |
| Conflict | конфликт из за пролок[…] польского | конфликт из за проекта сельского [банка] |
| Reform | невозможно проведение его аграрной реформы | невозможно проведение аграрнои реформы; его is not in the decode |

We agree with the draft on the order (006p, "primed form"), the length (890) and Witos. If "position 175" counts body groups, the place of the lost group explains the garble: our replay with the group there gives broken text. The draft may count otherwise.

The draft was not opened before the measurement. The list `messages.json` of the same hunt was, and it names the order.

## Key

- Table: Craig Vander Galien, `targets/swet1921/key.tsv`, unchanged.
- Order 006p, width 26: Craig Vander Galien, `targets/swet1921/pool.tsv` (order bank, from no. 278), unchanged.
- Framing: opener dropped; third digit of the opening ten body groups and the two groups before the last are indicators; no fill.
- Seven service counters are taken out, one every 26 groups: 00025, `??***`, 00075, 00100, 00125, 00150 and 00175. They are not text. `??***` (body field 51) is taken as the counter 00050: it stands in the exact place, and the length 890 is met only so.
- The next group is dots on the sheet. It is kept as five open digits at its printed place. Moving it one or two places on scores slightly better (-2.459 and -2.463 against -2.478) and gives первого letter for letter in word 9, but damages other words. We tried this after the measurement and changed nothing.
- Indicators: **007** twice; the length reads 890 and ?90.

### The indicator and the order do not agree

The printed indicators name order 007 (width 30). We used 006p (width 26). The two were compared:

| | 006p | 007 |
|---|---:|---:|
| Q on the opening 40% of the pairs, before the measurement | 0.848 | 0.489 |
| Four-letter score of the whole decode, reader 2 | -2.49 | -4.22 |

006p gives running Russian, 007 gives none. We do not know why the indicator says 007. The candidate 006p came from the hunt of 22 December 2026, so this choice joins Daniel Bourdeau's ("order 006 (primed form)") and is not independent of it.

`python targets/kopp1921no182/replay.py` gives decryption.txt. The key replay against reading.md is in replay.tsv.

## Two readers

| Words | Sure for both | Probable | Restored | Holes |
|---:|---:|---:|---:|---:|
| 99 | 70 (70.7%) | 3 | 21 | 5 |

- Reader 1 alone: 71 sure, 3 probable, 20 restored, 4 open. Reader 2 alone: 72 sure, 22 restored, 3 open (97 words: it divides some words otherwise). For each word the more cautious class is kept. The last pair (00) is counted as a word and a hole.
- A disagreement is a hole. The sense was not used to choose.
- Reader 2 had the digits, the table and the orders, not reader 1's decode or reading. The two decodes agree on 442 of 445 pairs. The three others (227, 238, 303) come from the foot of frame 1066, which reader 2 did not have. Reader 2 **did not see the image** and worked from reader 1's transcription, so the comparison tests the decode and the word reading, not the digits.
- Both readers are the same model family: a shared error is possible.

## Transcription doubts

Two agents copied the image separately; 187 of 190 fields agree (counters included). The typewriter's 3 and 5 are hard to tell apart; common doubts were classed by the shape of the ink. Then 61 digits of this message were read again blind by two other agents: 5 open digits were filled.

- `1?7?8` (group 5) - read 15758; `3392?` (group 10) - read 33921; `??338` (group 65) - read 3?338; `71?03` (group 125) - read 71603: open at the measurement, filled after it; checked: image, by two blind readers.
- `15758` (group 5) - read: 15758; the list of 22 December 2026 has 15738; checked: image; the blind readers read the fourth digit as 5, probable.
- `08?50`, `?1450`, `8027?` (groups 165, 171, 189) - read: open; frame 0794 has 08250, 81450 and 80277, the foot of frame 1066 has 0?350, 21450 and 80276; checked: both typings.
- `90929` (group 164) - read: third digit from the foot of frame 1066 only; open on frame 0794; checked: both typings.
- `0760?`, `6909?`, `3?338`, `?7?24` (groups 34, 44, 65, 74) - read: open; checked: image; the blind readers did not settle them.
- `7?470` (group 188) - read: open; the list of 22 December 2026 has 79470; checked: both typings; it is an indicator, not text.
- `??***`, `*****` (groups 52, 53) - read: the counter 00050 and one lost group; checked: image, and the length 890.

## Prior work (checked 30 December 2026)

- `held.json` (Daniel Bourdeau, 22 December 2026): the draft compared above.
- No folder or open pull request for no. 182 was found.
- **George Lasry completed the reading on 27 December 2026** (credit list of 30 December 2026, `research/ww1ciphers_lasry_2026-12-30/requests.md`; https://www.ww1ciphers.com/m/9344; site commit f17e5c9eb): 190 groups of 190 on his estimate, order 006 in its primed form, after Daniel Bourdeau's partial reading of 22 December and before our decode of 30 December. The repository's list of 24 December 2026 gave the message as not deciphered there; that was no longer true on the 27th. We had not opened his page on 30 December. Compared after our measure, which stays as it stood: 154 of 190 groups are identical; of the 36 differences most are a 3/5 confusion of the typewriter, and groups 34, 44, 52, 53, 65, 74, 165, 171, 188 and 189 are open for us. 78 of 100 of his words are the same as ours; his text keeps words in square brackets and question marks. None of his words is used in our reading, our counts or our fraction read. Credit order: Daniel Bourdeau's reading of 22 December came first, so profile.json credits George Lasry as verification (a later reading), not as an earlier solution (`research/ww1ciphers_lasry_2026-12-30/credit_order.md`).
- The WWI Cipher Repository page is nara-rg59-m316-r41-0794-unidentified. A page by Oranchak of 21 December 2026 also exists; we did not open it. A page by Oranchak of 21 December 2026 also exists; we did not open it.
- Printed editions (Документы внешней политики СССР, vols. III and IV, and others): **not verified**. We make no claim about them.

## Analysis, not reading

- Karl is probably Charles of Habsburg and his attempt of March 1921 in Hungary; Sapega, Vitos, Skulsky, Stechkovsky and Kukharzhevsky are probably Sapieha, Witos, Skulski, Steczkowski and Kucharzewski. These are our identifications from the names in the text. We did not check them in a source.
- No. 182 of Chicherin to Litvinov, 7 May 1921 (`targets/litvinov1921no182`), is another message.

## Remaining gaps

- words 5 (измюлл), 12 (инзадел), 34 (говева), 92 (ви??и) and 99 (00) - blocker: workable; a second reception or a person's check of the image could settle some of them
- 21 restored and 3 probable words - blocker: workable; the same check

## Escalation

- [x] siblings: SWET table and order 006p taken from published targets
- [ ] clear-pages: no clear copy was looked for
- [x] known-keys: the printed indicators give 007; 006p, from the order bank, gives the text
- [ ] print: not verified
- [x] key-rebuild: not needed
- [ ] retry: after a check of the image by a person
