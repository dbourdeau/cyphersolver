# SWET radiogram no. 174, Kopp (Berlin) to Chicherin (Moscow), 2 April 1921

Status: decoded, not read. No write-up.

NARA RG 59, CDF 861.00, M316 roll 41, frame 0788, fourth message: an American typed copy of the intercept, 126 groups. It is one message of the file catalogued as no. 669. The text reports to Chicherin on the revolutionary movement in Germany.

First read by Daniel Bourdeau, 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`). This folder adds a transcription, a decode that can be replayed, and a word-by-word comparison of two readers.

Transcription, decode and reading were made by AI agents (Claude). **No person has checked them.** The state "decoded, not read" is our proposal.

## Why "decoded, not read"

The message failed the criterion set before the decode, and only 55 of 70 words (78.6%) are sure for both readers, under the 80% we ask.

The criterion was written and hashed before the decode and measured once. No. 174 **failed** it: Q is high enough, the lead is not.

| | Required | No. 174 |
|---|---:|---:|
| Q (known four-letter runs, last 60% of the pairs) | at least 0.85 | 0.861 |
| Lead over the best of 200 random orders (best 0.623, mean 0.503) | at least 0.30 | **0.238** |

`measure.py` repeats the measurement. The threshold inside Q (a run counts when the model has it 8 times or more) was set on 124 published SWET texts before the hash. The required lead asked for a Q above the median of those texts (0.880). That is a defect of our criterion, not an excuse: the criterion was not changed, and the failure stands. The hash (SHA-256 `997e80f9bef0df189b468861606a3bdffe00de4e5d5163ead793b7aa4ecca4a0`) covers four messages (nos. 174, 182, 222 and 256) and was not published before the measurement, so the order "hashed, then measured" rests on our own record. Of the four, only no. 182 passed.

## The draft of 22 December 2026 and this folder

| Part of the text | Draft of 22 December 2026 | This folder |
|---|---|---|
| Extent | the whole text, "apart from one doubtful number"; no transcription, no marks for damaged words | the groups, the decode, and a class for each of the 70 words |
| Opening word | пкод | прод (sure for both readers) |
| Before "Германии" | в, unmarked | a hole: ?7 |
| Nos. of the telegrams | сто шестьдесят один, шифровка Коминтерна | the key gives сто шестьдесят и одна шифровка: 160, then "one cipher telegram" |
| "движение ... нужно" | движение уже нужно | движение нужно; уже is not in the decode |
| Number of the earlier radio | 1068(?) | тысяча пятьсот [семнадцать], 1517; the last word is restored |

We agree with the draft on the order (081), the length (576), the fill (4) and the rest of the text.

The draft was not opened before the measurement. The list `messages.json` of the same hunt was, and it names the order.

## Key

- Table: Craig Vander Galien, `targets/swet1921/key.tsv`, unchanged.
- Order 081, width 22: found by search on no. 322 by Brice Dudout, with Claude agents, 18 December 2026 (`targets/swet1921`, wires.json and profile.json). `targets/brodowski1921no581` and `targets/kopp1921no205` name Craig Vander Galien for it; the record in `targets/swet1921` is followed here.
- Framing: opener dropped; third digit of the opening ten body groups and the two groups before the last are indicators; terminal fill of 4 digits dropped.
- Four service counters are taken out: 00025, 00050, 00075 and 00100. They are not text.
- Group 16 (body group 15) is taken out as well: it is struck out on the sheet. The length 576 with a fill of 4 is met only without it. Reader 2 tried each of the 120 places for one surplus group; this one scores best (four-letter score -2.545, the next -2.592).
- Indicators: 081 twice; the length reads 5?6 twice, and the body has 576 digits after the fill.

`python targets/kopp1921no174/replay.py` gives decryption.txt. The key replay against reading.md is in replay.tsv.

## Two readers

| Words | Sure for both | Probable | Restored | Holes |
|---:|---:|---:|---:|---:|
| 70 | 55 (78.6%) | 7 | 7 | 1 |

- Reader 1 alone: 56 sure, 6 probable, 8 restored. Reader 2 alone: 61 sure, 1 probable, 7 restored, 1 open. For each word the more cautious class is kept.
- A disagreement is a hole. The sense was not used to choose.
- Reader 2 had the digits, the table and the orders, not reader 1's decode or reading. The two decodes agree on all 288 pairs. Reader 2 **did not see the image** and worked from reader 1's transcription, so the comparison tests the decode and the word reading, not the digits.
- Both readers are the same model family: a shared error is possible.

## Transcription doubts

Two agents copied the image separately; 124 of 126 fields agree (counters included). The typewriter's 3 and 5 are hard to tell apart; common doubts were classed by the shape of the ink. Then 36 digits of this message were read again blind by two other agents: 10 open digits were filled.

- `?6370` (group 8) - read 26370; `7?744` (group 33) - read 72744; `92?12` (group 38) - read 92912; `447??` (group 61) - read 4479?; `946?1` (group 94) - read 94651; `3405?` (group 99) - read 34059; `?3?53` (group 102) - read 13053; `55?27` (group 103) - read 55727; `244?5` (group 106) - read 24425: open at the measurement, filled after it; checked: image, by two blind readers.
- `?4728`, `49?21`, `912?3`, `4479?` (groups 19, 45, 59, 61) - read: open; checked: image; the blind readers did not settle them.
- `84?04` (group 10) - read: open; checked: image; the open digit is an indicator, not text.
- `253?6` (group 124) - read: open; the list of 22 December 2026 has 25356; checked: image; it is an indicator, not text.
- `10558` (group 40) - read: 10558; both blind readers read the third digit as 3, probable, not sure; checked: image. By the rule fixed before their answers were opened the digit stays. A 3 would give об (13) and необходимости letter for letter in word 50, which is therefore given as restored.
- pairs 39, 85 and 90 in words 8, 14 and 64: the blind readers read the same digits (the 5 of 85 with low confidence); checked: image, decode. The words are restored, the digits are not changed.

## Prior work (checked 30 December 2026)

- `held.json` (Daniel Bourdeau, 22 December 2026): the draft compared above.
- No folder or open pull request for no. 174 was found.
- The WWI Cipher Repository has a page for the message (nara-rg59-m316-r41-0788-4-unidentified); the repository's list of 24 December 2026 gives it as not deciphered there. We did not open it.
- Printed editions (Документы внешней политики СССР, vols. III and IV, and others): **not verified**. We make no claim about them.

## Analysis, not reading

- The movement is probably the March rising of 1921 in Germany, and "Tseka" the central committee of the German party. Mikhalsky is only a name in the text. We did not check these in a source.
- The number 1517 is far from the numbers of this series (174 on the same day). Its last word is restored, and we do not explain it.

## Remaining gaps

- word 9 (?7) - blocker: workable; a second reception or a person's check of the image could settle it
- 7 restored and 7 probable words - blocker: workable; the same check

## Escalation

- [x] siblings: SWET table and order 081 taken from published targets
- [ ] clear-pages: no clear copy was looked for
- [x] known-keys: the printed indicators give order 081
- [ ] print: not verified
- [x] key-rebuild: not needed
- [ ] retry: after a check of the image by a person
