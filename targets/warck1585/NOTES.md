# Letters smuggled out of Antwerp during the siege, 1585 (Zeeuws Archief 72, inv. 9): key from the glosses of the time, two letters without a gloss decoded in part

**Both frozen tests of this key failed** the bar of 0.85 set beforehand: **0.768** (leaf 15) and **0.715** (leaf 3). The best of 200 permuted keys reached 0.315 and 0.306.

Status: **decoded, not read**. Counted strictly (probable words are holes), leaf 6 has 38 of 50 cipher words sure (76%) and leaf 8 has 90 of 121 (74%).

Contributed by Brice Dudout, with Claude agents (claude-opus-5-6). No person has checked the text against the images.

## Documents

The pack holds 23 scans; scans 2-17 were taken. The leaf numbers are the pencilled ones.

Scans 2-17 were collected on 22 December 2026 by our agents, by automated clicks in a browser, before we had read the site's robots.txt, which disallows the viewer to robots. We have stopped. The images are not published; they are used for local work only.

**Scans 1 and 18-23 were not opened by us**, so "no clear copy found" for leaves 6 and 8 holds for scans 2-17 only. On 23 December 2026 the `robots.txt` of the viewer (archieven.nl) disallowed automated access to it, and we stopped there. The vetting note of lead 1947 (3 November 2026) describes scan 1 as the wrapper and scans 18-20 and 21-23 as "clear Latin and other clear text". Nobody has compared that text with leaves 6 and 8, as far as we know.

| Leaves | Content | State |
|---|---|---|
| 2, 5, 10, 11, 15 | other letters of the pack | gloss of the time over the figures; leaf 11 is also in print (below) |
| 4, 16 | letters of 29 and 30 May 1585 | deciphered at the time on leaves 12 and 13 |
| 3 | deputies of Brabant, 22 May 1585 | no gloss; the clear text is **in print** (below) |
| **6** | city of Antwerp to one correspondent, 13(?) June 1585 | no gloss; published here |
| **8** | deputies of the States of Brabant, 4 July 1585 | no gloss; published here |
| 7, 9 | January and March 1585 | clear |

Lead 1947 calls the senders the city and the States of Zeeland. Leaves 3 and 8 are from the deputies of the States of **Brabant**.

In leaf 8 the deputies write that the want of corn grows, and that separate treaties would only turn faithful allies against their friends. They ask for a general agreement with all speed. The enemy has taken the houses round the city.

## System

Two-letter groups for letters (several each), numbers with a looped tail (`50p` *ge*, `61p` *te*), a circumflex or a bar for syllables, plain numbers from about 200 for words in alphabetical order (222 *al*, 294 *ende*, 328 *het*, 388 *noot*, 431 *te*, 461 *van*), and from 488 for numerals.

`key.tsv` has 367 signs from the glosses and 15 from the context only (`context`). The sign `b` stands for *e* or *co*.

## Tests

| | Leaf 15 | Leaf 3 |
|---|---|---|
| table from | leaves 10, 12, 13 | those, 11 and 15 |
| compared with | gloss on the leaf | printed text, from another copy |
| groups covered | 244 of 271 | 392 of 422 |
| letter agreement | **0.768: failed** | **0.715: failed** |
| best of 200 permuted keys | 0.315 | 0.306 |

- On leaf 15 the covered groups agree at 0.967; most of the loss is dictionary words not seen before.
- The second test was added after the first failed (`AVENANT-1.md`), with the same bar. The printed text spells differently; how much of the loss comes from that was not measured.
- **Not blind.** The first reader had provisionally read leaves 6, 8 and part of 16 before the first test, and had read the printed text before the second.
- The hashes were made locally, with no outside time stamp. The protocol files are in French.
- `verification/frozen/` keeps the files as hashed, with their names (`GEL.sha256`). Two files of the list are not included: `reference_3.txt`, the printed text cut to the cipher passages, because it comes from a modern edition, and `bare_16.txt`, not used here. Without the first, `measure2.py` does not run; `mesure2.txt` gives its output.

## Two readers of leaves 6 and 8

A second agent transcribed both leaves from the images alone. Its files were hashed before it was given the key, and it did not see the first reading. The readers agree on 100 of about 109 groups on leaf 6 and 301 of about 320 on leaf 8; most differences are two names for one shape. The word counts above are **the second reader's**. Both readers are the same model, and the second used the first reader's key.

Raw files, in `verification/frozen/`: `bare_6.txt` and `bare_8.txt` (first reader), `reader2/` (second reader: transcriptions, their hashes, its reading).

## Transcription doubts

- mu (leaf 8, ll. 4, 5, 25) - read: a lambda shape; checked: image by two readers, decode (*mo*)
- 3 (leaf 6 l. 7; leaf 8 ll. 5, 23, 25) - read: 3 by the first reader, z by the second; checked: decode (*ho*)
- sw (leaf 6 l. 4; leaf 8 l. 16) - read: sw by the first reader, mu by the second; checked: decode (*no*)
- eg (leaf 8 l. 23) - read: eg / eq; checked: decode (*gg*)
- 300 (leaf 8 l. 5) - read: 350 (*is*) by the first reader, 300 or 388 by the second; unresolved
- 384 (leaf 6 l. 3) - read: 384 or 364; no value from a gloss
- u (leaf 6 l. 5) - read: u by the first reader, v by the second; *verhindert* needs h; unresolved
- 51p (leaf 6 l. 5) - read: 51p or 55p; unresolved

## Prior art (22 December 2026)

- Repository: lead 1947 (vetted 3 November); no target, and no pull request found by a search for "Warck" or "Antwerp 1585".
- **Edition:** G. Jongbloet-van Houtte, *Brieven en andere bescheiden betreffende Daniel van der Meulen 1584-1600*, I (RGP, Grote Serie 196, 1986), prints the clear text of leaf 3 (Bijlage XLVI, pp. 478-479, from a copy in Leiden) and of leaf 11 (Bijlage LIV, pp. 486-487). Its list for May-July 1585 has no letter of 4 July and none from the city to this correspondent of 13 June. The full text was **not** searched, so a print of leaves 6 and 8 is not excluded. The correspondence of Marnix was not opened.
- HCPortal AI register (2184 records): nothing on Warck, Middelburg's pack or Antwerp 1585.
- Cryptiana: 33 pages of about 320, among them `antwerp.htm` (a letter of 1580), `dutch.htm`, `princeoforange.htm`: nothing on these letters.
- DECODE: **inconclusive**, not searched live (sign-in); the lead's search of the harvested dump gave nothing.

## Remaining gaps

- 311, 300, 171, 491, 137 (leaf 8); 384, 485, 341 (leaf 6): no value from a gloss
- leaves 2 and 5, glossed, not transcribed: new values and a fresh test portion
- scans 1 and 18-23 of the pack: open; Brice Dudout will open them by hand, to see whether the clear text there is that of leaf 6 or 8
- the printed edition, full text, for 13 June and 4 July 1585
