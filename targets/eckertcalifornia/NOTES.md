# The "California" code of the War Department, 1862-64: twelve telegrams to San Francisco (`eckertcalifornia`)

Status: read in part. 47 of 56 code words (84%) have a meaning proved by a clear text of the time; six more are likely and three open. The code book is not known.
Key state: partial (16 words proved, 6 likely, 3 open).

[Telegrams with code words](transcription.txt) · [key](key.tsv) · [script](decode.py) · [output](decryption.txt) · [readings](reading.md)

## Documents

Huntington Library, San Marino, Thomas T. Eckert Papers, ledgers of telegrams sent. Page: `https://hdl.huntington.org/digital/collection/p16003coll11/id/<item>`. The words stand in reading order; only the code words hide something.

| no. | item | date | from, to | code words | proved | clear text |
|---|---|---|---|---|---|---|
| K1 | 4998 | 18 Feb 1862 | Thomas to the U.S. Marshal | 1 | 1 | none found |
| K2 | 8214 | 10 Feb 1863 | Chase to Cheeseman | 4 | 4 | draft, M473 81/814 |
| K3 | 9441 | 20 Mar 1863 | Low to Governor Stanford | 5 | 2 | none found |
| K5 | 9450 | 9 Apr 1863 | Chase to Cheeseman | 2 | 2 | draft, M473 82/208 |
| K6 | 8321 | 9 July 1863 | Lincoln to Swett and Low | 2 | 1 | Official Records I/50/2, p. 515 |
| K7 | 8336 | 15 July 1863 | Lincoln to Swett | 5 | 4 | the same, p. 524 |
| K8 | 8423-8425 | 30 Oct 1863 | Lincoln to Low | 7 | 6 | *Complete Works of Abraham Lincoln* 9 (1905), pp. 191-192 |
| K9 | 8907 | 1 Mar 1864 | Chase to Cheeseman | 4 | 4 | none found |
| K10 | 8907 | 4 Mar 1864 | Chase to Cheeseman | 4 | 4 | not searched |
| K11 | 9692 | 28 Mar 1864 | Halleck to Wright | 3 | 3 | draft, M473 15/593 |
| K12 | 9862 | 7 Oct 1864 | "Quiver" to the Governor of California | 7 | 5 | none found |
| K13 | 9089-9090 | 9 Oct 1864 | Dana to McDowell | 12 | 11 | draft, M473 87/413-414; Official Records I/50/2, p. 1008 |

K3 is the telegram P1 of issue #4103. K4, and some names in K1, K11 and K13, are left out at the contributor's wish.

M473 = National Archives film M473, Record Group 107, roll/frame.

## Key

By Stager's register (item 53) General Wright held a key called "California" at San Francisco (contributor). Sixteen words are proved: thirteen stand where a draft or a print has the meaning, two hours are noted on drafts, and one hour is repeated in clear at the end of K10. Likely only: Bertha, Eugenia and Emily (from the headings of the ledger), Monarchs = batteries (in March 1863 Wright wrote of "five field batteries" ordered to the coast, Official Records I/50/2, p. 375), Clifton = Sacramento, Quiver = Seward. Open: Georgiana, Fanny, Florence, all three hours.

In K8 the volunteers' text has "negro member"; the page has "negus", and the print has Oregon.

## What was checked

The review of 26 December 2026 (an AI agent):

- compared the text of all items with the volunteers' text at the Huntington, and pages 8423 and 9692 with the image: "negus", "mogul", "Hero mentor" are there;
- opened the drafts of K2, K5, K11 and K13 on the film: the meanings agree, and the hours 3 p.m. and 11 a.m. are noted;
- compared K6, K7, K8 and the start of K13 with the scan text of the prints: the meanings agree;
- counted the code words (`python decode.py --check`).

Not repeated: the contributor's count of 591 of 601 equal words and the comparison with Books No. 9 and 10. No person has checked the readings.

The contributor wrote down 27 expected meanings before opening a draft or a print. Twelve words then met a clear text and were right; "Idaho" was wrongly taken for a code word. There is no dated file of that list.

## Prior art

K6, K7, K8 and K13 are in print in clear. For K1, K9 and K12 the contributor found no print (HathiTrust, Official Records I/50). No copy or list of this code is known. Not searched: the letter books of the Treasury, newspapers.

A second search by the contributor (issue #4253, 27 Dec 2026; not repeated here): the ledgers of the Huntington Library have no other telegram in this code. No draft of K12 on film M473 roll 87, frames 388-391, none of K4 on roll 133, frames 328-340, and roll 134, frames 47-53, and neither K3, K4 nor K12 in Official Records I/50 part 2.
Two related texts in clear are in the ledgers: Low's answer to K8 of 7 November 1863 (item 7520) and the clear copy (item 10236) of Wright's telegram 11217, which is enciphered by route only. A later code called "New California", of 1865-67, is another book (issue #4483).

## Transcription doubts

- negus (K8) - read: negus, not "negro" as in the volunteers' text; checked: image, decode, transcription; the print has Oregon
- mogul, Hero mentor (K11) - read: as in the ledger; checked: image, decode, transcription; the draft has Fort Lafayette, New York Harbor

## Remaining gaps

- the hours Georgiana, Fanny and Florence - blocker: no-key-material (the code book is not known)
- Monarchs, Clifton, Quiver and the hours Bertha, Eugenia and Emily are likely, not proved - blocker: no-key-material (no draft of K3 or K12 was found in two searches; page 35 of the War Department's volume is not on the film)

## Escalation

- [x] siblings: all telegrams to San Francisco found in the ledgers (contributor)
- [x] clear-pages: drafts on film M473 for K2, K5, K11 and K13
- [x] known-keys: printed Books No. 9 and No. 10 give no sense (contributor)
- [x] print: Official Records I/50 and the works of Lincoln
- [x] key-rebuild: 16 words from the clear texts
- [x] retry: K9, K10 and K12 read with the rebuilt key

## Provenance and licence

Readings, key and notes: Joshua Farrow, with Claude, issues #4103 and #4253, CC BY 4.0. The ledger text rests on the transcription by the volunteers of *Decoding the Civil War*; the licence does not cover it. Terms of the Library: see `../eckert1862/NOTES.md`. No image is in this folder.
