# SOLNZE radiogram on frame 1087 (message b), Moscow to Lutovinov (Berlin), sheet of 28 June 1921

Status: decoded, not read. No write-up.

First read by Daniel Bourdeau, 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`). The table is Craig Vander Galien's (`targets/solnze1921c2`). This folder adds a transcription from two copies, a decode that can be replayed, and a class for each word.

NARA RG 59, CDF 861.00, M316 roll 43, frame 1087, message b: an American typed copy of the intercept (number of the intercept: none), 49 groups. It is one message of the file catalogued as no. 669. It asks to receive something urgently and names the dispositions of an army.

Transcription, decode and reading were made by AI agents (Claude). **No person has checked them.** The state "decoded, not read" is our proposal.

## Why "decoded, not read"

The criterion set before the decode failed, and only 1 of 8 words is sure (12.5%), far under 95%.

The criterion was written and hashed before the decode and measured once for each table, on the second half of each message. It asks for a coverage by Russian words of at least 0.85 and a lead of at least 0.30 over the best of 200 control tables. **No table reached it.**

| Table | Coverage | Best control | Lead | Result |
|---|---:|---:|---:|---|
| C2, six messages (this table) | 0.847 | 0.593 | 0.254 | **failed** |
| C3, one message | 0.923 | 0.654 | 0.269 | **failed** |
| C4, two messages | 0.639 | 0.598 | 0.041 | **failed** |

This message alone: 24 decoded letters of 25 groups, coverage 0.833, best control 0.708.

- None of the 200 controls equals the true table for C2, C3 or C4, but the criterion asked for more than that. On published texts of the same tables the measure gives 0.849 (C2), 0.846 (C3) and 0.802 (C4), so the threshold was above the level of a correct table. That is a defect of our criterion, not an excuse: it was not changed, and the failure stands.
- The hash (SHA-256 `b977023ada64428aacac852c0506f958f4f91dc3831ce7aab079bf1081a19f91`) covers the nine messages and was not published before the measurement, so the order "hashed, then measured" rests on our own record.
- `measure.py` repeats the measurement. Its word list is `targets/solnze1921no62/lexicon.txt`.

## The draft of 22 December 2026 and this folder

| Part of the text | Draft of 22 December 2026 | This folder |
|---|---|---|
| Extent | quoted phrases and a literal decryption, without the groups | the 49 groups with their doubts, and a class for each word or open stretch |
| After "получить" | тчк | д в х ч к, left open |
| Object | дислокации армии | дислокации° [армии]: the key gives арнии, so the word is restored |

We agree on желательно срочно получить, on дислокации and on the lost end.

In the draft the choice between 3 and 5 follows a language score. Here it comes from the copies of the image; the sense chose only between values already noted as possible, and such words are "probable", not sure.

The draft was opened after the copies, the measurement and the word ledger were frozen. The table for each message was taken from the same hunt, so that choice is not independent of it.

## Key

- Table C2, keyword ДОРЕМИФАСЛ: Craig Vander Galien, `targets/solnze1921c2/key.json`, unchanged. No key is ours.
- The last two digits of each group give the letter (row, column). All hundred cells are filled: no hole comes from the table.
- The end is lost, so there is no closing group to take out. Numbers, names and dates typed in clear are left out too. We saw no service counter inside the text.

`python targets/solnze1921f1087b/replay.py` checks the files and prints decryption.txt. The key replay against the word ledger is in replay.tsv.

## Two copies, one reader

| Groups | Same preferred digits | No doubt on either copy | Flat contradictions | Text groups with one letter | Holes |
|---:|---:|---:|---:|---:|---:|
| 49 | 49 | 48 | 0 | 48 of 49 | 1 |

- Over the nine messages: 989 groups, 156 holes, 6 flat contradictions.
- The comparison (two_copies.tsv) tests the digits, not the words. **One agent** divided and restored the words, from the copies and not from the image. No second reader has repeated it.
- The two copyists, the agent of the second look and the reader are the same model: a shared error is possible, above all on the blurred type of roll 41 (3/5, 0/8/2). The copyists worked from the same cuttings of the image. Neither saw the other's copy, but some temporary enlargements lay in a common folder, and one copyist of the blurred messages saw a few lines of other messages.

| Words | Sure | Rare cell | Probable | Restored | Short | Open stretches |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 (12.5%) | 2 | 1 | 1 | 0 | 3 |

An open stretch counts as one word, so the share is an upper bound. The open stretches take 11 of 50 places (22%).

## Transcription doubts

An agent then looked again at 1 doubtful digit at high magnification: 0 clear, 1 weak. Only a clear one lifts a doubt. Digits still open are in brackets in transcription.txt.

- Flat contradictions between the copies: none.

## Prior work (checked 30 December 2026)

- `held.json` (Daniel Bourdeau, 22 December 2026): the draft compared above.
- No folder or open pull request for this message was found.
- The WWI Cipher Repository lists this sheet (nara-rg59-m316-r43-1087-1-unidentified and nara-rg59-m316-r43-1087-2-unidentified); state in the list of 24 December 2026: "Not deciphered". We did not open it. A page by Oranchak of 21 December 2026 also exists; we did not open it.
- Printed editions (Документы внешней политики СССР, vols. III and IV, and others): **not verified**. We make no claim about them.

## Analysis, not reading

- `targets/solnze1921c2/NOTES.md` names this message as an unproven candidate for Moscow's no. 494, which Berlin asks about on 30 June 1921. Nothing here confirms it.

## Remaining gaps

- open stretches at places 1-5, 30-34, 50 - blocker: workable; a person's check of the image, or a second reception, could settle some digits
- 1 restored and 1 probable words - blocker: workable; the same check

## Escalation

- [x] siblings: table taken from the published target
- [ ] clear-pages: no clear copy was looked for
- [x] known-keys: table C2 applied unchanged
- [ ] print: not verified
- [x] key-rebuild: not tried; the table is complete
- [ ] retry: after a check of the image by a person

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Moscow to Lutovinov, polpred, Berlin, 28 June 1921](https://www.ww1ciphers.com/m/9632) (his count: 49 of 49 (deciphered)). 70% of his words stand without brackets; our key on our transcription gives 50% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
