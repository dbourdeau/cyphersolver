# Munich and the Bavarian legation in Vienna, January to April 1722 (BayHStA, Gesandtschaft Wien 143): letters and minutes without decipherment, read with the known key of 1721

Status: in progress; **read in part.** A minute (15 April), a letter of the Elector, two letters from Munich and four drafts are read in part; probable words count as holes (138 of 170 words sure in the four pieces copied in full); one passage in another code (view 319) is not read. [French](decryption/reading_fr.md), [English](decryption/reading_en.md).

The code is that of [torring1721](../torring1721/NOTES.md). The key was frozen before both tests and none of its values comes from these pages.

Contributed by Brice Dudout, with Claude agents. No person has checked the readings against the images.

## Pieces and counts

One word = the numbers written for one word; struck numbers are left out. Shares are cut after three decimals. "Context names open" = the same share when every name known only from the context (760, the Elector) is counted as not read.

| Piece | Views | Words (persons) | Sure | Probable | Open | Sure or probable | Context names open | State |
|---|---|---|---|---|---|---|---|---|
| Minute to de Wilhelm, Vienna, 15 Apr 1722 | 247 right, 248 left | 89 (12) | 71 (0.797) | 17 | 1 | 88 of 89 (0.988) | 87 of 89 (0.977) | read in part |
| De Wilhelm to Törring, Munich, 11 Jan 1722 | 090 right, 091 left | 39 (3) | 31 (0.794) | 8 | 0 | 39 of 39 | 38 of 39 (0.974) | read in part, see below |
| Elector to Törring, Munich, 14 Apr 1722 | 248 right to 250 left | 32 (16) | 27 (0.843) | 1 | 4 | 28 of 32 (0.875) | 28 of 32 | read in part |
| Letter to Törring, no date here, two pages | 043 | 10 (2) | 9 (0.900) | 0 | 1 | 9 of 10 | 9 of 10 | read in part |
| Minute to de Wilhelm, 11 Apr 1722 | 250 right | 5 (5) | 4 | 1 | 0 | 5 of 5 | 5 of 5 | persons only |
| Minute to de Wilhelm, 4 Apr 1722 | 251-254 | 31 (31) | 11 (0.354) | 14 | 6 | 25 of 31 (0.806) | 24 of 31 | persons only |
| Minute to the Elector, 23 Mar 1722 | 255-260 | 20 (20) | 6 (0.300) | 11 | 3 | 17 of 20 (0.850) | 17 of 20 | persons only |
| Draft "n'a pas eté envoyée" | 261-264 | 2 (2) | 1 | 1 | 0 | 2 of 2 | 2 of 2 | persons only |
| All | | 228 (91) | 160 (0.701) | 53 | 15 | 213 of 228 (0.934) | 210 of 228 (0.921) | |

With persons left out, 117 of 137 words are sure (0.854) and 136 of 137 sure or probable. Sure with the key of torring1721 alone: 120 of 228 (0.526), of the 15 April minute 58 of 89 (0.651).

**The letter of 11 January** passes the bar fixed in the protocol (38 of 39), but we do not call it read. One of its names is 792, Althan, whose ground is weaker than we thought (see "Persons"). With 792 open too it is 37 of 39 (0.948).

**The minute of 15 April** has 71 of 89 words sure (0.797), so by the rule of this repository it is read in part. With probable words counted, it passes 95% without leaning on a name taken from the context. If the four words that rest on a probable name or person number are counted open, it is 84 of 89 (0.943).

"Persons only": the drafts are in clear except for the names. We did not copy their clear text in full, so we do not call them read.

Sure: every number has a glossed value (grades A and B of torring1721) or a value that both copies of the 1707 sheet in The Hague give, and both blind copies agree. Probable: a spelling to complete, a number settled on the image, a slip, or a person without gloss. The letter of 14 April has no signature on these pages; the Elector is taken as its author because he speaks of "le Prince Electoral", of his own negotiation and of his letter to the Emperor.

## Tests

Protocols, programs, keys and image strips were hashed before the copies, the copies before each run (local hashes only). One run each.

| Test | Numbers covered | Joints | Score | Best of 400 shuffled keys | |
|---|---|---|---|---|---|
| 1: views 091, 247 | 114 of 143 (0.797) | 79 | -2.197 | -2.579 | **passed** (bar: 60 joints, above every control) |
| 2: views 043, 090, 248, 249 | 49 of 81 (0.604) | 30 | -2.101 | -2.449 | **passed** (bar: 20 joints, above every control) |

