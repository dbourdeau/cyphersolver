# Vienna, June-November 1725 (BayHStA, Gesandtschaft Wien 154): four Bavarian drafts read in part with the key of `moermann1725`

Status: **read in part**. The key frozen in `targets/moermann1725` was tested on this volume before anything was read. It passes on German pages without decipherment (-2.711 on 123 pairs, best of 200 shuffled keys -3.023) and on a French draft without decipherment (-2.692 on 74 pairs, best shuffled key -3.184). It agrees with **554 of 580** words and syllables written above the numbers in a German rescript and with **400 of 403** in a French letter. The four drafts give 835 cipher words: 705 sure, 99 resting on a value given from the context, 6 supplied, 25 open.

**The French is in the same code.** With a French model the frozen key passes; with a German one it fails. The French letter with words above its numbers settles it: the same numbers stand for the same syllables in both languages.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. This folder depends on `moermann1725` (PR #3965), and through it on `moermann1720b` (PR #3960) and `mirandola1723` (PR #3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 154 (1725, 222 images). Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann.

| Images | Date | What | State |
|---|---|---|---|
| 023-025 | 16 June 1725 | postscript to the Elector Max Emanuel, whole | read in part |
| 034 right-046 left | 1 August 1725 (a pencil note has 3 August) | postscript to the Elector, whole | read in part |
| 059 right-062 | undated; answers a letter "du 28 du passé", next to a letter of 28 August 1725 | postscript in French to Baron Malknecht, whole | read in part |
| 149 right-155 left | 3 November 1725 | draft to the Elector, whole | read in part |
| 049 right-050 | Munich, 7 August 1725 ("aoust" in a hurried hand; one copyist read "avril") | end of a French letter of Count Törring to Mörmann, words above the numbers | already known in clear; test and key |
| 129-131 | Munich, late October 1725 | rescript to Mörmann, words above the numbers | already known in clear; test and key |

**Is there a clear text of the time?** None was seen for the four drafts. All of Wien 154 was looked at only in part: one image in four, reduced, and the 41 images fetched for this work. The rescript of October answers earlier reports and the one of 6 November (images 155 right-156) answers a report of 31 October; neither repeats these drafts. The dispatches as received in Munich are filed elsewhere and are not online. So: no clear text known here, not "never read".

## What the drafts say

These are reports and rumours passed on by Mörmann, not established facts.

- **16 June.** The English minister Saint-Saphorin (named in cipher) sounds out the Bavarian envoy. If Bavaria and Prussia recognise the succession in the Emperor's hereditary lands, others will. The late Prince of Salm had told him of the renunciation made in Joseph I's family; is it valid, if nothing was known of it? Would the Electoral Prince one day accept Don Carlos as King of the Roman Empire? Mörmann gives an "indifferent answer".
- **1 August.** The same minister on the peace made with Spain. The marriage of the eldest archduchess to Don Carlos had been promised by word of mouth only. When Spain asked for it in writing, the Spanish {ambassador} threatened to leave the next day; a long conference with Sinzendorff followed. Mörmann suspects an "equivocation" in the paper. The secret articles are said to concern a defensive {alliance} and the guardianship of Don Carlos, and two million thalers from Spain. {England} was never asked for Gibraltar and Mahon at Cambrai, he says. Craon was made a prince "because of his wife".
- **To Malknecht, in French.** What if the Emperor dies? The King of {England} is said to hold that Austria is not a fief for women. The {Lutherans} and {Reformed} may want its lands dismembered. Bavaria and the Palatinate have {four} votes for electing a King of the Romans. Mörmann advises putting off an answer to Sinzendorff.
- **3 November.** Has the Elector Palatine already agreed to join the peace? Mörmann questions his envoy, who opens a letter of {Baron} Kageneck before him, and wonders whether all this is "grimaces". The courier with the Spanish ratification arrived after the envoy had left.

## Test

Protocol, frozen key and programs were hashed before any image was opened (`verification/GEL-0.txt`), the copies before any program read them (`GEL-1.txt`, `GEL-2.txt`). Local hashes, no outside time stamp.

| | Result | Best of the controls | Required |
|---|---|---|---|
| 1. German, no decipherment: images 153-155 left, 149 right, 150; 123 pairs of neighbours | **-2.711** | -3.023 (200 shuffled keys); -3.084 (200, equal length); -2.916 (5,000) | above every one of the 200, 100 pairs |
| 2. French letter with words above, image 049; numbers only, 156 pairs, French model | **-2.079** | -3.442; -3.534; -3.313 | above every one of the 200, 60 pairs |
| 2b. French draft, no decipherment: images 059 right, 060; 74 pairs, French model | **-2.692** | -3.184; -3.234; -2.918 | the same |
| 2b with the German model | -3.083, fails | -2.944; -3.063 | |
| 3. German rescript, images 129-131: values against the words above | **554 of 580** (0.955) | 0.093 (200) | 0.80, 60 places, 0.30 above the controls |
| 3b. French letter, images 049-050 | **400 of 403** (0.992) | 0.042 (200) | the same |

The tested values are those without grade D. In test 1, 193 of the 212 numbers on which the copies agree have a value; in test 2b, 116 of 142.

**Departures from the plan**
- The piece at image 153 ends at image 155 with 58 pairs. An addendum, written after counting pairs and before any score, added the start of the same piece, images 149-150.
- Image 049 turned out to carry words above its numbers, so it cannot show that the French draft uses the code. Test 2b was added for that, by the same addendum.
- One line at the bottom of images 130 left and right was missed by the crops and is in neither copy.
- Two programs were corrected after being hashed: one stopped on pages without a margin, the other now takes a list of images. The new hashes are in `GEL-2.txt`. No score was seen from the first run that stopped.

Agreement of the two blind copies: 1405 numbers of 1413 and 1414 on the drafts, dates and sheet numbers included, and 1086 of 1086 and 1090 on the letters with words above. 22 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`).

## Key (`key.tsv`)

335 numbers: the 300 of `moermann1725` and 35 new ones.

- **Confirmed here by a word written at the time, eight guesses of `moermann1725`:** 37 *l*, 100 *y*, 150 *ho*, 225 *ua*, 265 *ar*, 275 *el*, 752 *leben*, **1082 *Sinzendorff***.
- **New, from words above the numbers (22):** 68, 76, 80, 85, 88, 116, 155, 177, 185, 187, 268, 333, 351, 623, 661, 712, 754, 800, 1111 in this volume. Three more, 576 *geheim*, 756 *Lehen* and 781 *mein*, were first guessed from the drafts and then found above the numbers in other letters: Wien 136, image 28, and the letter of 30 December 1725 in Wien 153. 756 and 781 are pale and graded C.
- **New, from the context (13, grade D, no test):** 157, 415, 423, 456, 485, 523, 562, 587, 672, 673, 880, 1021, 1152. `moermann1720` and `moermann1723` had already reached the same sense for 523 *Engelland*, 587 *General* and 673 *Ihro Drl.* on other drafts; that is agreement, not proof.
- **Changed:** 188 is *qu* (grade D), not *que*: "[188]-at-re voix".

423 is written *Churfürst* in the key; in the French draft it is given as {S.A.E.}, *Son Altesse Electorale*.

**Open:** 381, 386, 405, 462 (something "of Trier" that Bavaria seeks), 563, 608, 653, 678, 680, 772, 785, 787, 827 (the person of Lorraine whom Louis XV was to marry), 828, and 1065 (a power with an envoy in Vienna; Savoy, Sweden and others are possible). 4 and 9 stand alone in the French draft and are not explained.

518 is *Erzherzog* in the key; "518 und 520 (*Josephine*)" renounced, so the translation has "the Archduchess".

## Readings

In `reading/`, words in bold are in cipher. Every probable or supplied word is counted as a hole (`verification/COMPTES.txt`):

| Draft | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 16 June | 130 | 117 | 10 | 2 | 1 | 0.900 | 0.976 |
| 1 August | 332 | 275 | 37 | 2 | 18 | 0.828 | 0.939 |
| to Malknecht | 207 | 169 | 30 | 2 | 6 | 0.816 | 0.961 |
| 3 November | 166 | 144 | 22 | 0 | 0 | 0.867 | 1.000 |
| together | 835 | 705 | 99 | 6 | 25 | 0.844 | 0.962 |

"Sure" means that every number of the word has a value published or written above it at the time; it does not mean that a person has checked it. German words stand inside the French draft where the code has a word number (*Minister*, *Kaiser*, *Frid*).

## Prior work

- In this repository: `mirandola1723`, `moermann1720b`, `moermann1725`, and the pull requests #3366, #3779, #3790, #3960, #3965. Nothing on Wien 154 was found in the files, pull requests or issues.
- Web: two searches (Mörmann with Saint-Saphorin, Don Carlos, Sinzendorff; Mörmann with Malknecht, Törring, the Palatinate) gave only archive finding aids and a list of envoys.
- **Not consulted:** DECODE, Cryptiana, printed works on the Bavarian legation or on the peace of Vienna.

## What remains

Wien 154, images 001-022, 026-033, 155 right-156 (rescript of 6 November, partly without words above) and 157-193 (drafts to 8 December); the key should apply.

## Transcription doubts

The doubtful numbers, each looked at on the enlarged image after two blind copies; the key was known then. All are in `verification/settled-places.tsv`.

- 041 left, line 8: the image has 1221; 1121 *von* is taken from the sense and given as supplied.
- 035 right, line 17: 111, overwritten (211 possible); *Ca-pi-t-l*.
- 043 right, line 6: 51 (91 possible). Line 9: 252, blot on the last figure.
- 045 left, line 1: 608 above a cancelled word (600 possible); open in either case.
- 041 right, margin: 880 (888 in copy B).
- 043 left, line 19, and 024 right, line 10: 1011, overwritten or blotted.
- 059 right, line 27: 9 and 4 stand apart. Line 29: 75 (95 possible).
- 060 left, line 20: 118 (116 possible).
- 152 left, line 14: 517 (513 possible, *Erz-*); the sense wants the Elector.
- 024 left, line 21: 201, overwritten (101 possible).
