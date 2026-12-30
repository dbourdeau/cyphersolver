# SWET radiogram no. 256, Kopp (Berlin) to Chicherin (Moscow), 18 April 1921

Status: decoded, not read. No write-up.

NARA RG 59, CDF 861.00, M316 roll 41, frame 1066, second message on the frame: an American typed copy of the intercept, 100 groups. It is one message of the file catalogued as no. 669. The body is addressed to Lezhava and signed Stomonyakov (the signature is restored).

Transcription, decode and reading were made by AI agents (Claude). **No person has checked them.** The state "decoded, not read" is our proposal.

## Why "decoded, not read"

The criterion was written and hashed before the decode and measured once. No. 256 **failed** it.

| | Required | No. 256 |
|---|---:|---:|
| Q (known four-letter runs, last 60% of the pairs) | at least 0.85 | 0.862 |
| Lead over the best of 200 random orders (best 0.622, mean 0.493) | at least 0.30 | **0.240** |

`measure.py` repeats the measurement. The threshold inside Q (a run counts when the model has it 8 times or more) was set on 124 published SWET texts before the hash. The required lead asked for a Q of about 0.92, above the median of those texts (0.880). That is a defect of our criterion, not an excuse: the criterion was not changed, and the failure stands. The hash (SHA-256 `997e80f9bef0df189b468861606a3bdffe00de4e5d5163ead793b7aa4ecca4a0`) was not published before the measurement, so the order "hashed, then measured" rests on our own record.

What supports the decode: the indicators printed in the message give order 039 and length 460 twice each, the body has exactly 460 digits, and nothing was fitted.

## Key

- Table: Craig Vander Galien, `targets/swet1921/key.tsv`, unchanged.
- Order 039, width 30: smadrigalb, PR #3909. It is used as published. This folder changes nothing in the four radiograms of that PR (chicherin1921no115, chicherin1921no181, kopp1921no193, kopp1921no639).
- Framing: opener dropped; third digit of the first ten groups and the two groups before the last are indicators; no fill.
- Three service counters are taken out: 00025, 06050 and 00075. They come every 26 groups and are not text. 06050 is the counter 00050 mistyped: it stands in the exact place, and the length 460 is met only without it.

`python targets/swet1921no256/replay.py` gives decryption.txt. The key replay against reading.md is in replay.tsv.

## Two readers

| Words | Sure for both | Probable | Restored | Holes |
|---:|---:|---:|---:|---:|
| 51 | 40 (78.4%) | 2 | 7 | 2 |

- Reader 1 alone: 40 sure, 2 probable, 9 restored. Reader 2 alone: 43 sure, 1 probable, 6 restored, 1 open. For each word the more cautious class is kept.
- A disagreement is a hole. The sense was not used to choose: words 48 and 49 stay open.
- The second reader had the digits, the table and the order, not the first reader's decode or reading. The two decodes agree on all 230 pairs. The second reader **did not see the image** and worked from the first reader's transcription, so the comparison tests the decode and the word reading, not the digits.
- Both readers are the same model family: a shared error is possible.

## Transcription doubts

Two agents copied the image separately; 97 of 100 groups agree. The typewriter's 3 and 5 are hard to tell apart; common doubts were classed by the shape of the ink, then 24 digits of this message were read again blind by two other agents.

- `4?680` (group 1) - read: 42680 in both copies, both unsure; checked: image; the opener is not enciphered text.
- `89134`, `47037`, `20957` (groups 4, 5, 86) - read: 3, 3 and 5 where the copies differed (3 or 5); checked: image, decode.
- `?0308` (group 44) - read: 5 in both copies, both unsure; checked: image, decode; the blind readers did not settle it. A 5 would give ть in word 40. The digit stays open.
- `48557` (group 81), `05651` (group 91) - read: fourth digit open at the measurement; checked: image; both blind readers read 5 and were sure. Words 21 and 34 depend on it and are only probable.
- `93580`, `83599` (groups 98, 99) - read: 5; the list of 22 December 2026 has 93380 and 83399; checked: image; with 5 both indicators repeat.

## Prior work (checked 30 December 2026)

- `research/hunt_2026-12-22/nara_other` (Daniel Bourdeau) lists the message with its frame, date and correspondents and calls it not read. Order 039 was not in its bank of orders.
- **George Lasry read this message first.** Credit list of 30 December 2026 (`research/ww1ciphers_lasry_2026-12-30/requests.md`, https://www.ww1ciphers.com/m/9400): reading on ww1ciphers.com, 27 December 2026, site commit f17e5c9eb, with the SWET table of Craig Vander Galien. Our decode is of 30 December 2026, so ours is the later one. We had not found his reading on 30 December (the line below was true of our own folders, not of his site). Compared after our measure, which stays as it stood: of 100 groups, 88 are identical, and of 12 differences eight are a 3/5 or a 4/3 confusion of the typewriter (his 66330, 32444, 49341, 21399, 04328, 30994, 15345, 45020 against our 66550, 52444, 49541, 21599, 04528, 50994, 15545, 43020); groups 98 and 99 are 93380 and 83399 for him, 93580 and 83599 for us (read: 5, both indicators repeat); groups 1 and 44 hold a `?` for us. Of 51 words, 47 are the same; he writes сообщили where we have сообщали, and he gives кабель and предложения (the two holes of our words 48 and 49) and a closing group of words we do not have. None of his words is used in our reading, our counts or our fraction read.
- Apart from his, no folder, catalogue entry, `held.json` record or open pull request has a reading of no. 256.
- The WWI Cipher Repository has a page for the message (nara-rg59-m316-r41-1066-2-unidentified). We did not open it.
- Printed editions (Документы внешней политики СССР, vols. III and IV, and others): **not verified**. We make no claim about them.

## Analysis, not reading

- Lezhava is probably A. M. Lezhava of the Commissariat of Foreign Trade, and Stomonyakov probably B. S. Stomonyakov of the Berlin trade office. These are our identifications from the names in the text. We did not check them in a source.

## Remaining gaps

- words 48 and 49 (кабель, предремония) - blocker: workable; a second reception or a person's check of the image could settle them
- 7 restored and 2 probable words - blocker: workable; the same check

## Escalation

- [x] siblings: SWET table and order 039 taken from published targets
- [ ] clear-pages: no clear copy was looked for
- [x] known-keys: the printed indicators give order 039
- [ ] print: not verified
- [x] key-rebuild: not needed
- [ ] retry: after a check of the image by a person