The bar of test 2 is lower because these pages hold only 86 numbers. It was fixed after we had looked at the pages, before any computation, so test 2 proves less than test 1. The score is the mean log probability of letter triples that lie across two neighbouring numbers, against printed French texts. Keys without a bar: the sheet of 1707, -2.386 in test 1 (best control -2.551) and -2.629 in test 2 (best control -2.514, so below it: many of its values there are alternatives such as *fl-a-at*); torring1718 and mirandola1723 not conclusive.

**Second readers.** Test 1: 105 of 106 words the same without seeing our reading; the last, 205 *du*, was found by the second reader. In the second batch another agent read all pieces again, those of the first batch included, from the frozen texts and the tables. It gave the same value, or left the same word open, at 226 of 228 places. It left 755 open, where we had proposed the archduchess, and we followed it; it left 797 open, having no copy of the margin that names d'Unertl.

## Persons

| Number | Person | Class | Ground |
|---|---|---|---|
| 750 | the Emperor | sure | glossed "l'E" twice and "l'Em?" once in torring1721 (views 063, 064). `torring1721/key.tsv` gives it as "le", which comes from "l'E" |
| 762 | the Electoral Prince | sure | glossed "P. E." in 1722; in view 256 it replaces a struck "grand Prince" |
| 788 | Prince Eugene | sure | the minute of 4 April exists in two versions: "que 788 lui donnat une occasion de lui parler" (254) stands for "que le P. Eug: lui donnat une occasion de lui parler" (251) |
| 715, 725 | the Emperor | probable | same two versions: "que 725 seroit peut-etre bien aise" for "que l'Empereur seroit peut-etre bien aisé". 715 is in no table; both copyists read it so eight times. We do not know if it is a slip or a second number |
| 723 | the Emperor | probable | his number of 1718, used once on 11 April; last figure settled on the image |
| 752 | the Empress Amalia | probable | 725 of 1718 + 27; the minute of 4 April says in clear that the 21st is her birthday |
| 760 | the Elector | probable | context only; 733 of 1718 + 27. In the minute of 15 April it replaces a struck 803 |
| 792 | Althan | probable | 765 of 1718, worn gloss "Alth...", + 27. **A date does not fit**, see below |
| 797 | d'Unertl | probable | view 256: 797 went to Augsburg to find the money for the journey; margin of view 258: "Mr [d'Unertl]" was sent to Augsburg for it. A fresh reader of the margin found the name likely, not certain |
| 802 | Munich | probable | 775 of 1718 (worn gloss) + 27 |
| 755, 796, 806, 816, 825, 829, 833 | not known | open | 755 is a princess to be given to the Electoral Prince |

**792.** The minute dated 23 March 1722 speaks of "la mort du 792". Count Michael Johann Althann, the Emperor's favourite, did die in Vienna in March 1722, but the date we found in print is 26 March ([Austria-Forum](https://austria-forum.org/af/AustriaWiki/Johann_Michael_von_Althann)), three days after the minute. Either that date or the date on the draft is wrong, or 792 is someone else. We leave this open.

## What it says

Reported by the writers, not established by us. In January Munich cannot understand why the declaration is put off. In March the envoy defends himself for having kept quiet about the Electoral Prince's journey to Italy. In early April he has Prince Eugene speak to the Emperor, who orders a conference. The Elector answers on 14 April: the Emperor's stubborn silence on the marriage of the Electoral Prince had worn him out; the envoy must no longer renew the promise of Ortenburg nor that of a hundred thousand florins, and may take six thousand from the letter of exchange. On 15 April the conference has been held at Prince Eugene's and its report lies with the Emperor. Prince Eugene asks whether the Electoral Prince's mistress is still in Munich and says that it would be much better to send her away, since the Prince had already resolved to break with her.

## Transcription doubts

