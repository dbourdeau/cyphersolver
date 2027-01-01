# Christopher Sanderson of Barnard Castle: cipher words in his diary, 1648-1649

Status: read in part. 14 of 17 cipher words come from the key (82.4%). F. C. Beazley read two of the three notes in 1906. The witness of note 2 ("Witnes: Will Wright") and "Colonell Carleton" were read by Joshua Farrow with Claude (issue #4219, 26 Dec 2026, CC BY 4.0). No person has checked them.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document

- F. C. Beazley, "The Diary and Pedigree of Christopher Sanderson, of Eggleston", *The Genealogist*, n.s. XXII (1906), p. 25: https://archive.org/details/genealogist22lond/page/n40/mode/1up
- J. C. Hodgson, *Six North Country Diaries*, Surtees Society 118 (1910), p. 37: the note of August 1648 only.
- The manuscript was in private hands in 1906. Its place now is not known.

Sanderson was arrested twice, in October 1648 and February 1649. He wrote down who had cursed the king's party and the prince, and put the telling words in cipher.

## Key

Letters change places in pairs: a-c, e-t, i-m, o-d, s-v (u = v). All others stay. W is written vv and so becomes ss. Often only the first part of a word is changed. The pairs follow from the words that Beazley read (`key.tsv`).

| note | words from the key / all | read by |
|---|---|---|
| 1, August 1648 | 6/7 | Beazley 1906 |
| 2, 24 May 1649 | 8/8 | Beazley 1906; the last three words Farrow 2026 |
| 3, two words | 0/2 | Farrow 2026, probable |

## Checked at review (AI agent for the maintainers)

- The printed words in the text of both editions (Internet Archive, machine-read). At the write-up (26 Dec 2026, AI agent) all 17 were compared with the scan of p. 25 of *The Genealogist*: they stand as in `words.tsv`. "Image" below means that printed page, not the manuscript.
- All 945 ways to put the ten letters in five pairs were run: this key gives the words that Beazley read better than any other (it gives *Ffal* where Beazley read *Fel*); the next best gives two fewer. It also gives witnes and Will.
- "Colonell Carleton" needs three changed letters in two words. It is a good guess, not a reading of the print.

A web search found no earlier reading of the unread words.

## Transcription doubts

- `ffcl` - read: F[e]l; checked: image, decode, both editions; the key gives Ffal
- `Adldntes` - read: Colone[ll]; checked: image, decode; "es" printed for "ll"
- `Acrbtedn` - read: Car[l]eton; checked: image, decode; "b" printed for "l"

## Remaining gaps

- `ffcl` - blocker: needs-physical-access; the manuscript would show e or a
- `Adldntes`, `Acrbtedn` - blocker: needs-physical-access; the same

Who Colonel Carleton was is not known.

## Escalation

- [x] siblings: no other cipher in the two editions
- [x] clear-pages: Beazley's readings gave the key
- [x] known-keys: the same key for all words
- [x] print: both editions; no other reading found
- [x] key-rebuild: all 945 pairings tried
- [n/a] retry: only the manuscript can add anything
