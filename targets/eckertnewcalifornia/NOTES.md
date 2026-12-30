# eckertnewcalifornia: the "New California" code of the War Department, 1865-67

Status: read, 264 of 267 code words. Three code words stay open; no other telegram in this code is known.
Contributed by Joshua Farrow (issue #4483, December 2026). Method: key recovered based on plaintext from external sources (the senders' drafts).
The older code "California" of 1862-64 is another book ([eckertcalifornia](../eckertcalifornia/NOTES.md)).

[Readings](reading.md) · [plain English](translation.md) · [drafts](clear_drafts.txt) · [coded texts](coded_texts.txt) · [key](key.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/eckertnewcalifornia.html)

## The telegrams

Huntington Library, San Marino, Thomas T. Eckert Papers, ledgers of telegrams sent. The drafts are on National Archives film M473 (Record Group 107), roll-frame. The words stand in reading order.

| no. | item | date | from, to | draft | code words | open or not proved |
|---|---|---|---|---|---|---|
| NC1 | [9253](https://hdl.huntington.org/digital/collection/p16003coll11/id/9253) | 1865-06-24 | C. A. Dana to Maj. Gen. McDowell | 089-0797 | 17 | 0 |
| NC2 | [10036](https://hdl.huntington.org/digital/collection/p16003coll11/id/10036) | 1865-06-22 | Lt. Gen. U. S. Grant to all Mil. Div. & Dept. Commanders (via Gamble) | 030-0344, 0345 | 39 | 2 |
| NC3 | [6318](https://hdl.huntington.org/digital/collection/p16003coll11/id/6318) | 1866-01-16 | Edwin M. Stanton to Maj. Gen. McDowell | 090-0652 to 0655 | 78 | 0 |
| NC4 | [6321](https://hdl.huntington.org/digital/collection/p16003coll11/id/6321) | 1866-01-26 | Thos. T. Eckert to Maj. Gen. Halleck | 090-0682 | 20 | 0 |
| NC5 | [6328](https://hdl.huntington.org/digital/collection/p16003coll11/id/6328) | 1866-08-04 | Edwin M. Stanton to Maj. Gen. Halleck | 091-0196 | 38 | 0 |
| NC6 | [6338](https://hdl.huntington.org/digital/collection/p16003coll11/id/6338) | 1867-03-14 | Edwin M. Stanton to Maj. Gen. Halleck | 091-0777 | 17 | 1 |
| NC7 | [6346](https://hdl.huntington.org/digital/collection/p16003coll11/id/6346) | 1867-06-01 | Edwin M. Stanton to Maj. Gen. Halleck | 091-0881, 0882 | 44 | 0 |
| NC8 | [10123](https://hdl.huntington.org/digital/collection/p16003coll11/id/10123) | 1867-07-27 | Edwin M. Stanton to Maj. Gen. Halleck | 091-0962 | 14 | 0 |

## The key

The name stands in Anson Stager's register of code books (mssEC 36): James Gamble at San Francisco held "New California" (contributor).
111 code words with a meaning: [key.tsv](key.tsv); the evidence for each word is in [key_evidence.tsv](key_evidence.tsv). 108 of them stand in the printed blank of Cipher Book No. 1 (mssEC 43), all but Dredge, Plato and Tankard (the blank has Tankark, by the contributor's table), and words of one meaning stand side by side there. The meanings are others: the blank was filled in by hand for each issue.
Some code words also stand for their sound: *whelp* (4) = for, *wedge* (2) = to, *wedlock* (1) = won, *mint* (stop) = -ment. They are marked ~ in the transcription.

## A date corrected in the review

NC8 has *July Whimper Whinny*. The contributor read the date as July 24th and took *Whinny* (7) for a slip of the clerk. On the draft the figure is the same as the 7 in 1867, and the next telegram on the ledger page is of July 28. So the date is **27 July 1867**, and *Whinny* = 7 is right.

## What was checked

- The key was run over all eight telegrams by script (decode.py --check). The decoded text has 1226 of 1379 words of the drafts, in order; most of the rest are headings, struck words and *ditto*.
- Review of 30 December 2026 (AI agent): the ledger pages and the drafts of NC1, NC5, NC6 and NC8 were opened. All code words are there and the drafts have the meanings.
- Not opened in the review: NC2, NC3, NC4, NC7, the blank code book and the register. The comparison with eight other code books was not repeated. No person has checked the readings.

## Prior art

Prabal Gupta had listed (on his website of unsolved ciphers) NC6 as a cipher without a solution and noted its date, sixteen days before the treaty on Alaska.
The contributor searched House Ex. Doc. 177 (1868) for NC6 to NC8, Stephen Field's *Personal Reminiscences* (1893) for NC3 and NC4, and the Official Records I/50/2 for NC1 and NC2, and found none of the texts. Field writes that Stanton telegraphed in cipher about the bomb (pp. 181-182). The searches were not repeated here. Grant's circular (NC2) may be in the *Papers of Ulysses S. Grant*: not seen.

## Transcription doubts

- NC5, ridge - read: ridge; checked: image, decode; on the image the g looks like a d (the volunteers have ridde); the decode gives Lieutenant as in the draft.
- NC5, taylor - read: taylor; checked: image, decode; faint on the image (the volunteers have tartar); both decode the same: report.
- NC8, Whinny - read: Whinny; checked: image, decode; plain on the image, and it gives 7, as in the date.

## Remaining gaps

- Archery and Asp (NC2, signature) - blocker: no-key-material
- Amos (NC6, postscript): by its printed partner only - blocker: no-key-material

## Escalation

- [x] siblings: the contributor went through the ledgers; eight telegrams.
- [x] clear-pages: all eight drafts found.
- [x] known-keys: eight other books compared by the contributor.
- [x] print: see Prior art.
- [x] key-rebuild: done.
- [x] retry: Whinny settled in the review.

## Credit

Joshua Farrow (issue #4483), CC BY 4.0. Ledger texts first copied by the volunteers of Decoding the Civil War (Huntington Library). Prabal Gupta pointed out NC6.