- Letter of 11 January, last number of 091 line 7: copies 202 and 292; settled as 232 *du* from the sense. Checked: image.
- Same letter, number added above 091 line 9: both copies 780, one unsure; settled as 380 *l'*. Checked: image. 649: *tou* on the sheet of 1707, *ton* wanted in *s'etonne*. Checked: image.
- Minute of 15 April, 247 line 6: 78?0 settled as 750. Line 21: 90 or 50, settled as 50. Line 24: 646 or 676, settled as 676; a blot before 80. Checked: image.
- Same minute, 204.704.478: 704 is *x*, 703 *v* is wanted for *devoit*. Taken as a slip. "point que ... donnat": no subject is written. Checked: image.
- Same minute, 248 line 1, last number: a 2 and a blot; *est* or *etoit* wanted, not read. Line 4: 314, first figure faint. Line 5: 573 or 579, settled as 573 *resolu*; 579 has no value. Checked: image.
- Letter of 14 April: 829, first figure stained. "la Sa[xe?]" in clear: the third letter looks like *v* or *r*. Checked: image.
- Minute of 4 April: two overwritten numbers, 7_2 and 79_, not read. 806 and 816 differ in the middle figure only. Checked: image.
- A lying knot is the figure 8, as in torring1718 and torring1720.

## View 319: another code, not read

Letter to Count Törring, Munich, 17 February 1722 (views 318 right to 320), in another hand: 31 numbers, of them 18 different, such as 158.626.118.400 (twice) and 800.118.111.121.130.51 (twice). They stand for persons and places in a passage on The Hague and London. The four keys at hand cover up to 21 of the 24 numbers common to both copies, but three score below their shuffled keys and the fourth gives no joint; the second reader found no sense either. We propose nothing.

## Escalation

- [x] print: 26 Dec 2026. DECODE public search (Törring, Max Emanuel, Karl Albrecht, Gesandtschaft Wien, Alonne and others), Cryptiana (German page, Habsburg page, code index) and the AI register of HCPortal: nothing on these letters. In print the marriage talks are known in outline: the *Allgemeine Deutsche Biographie* article on Törring, and A. Philipp, *August der Starke und die pragmatische Sanktion* (1907), pp. 11-12. Neither quotes these letters. Not seen: Hüttl, *Max Emanuel* (1976); Braubach, *Prinz Eugen von Savoyen*; De Leeuw on the d'Alonne keys was used through `dalonne1712keys` only.
- Known keys: torring1721, torring1718, mirandola1723 and the sheet of 1707, tried on all pieces and on view 319.
- Clear pages: the two versions of the minute of 4 April, and the margin of view 258, used for the persons.
- Not tried: a rebuild of the code of view 319 from 31 numbers; too short.

## Remaining gaps

- Persons 755, 796, 806, 816, 825, 829 and 833, and firmer ground for 760, 792 and 797 - blocker: workable; a glossed letter or the name list of the Munich code would settle them.
- The rest of the letter of view 043 - blocker: workable; the neighbouring views are not at hand at 2,000 pixels.
- Clear text of the drafts on views 250 to 264 - blocker: workable; only the lines with numbers and the two versions of 4 April were copied.
- View 319 - blocker: no-key-material; 31 numbers only; other letters of the same writer may exist.
- Only one view in six of the volume was surveyed at first, so there may be more.

## Prior art (25 and 26 December 2026)

Searched: this repository, its leads and catalogue, pull requests and issues. Wien 143 appears only in torring1721, for views 055-056 and 062-067, which carry the decipherment of the time. Nothing on the views used here. For the code see torring1721 and pull request 3983 (open on this date). **Not searched in the contributor's work, done on 26 Dec 2026 (see Escalation, print):** DECODE and printed studies; torring1721 reports a DECODE search of 24 December for this archive without result. Fair copies of the minutes, perhaps with their decipherment, may lie in Munich.

## Source and credits

Bayerisches Hauptstaatsarchiv, München, Gesandtschaft Wien 143 (digital object 6fefe3a3-e4e4-4b60-b0a5-312c7a2a377d), https://www.gda.bayern.de . No image is copied here.

The clerks of 1721-1722 who wrote the decipherments from which the key was learned; Abel Tasien d'Alonne (sheet of 1707); Karl de Leeuw, who found and described it; Andrew Beling (sheet copied, offset of 27, list of persons, #3983); Brice Dudout (volume, keys of 1718 and 1721); Claude agents (copies, tests, reading).

## Files

`transcription/wien143.txt` (first batch) and `wien143_suite.txt` (second batch; `!` marks numbers settled on the image); `decryption/`; `verification/`: protocol, hashes, blind copies, result, word list, second reader and programs of the first batch, kept as they were; `verification/suite/`: the same for the second batch. Its `reading_source.txt` covers both batches and replaces the older word list. The programs also need the keys, the sheet of pull request 3983 and the French corpus; paths inside them are those of the working folder.
