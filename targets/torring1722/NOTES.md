# Munich and the Bavarian legation in Vienna, January and April 1722 (BayHStA, Gesandtschaft Wien 143): two passages without decipherment, read with the known key of 1721

Status: **read in part.** Every enciphered word on the two pages at hand is sure or probable, but a quarter are only probable, and both pieces are incomplete here: the end of a letter and the first page of a minute. [French](decryption/reading_fr.md), [English](decryption/reading_en.md).

The code is that of [torring1721](../torring1721/NOTES.md). The key was frozen before the test and none of its values comes from these pages.

Contributed by Brice Dudout, with Claude agents. No person has checked the readings against the images.

## Pieces

| Piece | View | Cipher |
|---|---|---|
| End of a letter of de Wilhelm to Count Törring, Munich, 11 January 1722 | 091 left | 50 numbers, 33 words |
| Minute to de Wilhelm, Vienna, 15 April 1722, first page | 247 right | 114 numbers, 73 words |

The addressee of the letter is not named on this page ("Vôtre Excellence"); Törring is taken from the other letters of the volume.

## Counts

One word = the numbers written for one word. Shares are cut after three decimals.

| Piece | Sure | Probable | Sure or probable | Sure, key of torring1721 alone |
|---|---|---|---|---|
| Letter | 24 of 33 (0.727) | 9 | 33 of 33 | 21 of 33 (0.636) |
| Minute, first page | 55 of 73 (0.753) | 18 | 73 of 73 | 47 of 73 (0.643) |
| Both | 79 of 106 (0.745) | 27 | 106 of 106 | 68 of 106 (0.641) |

Sure: every number has a glossed value (grades A and B of torring1721) or a value that both copies of the 1707 sheet in The Hague give, and both blind copies here agree. Probable: a spelling to complete, a number settled on the image, a slip, or a person not glossed. Persons are 12 of the 106 words; 11 of them are probable, one (762) is glossed.

## Test

Protocol, programs, keys and image strips were hashed before the copies, the copies before the run (local hashes only). One run.

| Key | Numbers covered | Joints | Score | Best of 400 shuffled keys | |
|---|---|---|---|---|---|
| **torring1721, grades A and B** | 114 of 143 (0.797) | 79 | -2.197 | -2.579 | **passed** (bar: 60 joints, above every control) |
| Sheet of 1707, scan 94 (no bar set) | 122 of 143 | 88 | -2.386 | -2.551 | |
| torring1718 (no bar set) | 35 of 143 | 3 | -2.890 | -1.470 | not conclusive |
| mirandola1723 (no bar set) | 28 of 143 | 5 | -4.459 | -0.934 | not conclusive |

The score is the mean log probability of letter triples that lie across two neighbouring numbers, against printed French texts. 143 of 164 numbers are the same in both copies with no doubt marked.

**Second reader.** Another agent read the frozen text with the tables, without seeing our reading. All 106 words came out the same but one: 205 in the letter, which we had left open. The second reader saw that 205 is *du* in the numbering of 1718, glossed 23 times there, where the newer table has 232. The writer fell back on the old number, as Andrew Beling found with 692, 693 and 23 on the undated leaf of Wien 140. We took this over as probable. Before that the count was 105 of 106.

## Persons

Number of 1718 plus 27, the offset found by Andrew Beling for the whole code; for persons it is confirmed by one gloss of 1722 (762, the Electoral Prince, 735 in 1718).

| Number | Person | Ground |
|---|---|---|
| 750 | the Emperor | 723 is glossed "l'Emp." in 1718; the sense |
| 752 | the Empress Amalia | 725, from a clear reply of 1719. The minute of 15 April hopes for the declaration before her birthday; she was born on 21 April 1673 (general knowledge, not looked up) |
| 760 | the Elector | 733, from the context. In the minute 760 replaces a struck 803, which is 776 of 1718, the Elector addressed |
| 762 | the Electoral Prince | glossed "P. E." in 1722 |
| 788 | Prince Eugene | 761, from the same clear reply |
| 792 | Althan | 765, worn gloss "Alth..."; the weakest of the names |

## What it says

Reported by the writers, not established by us. In January Munich cannot understand why the declaration is put off: the Prince of Savoy's marriage is declared, the Emperor's side has no pretext left, and Althan does nothing. On 15 April the envoy reports that the conference was held the Sunday before at Prince Eugene's, because the Emperor had to go to church; the report lies with the Emperor and is all the Elector could wish. Prince Eugene expects the decision any day, perhaps before the Empress Amalia's birthday, and thinks that the Electoral Prince should go back to Bavaria after the declaration. The declaration is presumably that of the Electoral Prince's marriage; these two pages do not say so.

## Transcription doubts

- Letter, last number of line 7: copies 202 and 292; settled as 232 *du* from the sense. The second reader sees 202. Checked: image.
- Letter, number added above line 9: both copies 780, one unsure; settled as 380 *l'*, the first figure has the flat head of a 3 in this hand. Checked: image.
- Letter, 649: *tou* on the sheet of 1707, *ton* or *to* (648) wanted in *s'etonne*. Checked: image.
- Minute, line 6: 7 and 0 with a blotted figure between; both copies 78?0, settled as 750, since the stroke that joins the last two figures is that of 750 five lines below and an 8 here is a lying knot. Checked: image.
- Minute, line 21: 90 or 50, settled as 50 *a*. Line 24: 646 or 676, settled as 676 *ve*; a blot before 80. Checked: image.
- Minute, 204.704.478: 704 is *x*, 703 *v* is wanted for *devoit*. Taken as a slip. Checked: image.
- Minute, "point que ... donnat": no subject is written. Either 750 was left out or 549 *que* stands for 554 *qu'il*. Supplied in brackets, not counted.
- A lying knot is the figure 8, as in torring1718 and torring1720.

## Remaining gaps

- The minute after its first page (view 248 on) and the letter before view 091 - blocker: workable; the images are not at hand at 2,000 pixels.
- Other numbers without decipherment in the volume, seen only at 900 pixels: view 043 (about a dozen) and view 319 right, a minute with short groups that may be in another code (not tested) - blocker: workable; larger images needed. Only one view in six was surveyed, so there may be more.
- 792 and the other persons not glossed in 1721-1722 - blocker: workable; a glossed letter or the name list of the Munich code would settle them.

## Prior art (25 December 2026)

Searched: this repository, its leads and catalogue, pull requests and issues. Wien 143 appears only in torring1721, for views 055-056 and 062-067, which carry the decipherment of the time. Nothing on views 091 and 247. For the code see torring1721 and pull request 3983 (open on this date). **Not searched today:** DECODE and printed studies; torring1721 reports a DECODE search of 24 December for this archive without result. A fair copy of the minute, perhaps with its decipherment, may lie in Munich.

## Source and credits

Bayerisches Hauptstaatsarchiv, München, Gesandtschaft Wien 143 (digital object 6fefe3a3-e4e4-4b60-b0a5-312c7a2a377d), https://www.gda.bayern.de . No image is copied here.

The clerks of 1721-1722 who wrote the decipherments from which the key was learned; Abel Tasien d'Alonne (sheet of 1707); Karl de Leeuw, who found and described it; Andrew Beling (sheet copied, offset of 27, list of persons, #3983); Brice Dudout (volume, keys of 1718 and 1721); Claude agents (copies, test, reading).

## Files

`transcription/wien143.txt` (`!` marks numbers settled on the image); `decryption/`; `verification/`: protocol, hashes, blind copies, result, word list with reasons, second reader, programs. The programs also need the keys, the sheet of pull request 3983 and the French corpus; paths inside them are those of the working folder.
