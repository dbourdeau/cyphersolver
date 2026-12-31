# SOLNZE radiogram on frame 0885 (message b), Moscow to Kopp (Berlin), 9 April 1921

Status: decoded, not read. No write-up.

First read by Daniel Bourdeau, 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`). The table is Craig Vander Galien's (`targets/solnze1921c4`). This folder adds a transcription from two copies, a decode that can be replayed, and a class for each word.

NARA RG 59, CDF 861.00, M316 roll 41, frame 0885, message b: an American typed copy of the intercept (number of the intercept: 1087/S), 212 groups. It is one message of the file catalogued as no. 669. It seems to ask for details on the inspection of a railway line in eastern Galicia; no word of it is sure.

Transcription, decode and reading were made by AI agents (Claude). **No person has checked them.** The state "decoded, not read" is our proposal.

## Why "decoded, not read"

The criterion set before the decode failed, and none of the 30 words is sure (0.0%), far under 95%.

The criterion was written and hashed before the decode and measured once for each table, on the second half of each message. It asks for a coverage by Russian words of at least 0.85 and a lead of at least 0.30 over the best of 200 control tables. **No table reached it.**

| Table | Coverage | Best control | Lead | Result |
|---|---:|---:|---:|---|
| C2, six messages | 0.847 | 0.593 | 0.254 | **failed** |
| C3, one message | 0.923 | 0.654 | 0.269 | **failed** |
| C4, two messages (this table) | 0.639 | 0.598 | 0.041 | **failed** |

This message alone: 78 decoded letters of 106 groups, coverage 0.744, best control 0.603.

C4 fails by a wide margin when its two messages are pooled. On its own this message is above its best control, but still under the threshold.

- None of the 200 controls equals the true table for C2, C3 or C4, but the criterion asked for more than that. On published texts of the same tables the measure gives 0.849 (C2), 0.846 (C3) and 0.802 (C4), so the threshold was above the level of a correct table. That is a defect of our criterion, not an excuse: it was not changed, and the failure stands.
- The hash (SHA-256 `b977023ada64428aacac852c0506f958f4f91dc3831ce7aab079bf1081a19f91`) covers the nine messages and was not published before the measurement, so the order "hashed, then measured" rests on our own record.
- `measure.py` repeats the measurement. Its word list is `targets/solnze1921no62/lexicon.txt`.

## The draft of 22 December 2026 and this folder

| Part of the text | Draft of 22 December 2026 | This folder |
|---|---|---|
| Extent | quoted phrases and a literal decryption, without the groups | the 212 groups with their doubts, and a class for each word or open stretch |
| Opening | подробно выясните о работе | {подробно} […] о {работе}: выясните is not in our decode; the letters there are … с н и [тр] е |
| After "работе" | … | [союзной] [комиссии]: both restored, at least two letters against комиссии |
| Object | преследовании (pursuit) | {обследовании} (inspection): the letters are о [гб] с л е [дж] о [дв] а н и и, and there is no п р е before them |
| Line | жел[езно]д[орожной] линии … Галич | жел° […] {линии} {львов} {галич} {станиславов} [бучач] {залещики}. His literal decryption has letters of these names |
| Later | в районе | [инженеры] […] [находящихся] в етом° {раионе} |

We agree on подробно, on о работе, on the railway line, Галич, April and the signature.

In the draft the choice between 3 and 5 follows a language score. Here it comes from the copies of the image; the sense chose only between values already noted as possible, and such words are "probable", not sure.

The draft was opened after the copies, the measurement and the word ledger were frozen. The table for each message was taken from the same hunt, so that choice is not independent of it.

## Key

- Table C4, keyword ФОЛОМЕИВАР: Craig Vander Galien, `targets/solnze1921c4/key.json`, unchanged. No key is ours.
- The last two digits of each group give the letter (row, column). All hundred cells are filled: no hole comes from the table.
- The closing groups 3399 33 are taken out. They are not text. Numbers, names and dates typed in clear are left out too. We saw no service counter inside the text.

`python targets/solnze1921f0885b/replay.py` checks the files and prints decryption.txt. The key replay against the word ledger is in replay.tsv.

## Two copies, one reader

| Groups | Same preferred digits | No doubt on either copy | Flat contradictions | Text groups with one letter | Holes |
|---:|---:|---:|---:|---:|---:|
| 212 | 174 | 80 | 1 | 153 of 210 | 57 |

- Over the nine messages: 989 groups, 156 holes, 6 flat contradictions.
- The comparison (two_copies.tsv) tests the digits, not the words. **One agent** divided and restored the words, from the copies and not from the image. No second reader has repeated it.
- The two copyists, the agent of the second look and the reader are the same model: a shared error is possible, above all on the blurred type of roll 41 (3/5, 0/8/2). The copyists worked from the same cuttings of the image. Neither saw the other's copy, but some temporary enlargements lay in a common folder, and one copyist of the blurred messages saw a few lines of other messages.

| Words | Sure | Rare cell | Probable | Restored | Short | Open stretches |
|---:|---:|---:|---:|---:|---:|---:|
| 30 | 0 (0.0%) | 4 | 11 | 5 | 2 | 8 |

An open stretch counts as one word, so the share is an upper bound. The open stretches take 79 of 212 places (37%).

## Transcription doubts

An agent then looked again at 103 doubtful digits at high magnification: 13 clear, 90 weak. Only a clear one lifts a doubt. Digits still open are in brackets in transcription.txt.

- `[53]495` / `[53]493` (place 121) - read: both values kept open; checked: image, by both copies; the last two digits are touched, so the letter is open.
- 11755, 1[53] and 2 at places 39, 136 and 148, malformed groups - read: kept as typed, counted as holes; checked: image, by both copies.

## Prior work (checked 30 December 2026)

- `held.json` (Daniel Bourdeau, 22 December 2026): the draft compared above.
- **George Lasry read part of this message on 28 December 2026** (credit list of 30 December 2026, `research/ww1ciphers_lasry_2026-12-30/requests.md`; https://www.ww1ciphers.com/m/9369; site commit e1906e78d; 137 groups of 209 on his estimate), with table C4, extending Daniel Bourdeau's reading of 22 December and before our decode of 30 December. His text has обследовании, the line Lvov, Galich, Stanislavov, Zalishchyky, and Berzin, as ours does: the words we give above as our disagreements with the draft were read by him before us. We had not opened his page on 30 December. Compared after our measure, which stays as it stood; none of his words is used in our reading, our counts or our fraction read. Credit order: Daniel Bourdeau's reading of 22 December came first, so profile.json credits George Lasry as verification (a later reading), not as an earlier solution (`research/ww1ciphers_lasry_2026-12-30/credit_order.md`).
- No folder or open pull request for this message was found.
- The WWI Cipher Repository lists this sheet (nara-rg59-m316-r41-0885-2-unidentified); state in the list of 24 December 2026: "Not deciphered". We did not open it. A page by Oranchak of 21 December 2026 also exists; we did not open it.
- Printed editions (Документы внешней политики СССР, vols. III and IV, and others): **not verified**. We make no claim about them.

## Analysis, not reading

- The places would lie on a line through eastern Galicia (Lviv, Halych, Stanislaviv, Buchach, Zalishchyky). These are our identifications; we did not check them in a source.
- "Allied commission" is a proposal from two restored words.

## Remaining gaps

- open stretches at places 1-11, 20-27, 67-69, 112-137, 145-154, 180-191, 198-201, 208-212 - blocker: workable; a person's check of the image, or a second reception, could settle some digits
- 5 restored and 11 probable words - blocker: workable; the same check

## Escalation

- [x] siblings: table taken from the published target
- [ ] clear-pages: no clear copy was looked for
- [x] known-keys: table C4 applied unchanged
- [ ] print: not verified
- [x] key-rebuild: not tried; the table is complete
- [ ] retry: after a check of the image by a person
