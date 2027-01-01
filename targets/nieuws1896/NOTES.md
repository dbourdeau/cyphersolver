# Two coded French notices in Het Nieuws van den Dag, Amsterdam, 11 and 18 September 1896 (contributed)

Status: read in part (71 of 89 words, 79.8%); key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Het Nieuws van den Dag (Amsterdam), 11 September 1896, p. 10, and 18 September 1896, p. 14 (KB, Delpher). Typed from the page images on Delpher (ddd:010092505 p. 10, ddd:010092511 p. 14).

Two notices, probably of one couple: a meeting on Friday, a local train to Utrecht, and somebody (perhaps "Betsy") who should not come to stay. Nobody is identified.

## The key

Letter shift: each letter printed three steps on (a printed d). The table is `key.tsv`. One shift gives connected French in both notices; the other letters are single misprints.

## How it was found

Runs of words that look like no language were searched in the newspaper text and every shift was tried on them.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- damaged letter in "s{.}uoh" (11 September, fourth word) - read: a, for *parle*; checked: image, decode; the print is damaged there and the sense gives the letter. Kept in [ ].

## Remaining gaps

- **the misprinted words in [ ] in reading.md** (blocker: too-short). Each has one or two wrong letters, and *parle* a damaged one. The first notice was printed again on 14 September with a reader's solution, which mends its seven words as here; the second was printed once, so the text cannot prove the mending ("Betsy").

## Escalation

The key was applied to the whole text. What is open cannot be settled from the text itself (see Remaining gaps).

- [x] siblings: the notices of Thursday and Saturday that the second notice mentions were not found by the contributor
- [n/a] clear-pages: single notices in a newspaper; no clear copy is known
- [n/a] known-keys: one fixed shift reads both notices
- [x] print: Het Nieuws van den Dag printed the first notice again with a reader's solution on 14 September 1896 (issue #3777); none was found there for the second
- [n/a] key-rebuild: the rule is a fixed shift with no free value
- [x] retry: every word that the key does not give was mended by the sense and marked [ ]

## Prior art

**The first notice was solved in print in 1896.** On 14 September 1896, p. 14, column 2, under "GEHEIMSCHRIFT.", Het Nieuws van den Dag printed it again with a solution sent in by a reader, who is not named. Found by Jacob Houtrouw (issue #3777, 24 Dec 2026); Luca Di Santo and the maintainers did not know it. The page was not opened in the review. The seven words mended here in the first notice stand in that solution; for *renrozer* it has *renvoyer*, which keeps the length of the printed word and is taken over here (before: *rentrer*). It is the reader's mending, so the words stay in [ ]. For the second notice no earlier reading was found by either contributor, nor in the AI Decipherment Register (HCPortal, our copy).

## Images checked

Both notices were read on the newspaper page next to the transcription; the misprints are in the print. In the first, one letter is damaged. The second stands under the heading "Drole de composée / DELFT RIJSWIJK", which the issue does not mention.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3491. The solution of 1896 and *renvoyer*: Jacob Houtrouw, with Claude (issue #3777, CC BY 4.0). Filed by the maintainers. No person is recorded as having compared the text with the image.
