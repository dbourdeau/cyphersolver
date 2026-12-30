# vidoni1691: the papal Secretariat of State to the nuncio Vidoni in Florence, 1691 and 1695

Status: read in part, 193 of 236 words (81.8%). Only five units are open; the other holes are code words met once and figures lost in the gutter. Blocked.
Contributed by Tarruck Wheeler (issue #5416, December 2026), on the break by this project's hunt of 23 December 2026.
Method: key recovered from ciphertext-only. Not in the catalogue: the hunt had filed the pages as read in large part.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/vidoni1691.html)

## The letters

University of Pennsylvania, Kislak Center, Ms. Codex 545 (Raccolta di lettere della segretaria di stato). Public domain, on OPenn. Unsigned;
by the library's record the item of 1691 is with the letters of Cardinal Pietro Ottoboni, those of 1695 with the letters of Cardinal Spada.

| letter | units | words | sure | in doubt | open | sure, share |
|---|---|---|---|---|---|---|
| [A. Rome, 6 January 1691, vol. 1, f. 235r](https://openn.library.upenn.edu/Data/0002/mscodex545/data/web/2878_0474_web.jpg) | 298 | 91 | 79 | 9 | 3 | 86.8% |
| [B. Rome, 22 October 1695, vol. 2, f. 236r](https://openn.library.upenn.edu/Data/0002/mscodex545/data/web/2878_1362_web.jpg) | 233 | 75 | 65 | 9 | 1 | 86.7% |
| [C. Rome, 10 December 1695, vol. 2, f. 248r](https://openn.library.upenn.edu/Data/0002/mscodex545/data/web/2878_1386_web.jpg) | 245 | 70 | 49 | 20 | 1 | 70.0% |

## The key

1. 2 and 4 stand alone. 2 is a null, 4 is i.
2. 80, 81, 82 and 83 are not letters. Each takes the next two figures with it and makes a code word: 8106 cifra, 8367 V.S., 8214 Ministri.
3. The small letter a does the same for numbers: a06 is sei, a07 is sett(anta), a20 is 20.
4. Everything else goes in pairs: letters, syllables and short words.
5. 02, 12, 62 and 92 are nulls too. All six stand where a clause begins or ends.

All values are in [key.tsv](key.tsv).

## Evidence

- With the rule for 80 to 83 the figures cut into units to the end of each page.
- Nine code words are fixed by the letters around them (8017, 8030, 8039, 8053, 8106, 8206, 8230, 8333, 8367). They run in alphabetical order with one restart. By the contributor's count that is about 1 in 720 by chance.
- The sense of A explains the cipher itself: it sends a new alphabet and keeps the old code words.

## What changed against the hunt

- 80 to 83 make code words; before, they were open signs and 82 was *de*.
- The small a makes numbers: the old table is of 1670, not 1690.
- Changed: 13 b, 50 mi, 65 gli, 73 de, 62 null. New: 31 da, 55 qu, 79 da, 86 o.

## How the words are counted

A word is sure when all its units occur in more than one place or are letters and syllables. A word on a code word met once, or with a figure lost in the gutter, is a hole. The contributor counts 194 sure words; here *settata* for *settanta* is a hole too. If the doubtful words are allowed, all but six words are read.

## What was checked

- The units put together again give the copied figures of all three pages (script).
- The key was run over all the units by script (decode.py --check).
- The images were not compared in the review: on 30 December 2026 the server broke off before the pages were complete.
- The shuffles and the odds of the alphabetical order were not repeated. DECODE was not searched.
- No person has checked the images or the texts.

## Transcription doubts

- f. 248r, the first figure of 13 lines - read: put back from the sense, in [ ]; checked: image (by the contributor's agent only), decode; the gutter hides them.

## Remaining gaps

- 8090 and 8127 (B), 8325 (C) - blocker: no-key-material
- The months a37 and a32 (A) - blocker: no-key-material
- Code words met once, figures lost in the gutter - blocker: no-key-material

## Escalation

- [x] siblings: the hunt looked at the volume; these are the pages in this cipher.
- [x] clear-pages: none.
- [x] known-keys: none found.
- [x] print: a web search only.
- [x] key-rebuild: done.
- [x] retry: the contributor compared all visible figures a second time.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5416). First break: the hunt of 23 December 2026 in this project.
