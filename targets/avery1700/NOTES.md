# The letter of "Avery the Pirate", December 1700

Status: no write-up (29 Dec 2026). Attempted, open: one word in figures is understood and one is probable; the 17 numbers for names are not read. Key state: partial. Not in the catalogue.

National Records of Scotland, GD152/160: a copy of about 1806, headed "Copy. Letter from Avery the Pirate", dated 27:/ Decr. 10. 1700 and addressed to the Reverend James Richardson at the library over against Orange Street, London. The original is not known. That the writer was the pirate Henry Avery (Every) stands only in the heading. The letter became known through Sean Kingsley and Rex Cowan, *The Pirate King* (2024). Most of it is in clear. Andrew Sabo worked on the parts in figures (issue #5005).

## What the figures give

The system: 1 to 9 for a e i o u l m n r, other letters plain. It is an old and common one; [trinityo146](../trinityo146/NOTES.md) has it in the 16th century.

| In the copy | With the key | Read as | State |
|---|---|---|---|
| Tank 29 f B 26ds | T a n k e r f B e l d s | Tankerf[i]elds | very probable; the B would be a 3 misread by the copyist |
| T9211597 | T r e a a u r m | Trea[s]ur[y] | probable; two slips, a long s read as 1 and a y read as 7 |

Together: "I am not the lest concerned for Tankerfield's being out of the Treasury". This fits: Ford Grey, Earl of Tankerville, left the Treasury at the end of 1700 (sources in the issue, not opened in the review).

By the strict count 0 of 19 places in cipher are read, because neither word comes out whole. The numbers 2, 3, 4, 5, 6, 14, 23 and 27 stand for people and places. *ab:* is perhaps "Archbishop"; that is a guess from the sense.

## Checks in the review

- Page 1 of the published photograph agrees with the copy in all figures. The second page is legible only in part at the size published. The photograph also shows a "Note annexed to the Letter" (a list of chests with treasure, in clear) which is not in the copy.
- `python -X utf8 decode.py --check` repeats the count.
- The author's control: of 4,000 random keys 3.3% give some eight-letter word in T within two letters of the second word. So *Treasury* alone would prove little; *Tanker-* with *-elds* and the sense carry the reading.
- Prior readings: Kingsley and Cowan quote the figures and leave them open, by the author's search in Google Books. Our search of 29 December 2026 found no solution. Our note of 12 December 2026 (`research/sweep_2026-12-12_nrs`) says that "a partial reading has been claimed", without a source; we could not trace it.

## Transcription doubts

- Tank 29 f B 26ds, sign B - read: B; checked: image; the copy has a clear B
- T9211597 - read: T 9 2 1 1 5 9 7; checked: image; clear

## Remaining gaps

- the numbers for names - blocker: `no-key-material`; each occurs one to four times and nothing explains them.
- *B*, and *1* and *7* in the second word - blocker: `needs-physical-access`; only the lost original could show the slips.

## Escalation

- [x] siblings: no other letter of this exchange is known
- [x] clear-pages: the clear text gives the sense, not the names
- [x] known-keys: the figure alphabet fits two words
- [x] print: *The Pirate King* searched in Google Books by the author, not read through
- [n/a] key-rebuild: too few numbers
- [ ] retry: if another copy turns up

## Credit

Andrew Sabo, with Claude (Anthropic): copy of the text and the reading of the two words (text CC BY 4.0, code MIT). Sean Kingsley and Rex Cowan: publication of the letter (2024). The photographs are on other sites and are linked, not copied. No person has checked the reading.
