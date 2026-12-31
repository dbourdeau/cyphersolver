# Amerongen to the Prince of Orange, October 1672 to February 1673: four letters with cipher (Nationaal Archief 1.01.02, inv. 8564)

Status: no write-up (the texts were known at the time). Read in part: by the letter rule of `crommon1672` and the word codes known before each letter: 168 of 215 cipher words (78.1%) in two letters. With the clear words that stand beside the numbers (31 December 2026) the two letters of February 1673 are read: 205 of 206 and 85 of 85. The texts were already known: the clear words of the time stand beside the numbers, or in a draft on the facing scan. This is no first reading.
Key state: partial. The letter rule is complete; 66 word codes are known, all from the clear words.

Amerongen was envoy with the Elector of Brandenburg. These letters stood in `crommon1672` until 27 December 2026. They have a folder of their own because they use another word list: *van* is 750 here and 573 in the Maastricht letter, *doen* 469 and 371, *trouppes* 738 and 564. The letter rule is the same.

## Letters

| Letter | Scans of inv. 8564 | Cipher words | From the rule and the codes known before | State | Files |
|---|---|---:|---:|---|---|
| Tresen, 4 October 1672, draft | 191 right, 192 | 9 | 7 (77.8%) | read in part | `addition_2026-12-26/` |
| Frankfurt, 13 October 1672 | 226 right; draft in clear 225 left | 50 | 19 (38.0%), by the rule alone | decoded, not read | `addition_2026-12-23/` |
| [Bielefeld], 20 February 1673, wholly in cipher | 670 right to 671 right | 206 | 161 (78.2%); 205 with the clear words | read | `addition_2026-12-26/` |
| Bielefeld, 23 February 1673 | 686 right, 687 left, 688 right | 85 | 37 (43.5%); 85 with the clear words | read | `addition_2026-12-26/` |

By the key alone two letters are under 60%. Their sense is known from the clear words.

**Count with the clear words (31 December 2026).** By the answer to #4889 a word written beside its numbers on the same sheet counts as read. The letter of 20 February 1673 then has 205 of 206 cipher words (161 by the key alone) and that of 23 February 1673 has 85 of 85 (37 by the key alone). The letters of 4 and 13 October 1672 keep the count above, because their clear text is a draft. Rule, word table and limits: `count_2026-12-31/README.md`.

## How the cipher works

A capital letter in clear sets a 24-letter alphabet (i = j, u = v): 25 stands for that letter, 26 for the next, and so on; 49 and 73 begin the second and third runs. The setting holds until the next capital. Numbers above 96 are words; from about 390 up the list is alphabetical. `key.tsv` has the rule (the rows of `../crommon1672/key.tsv`, unchanged) and the 66 word codes.

## Checks

- `addition_2026-12-26/decode.py`: 161 of 168 words spelt in letters come out whole; 156 equal the clear word beside them, at most 5 for 1,000 shuffled alphabets.
- `addition_2026-12-23/decode.py --test`: 14 of 19 letter words found in the draft, at most 1 for 400 shuffled alphabets. This was a second run, after a script error.
- 13 of the 20 codes of 13 October come again in the later letters with the same sense.
- All numbers were copied twice by AI agents. In the review of PR #4225 about fourteen lines of scan 670 right were compared with the scan, with no difference. No person has checked the numbers.

## Who read it before

The writers and clerks of the time. The rule is Andrew Beling's (`../crommon1672`). Brice Dudout found the letter of 13 October and named the other scans; Andrew Beling transcribed and read the other three. The prior-art searches for this volume are in `../fagel1673/NOTES.md`.

## Transcription doubts

They are listed in the `NOTES.md` and the transcription of each addition.

## Remaining gaps

- 7 words with a missing, doubtful or lost figure - blocker: illegible; the clear words show what was meant.
- 30 of the 46 codes of 26 December stand on one place, and most of the 20 of 23 December - blocker: no-key-material; other letters of this correspondence with clear words would confirm them.

## Escalation

- [x] siblings: the archive's machine text of all 1,022 pages of inv. 8564 was searched for lines of numbers: no further page in this cipher.
- [x] clear-pages: the clear words of the time and the draft on scan 225 were used.
- [x] known-keys: the rule and the six word codes of the Maastricht letter; the word list differs.
- [x] print: see `../fagel1673/NOTES.md`; none found.
- [x] key-rebuild: 66 word codes from the clear words.
- [x] retry: every word that the rule and the earlier codes do not give was compared with the clear words.

## Provenance and licence

Images: Nationaal Archief, The Hague, open viewing, not included. Text and tables: Brice Dudout and Andrew Beling, with AI agents.
