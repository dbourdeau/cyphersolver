# sanford1822: Samuel T. Sanford, whaleship Phoenix of New Bedford, 1822-1824, three passages in his digit code

Status: read in part (all three passages read; one pair of capital letters, E Po, unread, and the Lahaina passage runs on to missing pages). 102 cipher words: 95 exactly what the key gives, 5 marked (among them E O read as 24), 2 unread (`docs/_replay.py`). Read share 0.931 (`research/reading_audit/v10_relabel.py`); over the 97 words with a code digit, 0.979. Key recovered from the coded words; `docs/_validate.py` pass.
Catalogue: lead 12252 in research/leads.json, from the whaling-logbooks sweep (issue #3727, PR #3732; added in review round 32).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The journal

Providence Public Library, Nicholson Whaling Collection: *Journal of the George and Martha (Ship) and Phenix (Phoenix) (Ship) out of New Bedford, MA, mastered by George Randall and Benjamin Worth and kept by Samuel T. Sanford, on whaling voyages between 1821 and 1824*; archive.org [journalofgeorgem00geor](https://archive.org/details/journalofgeorgem00geor) (148 images). The record says the Phoenix part "contains entries in code".

The volume holds a short abstract of the George and Martha voyage (1821-22, signed Samuel T. Sanford), then "The most remarkable occurrences on board the ship Phenix of New Bedford on a whaling voyage to the South Pacific Ocean", a narrative from 8 May 1822 (Cape Verde, Cape Horn, Valparaiso, Callao, the Galapagos, the Marquesas, Hawaii), signed again at leaf 0028, and then a day-by-day log to July 1824. The book was reused in 1839-41 for store accounts; at the end are poems, one on the death of Tecumseh.

Every leaf (0000-0147) was screened. Code was found only on leaves 0015, 0023 and 0028, all in the narrative. The day-by-day log (0029-0080) and the later accounts are plain as far as seen (log pages at about 700 px; accounts and poems at thumbnail size).

## What it says

- **s0015a** (leaf 0015, June 1822, at Maio, Cape Verde Islands, after taking on hogs, goats and fowls): "and in the afternoon we had a small sow on board, for which I got put in irons and kept in for 24 hours" (the number written as capitals E O).
- **s0023a** (leaf 0023, at Lahaina, Maui, after "the greatest civility from the natives"; early 1823): canoes came out "loaded with the merchandise of the country, which consisted principally of females, calculated as partners or bedfellows for the crew. One could perchace (purchase) a wife for a dollar and an old shirt during the time we lay here, and they came off regular every night; consequently our forecastle and other parts of the ship were ..." The sentence breaks off at the foot of the page. The next leaf in the volume is numbered 14 and the leaf with the code is page 10, so pages 11-13 (one or two leaves) are not in the volume.
- **s0028a** (leaf 0028): after his plain signature, "Samuel T. Sanford of Westport, Mass." in code.

The Lahaina passage is an early sailor's record of the trade that the Protestant missionaries at Lahaina (from 1823) set out to stop; it is the sort of thing a young man kept from a log others might read.

## The code

Ten letters as digits; every other letter written as itself; word division kept:

| a | e | i | o | u | y | t | n | s | r |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 |

It is the family of the Moctezuma (moctezuma1844) and Marcus (marcus1844) keepers' codes: vowels first, then common consonants. No key is written in this volume. The values come from the words: 18d and, h1d had, wh3ch which, 30489 irons, 1b457 about, 91m52l Samuel, w297p407 Westport, M199 Mass. His 7 is often shaped like 4 (7h2 the can look like 4h2), and his 9 like g.

## How it was read

1. Every leaf of the jp2 set looked at; coded words found on leaves 0015, 0023 and 0028.
2. The coded runs copied sign by sign at full resolution by Anthropic Claude. One reader, not blind; no check by a person yet.
3. The ten values fixed from the commonest words, then applied word by word (`replay.py`); output in `decryption.txt`, normalised reading in `reading.md`.

## Transcription doubts

- s0015a 1f7208448 (leaf 0015) - read: afternoon; the second sign is an f, not a 4; checked: image, decode.
- s0015a P57 (leaf 0015) - read: put; first read as B57 (but), corrected to P by William L. L. Williams V on the image; checked: image, decode.
- s0023a 9500454d2d (leaf 0023) - read: surrou[n]ded; he wrote 4 where 8 (n) belongs; checked: image, decode.
- s0023a c458706 (leaf 0023) - read: country; the fifth sign is his 4-shaped 7; checked: image, decode.
- s0023a c18429 (leaf 0023) - read: canoes; first copied c48429, the second sign is a clear 1 (review, PR #4094); checked: image, decode.
- s0023a p20ch1c2 (leaf 0023) - read: perchace (purchase), his spelling ("Perchace" in clear on leaf 0028); first copied p04c502 (procure); checked: image, decode.
- s0023a c1lc5l172d (leaf 0023) - read: calculated; his 7, first copied as t; checked: image, decode.
- s0015a E O (leaf 0015) - read: [twenty four], the capitals taken as digits with the key turned round (E = 2, O = 4), as the maintainers proposed; "kept in for 24 hours"; checked: image, decode.
- s0023a l like b (leaf 0023) - read: l, by the sense, in females, calculated (second l), bedfellows (second l) and old; the foot of the letter closes as in a b (issue #5628); checked: image, decode.
- s0023a p038c3pl6 (leaf 0023) - read: principly, normalised princip[al]ly; checked: image, decode.
- s0023a Dr (leaf 0023) - read: dollar, doubtful in its signs. The first letter may be D or A; the raised sign is a blotted figure 8 or S with two strokes through it, not a clear r, and may be a dollar sign ("a $"). The sense is the same; the word stays marked (issue #5628; crop looked at again by an AI agent of the maintainers, 31 Dec 2026); checked: image, decode.
- s0023a d50238g (leaf 0023) - read: dureing, his plain spelling too ("Dureing the night" on the same leaf as s0015a); last sign g or 9; checked: image, decode.
- s0023a f402c197l2 (leaf 0023) - read: forecastle; the 1 and 9 are crowded; checked: image, decode.
- s0023a 02g5l10 (leaf 0023) - read: regular (not regularly); checked: image, decode.

## Human check

On 25 Dec 2026 William L. L. Williams V looked at four signs on the images (not blind: Claude chose them and gave its reading). He read P57 (put), not B57; the second capitals as E Po; confirmed E O and the 4 in 9500454d2d. On 26 Dec, after the review, he looked again at the second pair beside his capital P in p038c3pl6 and still read P with a small o (Po), not R.

## Remaining gaps

- s0023a E Po ("about E Po canoes", underlined) - blocker: too-short; with E = 2 the number starts with 2, but P is not a key letter and the contributor reads Po, not R (which would give 20); one pair is too few to settle it.
- The rest of the Lahaina passage (s0023a) - blocker: needs-physical-access; it runs on to pages 11-13, which are not in the digitised volume (the next leaf is numbered 14).

## Escalation

- [x] siblings: every leaf of the volume screened (0000-0147); the leaves either side of each coded passage read in full; code only on leaves 0015, 0023, 0028.
- [x] clear-pages: the plain log and narrative checked for the same events (Maio, Lahaina) in clear; the plain text gives the setting, not the coded words or the numbers.
- [x] known-keys: the Moctezuma (1844) code does not fit (6, 7 and 9 differ, and it has no 0). The code of the Marcus (1844) has the same ten values as this one; its key also has 10 for a capital R.
- [n/a] print: no edition or transcription of this journal found; the library record gives only "contains entries in code".
- [x] key-rebuild: all ten digit values fixed and used consistently across 102 words; E O read as 24 with the key turned round (letters for digits); E Po not settled (P is not a key letter).
- [x] retry: every doubtful word reread at full resolution after the key was fixed; replay reproduces with every difference marked.

## Statistical validation

`docs/_validate.py` (26 Dec 2026), on `validation.tsv` (423 units, the key's own output, E O and E Po left out; written by `mk_validation.py`), model en-modern: **pass**. Key -2.018 per letter; 200 random keys -7.797 (z = 9.4); shuffled refit best -4.251 (z = 17.8); the annealer from a random start reaches -2.007. The text is short (15 tokens per type); the result rests on connected English as much as on the score.
