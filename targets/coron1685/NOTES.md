# Letter from the siege of Coron, 1 September 1685, with the criticism of the commanders in cipher: Dresden, SLUB, Mscr.Dresd.F.42, ff. 93r-99v (contributed)

Status: read in part (22 of 28 words, 78.6%); key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Dresden, SLUB, Mscr.Dresd.F.42, ff. 94r, 94v, 95r, 98r, 98v. Library scan, https://digital.slub-dresden.de/id486776174/191 and following.

An officer in the Venetian camp hides his criticism in cipher: San Polo is too old and weak of mind, the lines are too wide for so few men, and at the storming of the town he asks whether the fighting began by chance or by order of the Captain General. It is one writer's doubt, not proof of an order.

## The key

One sign for one letter: a corner shape (four positions) with a mark inside (dot, comma, dot and comma, dot and stroke, three-armed mark). Words are kept apart; 18 signs. In key.tsv L, 7, P and J are the bottom-left, top-right, top-left and bottom-right corner and > is the three-armed mark. The table is `key.tsv`. The hidden words complete the clear Italian sentences around them, which were not used to find the key.

## How it was found

A solver with Italian letter statistics on 139 signs, without a crib; the contributor reports the same text in 89 of 100 fresh runs. Script and settings are in issue #3454; not repeated by the maintainers.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- the middle sign of San (f. 94r; f. 95r) - read: a, from the sense; checked: image (by the contributor's AI model), decode; the sign is I on f. 94r and blotted on f. 95r, and San Polo is named in clear on f. 98v; two holes
- the first sign of avvanzato (f. 94r) - read: a, from the sense; checked: image (by the contributor's AI model), decode; under a blot, a hole
- the last sign of inetto (f. 94r) - read: o; checked: image (by the contributor's AI model), decode; half blotted, its comma is clear, a hole
- the first and third signs of capi (f. 94v) - read: c and p, from the sense; checked: image (by the contributor's AI model), decode; the first has the wrong corner, the third is blotted, a hole
- the c of cap (f. 94v) - read: c; checked: image (by Brice Dudout's AI agent, issue #3510), decode; the lower part is scratched or written over, b is possible on this image alone; cap gen is clear on f. 98r
- 7> and 7? (f. 98v) - read: not read; checked: image (by the contributor's AI model), decode; found once each, a hole
- the second r of ristreto (f. 94r) - read: r; checked: image (by the contributor's AI model), decode; written over another sign, the word is sure

Added from the check in issue #3510 (Brice Dudout's AI agent, 24 December 2026; the scan was not opened again by the maintainers): the sign on f. 95r is compatible with the same I as on f. 94r, so the writer may have spelled SIN POLO twice on purpose, and *San* is an interpretation. On f. 98v there is a comma after 7> and after 7?, which suggests three groups where we count one word.

## Remaining gaps

- **six words with blotted, wrong or unread signs: San (twice), avvanzato, inetto, capi and the group on f. 98v** (blocker: illegible). Blots on the page, one sign that is I where A is wanted, and two signs found once each on f. 98v. The words in [ ] are supplied from the sense.

## Escalation

- [n/a] siblings: the other letters of the volume were not searched for this cipher; the library site showed a bot check during the review
- [n/a] clear-pages: the clear text of the letter runs on around the hidden words and is no decipherment; the library's description names none
- [n/a] known-keys: no other key of this writer or recipient is known to the notes
- [x] print: web searches in Italian, German and English and two more on 24 December 2026 found no reading; the offprint seen of the SLUB volume of 2020 gives its list of contents, with no title on Trevisan or Coron
- [x] key-rebuild: the key was found from 139 signs and read the two readable signs of f. 98v afterwards
- [x] retry: the finished key was applied again to all 147 entries in the review; five words with a blotted or wrong sign are supplied from the sense and one stays open

## Prior art

No earlier reading found by the contributor in web searches and in this repository, nor in the AI Decipherment Register (HCPortal, our copy). The description of the library does not mention a decipherment. Not seen: the 2016 article on Trevisan's manuscripts in the Festschrift for Maria Lieber, the SLUB volume of 2020 on its Italian manuscripts (only its list of contents and one chapter, on F.107), printed histories of the Morean War.

## Images checked

ff. 94r and 98r were compared with the scan on 23 December 2026 where the signs could be followed, and agree; ff. 94v, 95r and 98v were not compared by us (the site then showed a bot check). Brice Dudout's AI agent read ff. 94r, 94v and 95r on 24 December 2026 without the published copy: 98 of 101 signs agree. Two of the three differences were its own errors; the third is the c of cap. It compared ff. 98r and 98v with the published copy in view. The key applied again gives every word stated.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3454. Filed by the maintainers. No person is recorded as having compared the text with the image.
