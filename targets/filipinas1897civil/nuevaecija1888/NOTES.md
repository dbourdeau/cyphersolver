# filipinas1897civil/nuevaecija1888: two telegrams of the governor of Nueva Ecija, 7 and 8 March 1888

Status: read in part (Andrew Beling, with AI agents, 2 January 2027). The telegram of 8 March is read, 24 of 28 words. That of 7 March is decoded, not read: 0 of 32 words come whole from the key. Together 24 of 60 (40.0%).

| Telegram | Cipher words | Exact from the key | Clear text of the time |
|---|---|---|---|
| f8662_im964, 7 March 1888 | 32 | 0 | clear copy of the office, images 965-966 |
| f8662_im962, 8 March 1888 | 28 | 24 (85.7%) | none found |

**What is new and what is not.** The office solved the telegram of 7 March at the time; its text is known from that copy. For that of 8 March we found no clear text. The clear pages beside f8662_im964 had been on the screen before it was decoded.

## The papers

Deportados, 1849-1898; microfilm 1504261, FamilySearch image group 007638662, images 962 (8 March) and 963-964 (7 March). The papers belong to the National Archives of the Philippines, Manila, Spanish documents, filmed by the Genealogical Society of Utah and read in the FamilySearch viewer with a free account. No image is included. What was searched on the films and in print stands in [the notes of the disk](../NOTES.md#the-papers) and in [PRIOR_ART.md](../PRIOR_ART.md).

## What they say

An anonymous letter in Tagalog and Ilocano threatens the towns of San Quintín and Tayug: a troop from Cagayan will come, and who does not pay will lose life and house. The next day the governor reports that measures have been taken, that he thinks it is a matter of extorting money, and that he is leaving for the place.

## How the cipher works

**The table of 1888 (f8662_im962, f8662_im964).** Two-figure numbers, several for a letter (`key.tsv`). The table was found from the telegram of 8 March. That of 7 March uses the same table with every letter moved on four places. It has many numbers that the other lacks. Their letters are known only from the office's clear copy and are not in our key file, so none of its words is whole from the key. It stays "decoded, not read" although its text is known.

The table was found by eye, from the numbers of 8 March, beginning with *salgo para dicho pueblo* and *me pongo de acuerdo con gobernador Pangasinan*.

## Transcription doubts

10 numbers are doubtful on the picture or were decided between the two copies (`doubts.tsv`). No person has compared the numbers with the scans, and the maintainers opened no scan.

- no. 1 14 (11,4); no. 5 35 (38); no. 31 38 (58); no. 48 68 (58); no. 82 27 (24,21); no. 86 64 (69); no. 117 37 (39); no. 161 49 (f8662_im964) - read: as given; checked: image, blind second copy, decode
- no. 2 24; no. 72 26 (28,25,20) (f8662_im962) - read: as given; checked: image, blind second copy, decode

## Remaining gaps

- f8662_im962: 4 of 28 words with a letter that the numbers do not give - blocker: no-key-material; slips, or numbers without a value.
- f8662_im964, numbers without a value - blocker: too-short; only one telegram uses the table in this position. Another telegram of 1888 or the table itself would settle them.

## Escalation

- [x] siblings - no third telegram in this table on the films searched
- [x] clear-pages - the office's copy of the telegram of 7 March, compared
- [x] known-keys - neither the disk of [filipinas1897civil](../NOTES.md) nor the tables of [filipinas1897](../../filipinas1897/NOTES.md)
- [x] print - see [PRIOR_ART.md](../PRIOR_ART.md)
- [x] key-rebuild - values that only the clear copy gives are not in the key file
- [x] retry - a blind second copy and a third look at every difference

## Credit

Andrew Beling, with AI agents (PR #6169). The agents found the telegrams, copied the numbers, recovered the key and wrote the texts. Andrew Beling set the task and the rules. The maintainers moved the files here from `filipinas1897civil` on 2 January 2027 and wrote this page of notes from his.

## Files

`transcription.txt`, `key.tsv`, `decode.py` (prints `decryption.txt`), `reading.md`, `translation.md`, `telegrams.tsv`, `doubts.tsv`, `replay.py`.
