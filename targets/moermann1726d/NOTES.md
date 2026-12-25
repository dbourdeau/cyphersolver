# Vienna, January to March 1726 (BayHStA, Gesandtschaft Wien 160): Bavarian drafts on a marriage with the Emperor's first daughter, read in part with the key of `moermann1726c`

Status: **read in part**. A key frozen before any image of this volume was opened scores -2.434 on 1,003 pairs of neighbouring numbers of the longest draft (best of 200 shuffled keys -3.325). Six pieces give 950 cipher words: 870 sure (0.915), 54 probable, 26 supplied, none open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. The key comes from `moermann1726c` (PR #4010), with three values of `moermann1726b` (#4009), and through them from `moermann1726` (#3996), `torring1726` (#3991), `moermann1725b` (#3970), `moermann1725` (#3965), `moermann1720b` (#3960) and `mirandola1723` (#3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 160 (1726), https://www.gda.bayern.de/mets/94d1ae9b-e05a-4ab6-86fe-be7dad37459e. Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, to the Elector, in German, numbers and clear text mixed. The drafts name only "His Electoral Highness in Bavaria". From the dates this is Max Emanuel until his death on 26 February 1726, then Karl Albrecht (outside history, not on the pages).

| Images | Date | What | State |
|---|---|---|---|
| 031 left-033 right | 4 January 1726 | postscript; sheet 1 is missing | read in part |
| 043 right-058 right | 7 January 1726 | draft no. 9 with its postscript, whole | read in part |
| 062 right | 9 January 1726 | one passage of 8 numbers in draft no. 10, otherwise in clear | read in part, not tested alone |
| 099 right-100 right | 12 January 1726 | draft no. 13, first pages; the end is missing | read in part |
| 139 | February 1726 | draft no. 29, one sheet | read in part |
| 199 | 12 March 1726 | draft no. 40, one sheet | read in part |

The date of no. 40 was read on a small image of its first page (187); the month of no. 29 follows from its neighbours.

**Is there a clear text of the time?** None on these images: no words above the numbers, no decipherment. The dispatches received in Munich are filed elsewhere and may carry one.

**Images at hand.** The volume has 207 images. We had 031-100, 139 and 199 at full size. **Missing: 001-030, 101-138, 140-198 and 200-207.** Small images of every sixth view show cipher also on 103, 115, 121, 133, 145, 163, 175 and 205. To fetch first: 030 (sheet 1 of the postscript), 101-103 (end of no. 13), 137-138 and 140-146 (no. 29), 187-198 and 200-204 (no. 40).

**Not copied**, no cipher seen on small images: 034-042 (letters received and news), the rest of the draft of 9 January (059-089), 090-098 (a paper in articles, twice).

## What the drafts say

This is what an envoy reports of talks, with rumours, not established facts. Words in {braces} rest on context.

- **4 January.** Mörmann fears that the English envoy will tell the court in Vienna what he has heard from the Elector. The Palatine ministers are said to be sold to the Imperial court. The Emperor may not ratify the treaty on the vicariate.
- **7 January.** Chancellor Unertl has written that, besides joining the peace with Spain, the matter is {a} marriage with the Emperor's first {lady} daughter. Mörmann puts it to Sinzendorff as his own idea: a son of the Electoral Prince, "the fifteenth marriage" between Austria and Bavaria, would free Europe from care and secure the Emperor's order of succession.
- **Sinzendorff's answer.** Bavaria's prince would first have to be born, while the daughter is already nine. The Emperor will not let his hands be tied. Whoever marries her must live in Vienna. Mörmann counts three suitors: Spain, Saxony and Lorraine. He asks for carriages and spies.
- **9 January.** Consbruch had told him of a paper on the Prussian royal dignity.
- **12 January.** Sinzendorff: "My God! how is one to speak of a prince who is not born?"
- **February.** The Elector Palatine wants to join the peace on conditions, being {very} exposed towards France, and would need {artillery} and millions.
- **12 March.** An {order} about the marriage reached Mörmann too late.

"The first daughter" must be Maria Theresa, born in 1717, and "Josephine" most likely the wife of the Electoral Prince, Maria Amalia. Both are our inference.

## Test

Protocol, frozen key and programs were hashed before any image was opened (`verification/GEL-0.txt`), the choice of pages before any copy (`GEL-0b.txt`), the copies before any program scored them (`GEL-1.txt`). Local hashes, no outside time stamp. The score is a letter model at the joins of two neighbouring numbers; the values of grade D are left out of the key.

| German model | Pairs | Score | Best of 200 shuffled | 200, equal length | Best of 5,000 |
|---|---|---|---|---|---|
| 1. first pages, images 031 left-032 right | 139 | **-2.124** | -3.222 | -3.442 | -3.062 |
| 2. 4 January | 180 | **-2.279** | -3.339 | -3.450 | -3.091 |
| 2. 7 January | 1,003 | **-2.434** | -3.325 | -3.586 | -3.213 |
| 2. 12 January | 111 | **-2.408** | -2.951 | -3.418 | -2.914 |
| 2. no. 29 | 101 | **-2.509** | -3.175 | -3.462 | -2.970 |
| 2. no. 40 | 107 | **-2.294** | -3.051 | -3.407 | -3.012 |
| 9 January | 7 | -2.882 | -2.280 | -2.367 | -2.135 |

Required: above every one of the 200 and of the 200 of equal length, with 100 pairs for test 1 and 40 for a piece. **The passage of 9 January is far too short to be tested, and its score lies below the shuffled keys.** Its reading rests only on the key tested on the other pieces.

**With a French model** the five longer pieces also beat the shuffled keys, but score much lower (-2.835 to -3.195). The clear words are German.

The two blind copies agree on 1,964 numbers; 1,887 of them have a value outside grade D. 49 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`); some rest on the sense, and say so.

**Departures from the plan.** One helper program (`desaccords.py`, which only lists where the two copies differ) was changed after the freeze, to read five lots instead of six. Small images of every sixth view of the volume were looked at before the pages were chosen. Most strips were read once by each copyist. Some clear words were corrected in the readings only, not in the transcription.

## Key (`key.tsv`)

401 numbers: 398 frozen, 3 new. **All 3 come from the context (grade D, no test).**

- 511 *eines*: three places, "aus der muethmassung [511] heurat-s"; it stands after 507 *ein*, 508 *einer*, 510 *eine*.
- 9: no value, probably without meaning. It stands inside "vorerwehnte-n" and "i-a" here, and inside "solche-r" in `moermann1726c`, where it was left open.
- 1031 *sehr*: one place, just before 1032 *sein*. Weak.

Older guesses that fit again here, still grade D: 558 *frau* (18 places), 356 *aller* ("auf aller fall", "aus aller sorg"), 380 *besser*, 415 *Befelch*, 1125 *umb*, 1122 *unter*, 667 *ich*. 357 has the value *anderer* in the key; "357-s" and "357-n" here suggest that it is *ander*.

## Readings

In `reading/`, words in bold are in cipher. Every probable or supplied word is counted as a hole (`verification/COMPTES.txt`); shares are cut, not rounded.

| Piece | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 4 January | 114 | 106 | 4 | 4 | 0 | 0.929 | 0.964 |
| 7 January | 642 | 592 | 35 | 15 | 0 | 0.922 | 0.976 |
| 9 January | 3 | 3 | 0 | 0 | 0 | 1.000 | 1.000 |
| 12 January | 58 | 53 | 2 | 3 | 0 | 0.913 | 0.948 |
| no. 29 | 69 | 65 | 3 | 1 | 0 | 0.942 | 0.985 |
| no. 40 | 64 | 51 | 10 | 3 | 0 | 0.796 | 0.953 |
| together | 950 | 870 | 54 | 26 | 0 | 0.915 | 0.972 |

"Sure" means that every number of the word has a value published or written above it at the time, in a volume of the same code. It does not mean that a person has checked it. The clear words are less certain than the numbers. The three words of 9 January are not called read, because they could not be tested.

## Prior work

- In this repository: the folders above. Nothing on Wien 160 was found in the files, pull requests or issues.
- Web: one search, nothing on these drafts. That the houses of Bavaria and Austria spoke of such a marriage may well be known to historians. A book, *Der Staatsmann* (ISBN 9783205157632), has notes that cite reports of Mörmann of 1726. It was not consulted.
- **Not consulted:** DECODE, Cryptiana, printed works on the Bavarian legation or on the marriage of Maria Theresa.

## What remains

The missing images listed above, and the dispatches as received in Munich.
