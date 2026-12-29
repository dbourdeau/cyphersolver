# Wien 196/2 and 197, August to December 1731: the small German code

Status: decoded, not read. 866 cipher words: 730 sure (84.3 %), 108 probable, 0 supplied, 28 open; sure and probable together 96.8 %. The published key is applied unchanged. No person has checked the copies against the images.

This file continues `NOTES.md`. PR #4504, open when this was written, is merged since 28 December 2026; its values 72 *ss*, 386 *Buol* and 558 *frau* are in `key.tsv`. The French passages of the same volumes are in the large code, see `../moermann1733/NOTES.md`, section "Late 1731".

Contributed by Brice Dudout, with Claude agents.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München. Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, numbers mixed with clear text. Images not in this repository.

- Gesandtschaft Wien 196/2 (lead 12906), https://www.gda.bayern.de/mets/d22cf328-4793-411a-bab4-45bc780d8a30: images 5-8, 11, 12, 18, 19 left, 22 right, 23 left, 59-64; 3 and 10 October, 8 and 29 December 1731.
- Gesandtschaft Wien 197 (lead 12907), https://www.gda.bayern.de/mets/0739aff4-0611-4096-8691-6a240eb3c407: images 115, 117-123, 127-130, 170-173; 25 and 29 August and 21 November 1731. Images 114, 116, 124, 125 and 126 show some of these pages a second time.

No words of the time stand above the numbers on these images.

## Test

Published key (`moermann1731`, with 72 *ss*, 386 *Buol* and 558 *frau* as in PR #4504), sure values only. Letter score at the junctions of neighbouring numbers; pass mark: at least 40 pairs, and the key above 200 shuffled keys and 200 shuffled within equal length.

| Lot | Numbers | With a sure value | Pairs | Key | Best shuffled |
|---|---|---|---|---|---|
| Wien 197, images 115, 119, 123, 127, 171 | 318 | 288 | 233 | -2.695 | -3.401 |
| Wien 196/2, images 7, 11, 19, 23, 59, 63 | 317 | 291 | 237 | -2.252 | -3.403 |
| Wien 197, images 117, 118, 120-122 | 279 | 269 | 239 | -2.489 | -3.312 |
| Wien 197, images 128-130 | 279 | 266 | 234 | -2.569 | -3.288 |
| Wien 197, images 170, 172, 173 | 83 | 77 | 61 | -2.439 | -3.114 |
| Wien 196/2, images 5, 6, 8, 12, 18, 22, 60-62, 64 | 606 | 570 | 477 | -2.377 | -3.358 |

All six lots pass. **Taken alone, image 123 of Wien 197 does not** (73 pairs, -3.250; best shuffled key -3.136): it holds a Latin book title and numerals. Images 7, 11, 115, 121 and 171 and Wien 196/2 image 12 have too few pairs to be judged, and image 130 too.

Protocol, keys and programs were hashed before the numbers were copied (`FREEZE-0.txt`), and each copy before a program applied the key (`FREEZE-1.txt` to `FREEZE-7.txt`). These are local hashes, with no outside time stamp. Each lot was tested once. In `FREEZE-0.txt` two folder names of the working computer are cut from the paths of the corpora; the hashes are as they were.

**Not blind.** One agent made our copy, knew some values from the older folders and, for the last lot, much of the key. A second copy without the key covers 17 of the texts ([DISAGREEMENTS.md](verification/late-1731/DISAGREEMENTS.md)): 950 numbers against 941, 896 the same; ten places differ in a figure, the rest is notation. The other images stand in one copy. The tests stand on the copies as hashed, before the corrections.

All of this is in `verification/late-1731/`, for both codes.

## Words

*Sure*: every number has a sure value in the published key and the word is understood in its place. *Probable*: a weak value, or a meaning given from the context. No one but the agent who made the reading has judged it.

| Volume | Piece | Cipher words | Sure | Probable | Supplied | Open | Share sure | With probable |
|---|---|---|---|---|---|---|---|---|
| 196/2 | image 7 | 29 | 20 | 8 | 0 | 1 | 0.690 | 0.966 |
| 196/2 | image 11 | 11 | 6 | 3 | 0 | 2 | 0.545 | 0.818 |
| 196/2 | image 19 left | 20 | 18 | 2 | 0 | 0 | 0.900 | 1.000 |
| 196/2 | image 23 left | 27 | 24 | 2 | 0 | 1 | 0.889 | 0.963 |
| 196/2 | image 59 | 23 | 19 | 4 | 0 | 0 | 0.826 | 1.000 |
| 196/2 | image 63 | 31 | 24 | 5 | 0 | 2 | 0.774 | 0.935 |
| 196/2 | images 5-6, 8, Vienna 3 October 1731 (image 7 stands between) | 117 | 102 | 11 | 0 | 4 | 0.872 | 0.966 |
| 196/2 | image 12 right, Vienna 10 October 1731 | 5 | 5 | 0 | 0 | 0 | 1.000 | 1.000 |
| 196/2 | image 18, about 8 December 1731 (goes on in image 19 left) | 46 | 34 | 11 | 0 | 1 | 0.739 | 0.978 |
| 196/2 | image 22 right, 8 December 1731 | 30 | 25 | 2 | 0 | 3 | 0.833 | 0.900 |
| 196/2 | images 60-62, 64, Vienna 29 December 1731 (59 is above, 63 stands between) | 104 | 88 | 15 | 0 | 1 | 0.846 | 0.990 |
| 197 | images 121 (=115), August 1731, end | 16 | 16 | 0 | 0 | 0 | 1.000 | 1.000 |
| 197 | images 119 (=116, 126 left) | 38 | 37 | 1 | 0 | 0 | 0.974 | 1.000 |
| 197 | image 122 right | 30 | 23 | 5 | 0 | 2 | 0.767 | 0.933 |
| 197 | image 123, 25 August 1731 (continues 122) | 49 | 34 | 15 | 0 | 0 | 0.694 | 1.000 |
| 197 | image 117 (=124), 29 August 1731 | 30 | 28 | 2 | 0 | 0 | 0.933 | 1.000 |
| 197 | image 118 (=125) | 35 | 33 | 1 | 0 | 1 | 0.943 | 0.971 |
| 197 | image 120 (=114) | 16 | 16 | 0 | 0 | 0 | 1.000 | 1.000 |
| 197 | image 129 left (=126 right), 29 August 1731 | 29 | 25 | 3 | 0 | 1 | 0.862 | 0.966 |
| 197 | image 128 | 70 | 64 | 5 | 0 | 1 | 0.914 | 0.986 |
| 197 | image 130 | 9 | 8 | 0 | 0 | 1 | 0.889 | 0.889 |
| 197 | image 127 | 25 | 21 | 1 | 0 | 3 | 0.840 | 0.880 |
| 197 | images 170-173, 21 November 1731 | 76 | 60 | 12 | 0 | 4 | 0.789 | 0.947 |
| both | together | 866 | 730 | 108 | 0 | 28 | **0.843** | 0.968 |

**29 December 2026.** The table has two more sure words than the first count (728, `verification/late-1731/COUNTS.tsv`): 857 on image 11 is *obrist Camerer*, no longer {grand chambellan}. One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). 102 *z* is no longer weak either; *alianz* on image 119 had been counted as sure before that.

## What they say

This is what an envoy reports of talks, not established facts. Words in {braces} are probable. Fuller summaries are in `reading/wien197-german_en.md` and `reading/wien196-2-german_en.md`.

- **August.** The dispute over the renunciation of the Archduchesses and the Emperor's settlement of his succession. The draft asks how the {Pope} would act if the lands were to be divided, and cites a printed work of moral theology on war, on whether he can {forbid} a war for the common good; author and title fit A. T. Schiara, *Theologia bellica* (Rome 1702, reprinted in Germany in 1707). Book listings found by a web search confirm author, title and dates; we did not open the book. We could not check the numbers of the "difficulties" that the draft cites.
- **3 October.** The Palatine court will not give the guarantee unless the Emperor secures what was promised about {Jülich} and {Berg}.
- **8 December.** French letters from Munich are said to show that the court there has long known almost whole passages of what the Imperial envoys are to negotiate.
- **29 December.** After the Bavarian vote the Emperor's {confessor} tells Mörmann that it held unseemly things and hurts the Emperor.

## Second lot (28 December 2026, later the same day)

Status: decoded, not read. 71 more cipher words in the small code: 51 sure (71.8 %), 19 probable, 1 open. The published key is unchanged. No person has checked the copies against the images.

**All views of both volumes have now been looked at**, on images 1,167 pixels wide, or full size where there is cipher: the 67 views of Wien 196/2 and the 238 of Wien 197. On those small images a single number inside a clear text can be missed. Only one word stands in clear beside its numbers: on image 131 of Wien 197 *bedencklich* is struck out and 106 118 51 12 21 737 written over it, which agrees with six published values of the small code (`moermann1731/verification/late-1731-second/LATE-IMAGE-131.txt`; found after the tests, not counted). What was left is in this lot: here the small code, in `../moermann1733/NOTES.md` the large one.

| Volume and piece | Cipher words | Sure | Probable | Supplied | Open |
|---|---|---|---|---|---|
| Wien 196/2, image 4, 3 October 1731 (beginning of the draft of images 5-8) | 13 | 13 | 0 | 0 | 0 |
| Wien 196/2, image 17, extract sent on 12 December 1731 | 34 | 23 | 11 | 0 | 0 |
| Wien 196/2, image 56, heading of paper "F" | 5 | 2 | 3 | 0 | 0 |
| Wien 196/2, image 57, heading of paper "G" | 8 | 5 | 3 | 0 | 0 |
| Wien 197, image 165, C. de Seinsheim, Schwetzingen, 13 or 18 November 1731, letter in French | 11 | 8 | 2 | 0 | 1 |
| together | 71 | 51 | 19 | 0 | 1 |

Files: `reading/wien196-2-german-second.md`, `reading/wien197-seinsheim-second.md`, with an English summary (`_en`) each; copies in `transcription/`, everything else in `verification/late-1731-second/`.

**Test.** The same as above, protocol and keys hashed before the copies, each copy before the key was applied. Wien 196/2, images 4, 17, 56 and 57: 146 numbers, 135 with a sure value, 118 pairs, key -2.427, best of 400 shuffled keys -3.245: passes. Image 17 alone passes (57 pairs); the others have too few pairs to be judged alone. The first call of the program was given a wrong argument and scored nothing; the protocol asks for one run, this was the second call. The letter of image 165 has 11 numbers and was not tested.

**A clear text beside the cipher.** Image 26 right of Wien 196/2 is a paper in clear German, headed in cipher as coming from the informant by Hartmann, Vienna, 8 December 1731. It tells the same thing as our cipher draft on images 22 right and 23 left: a letter "sub N. 198" of the French correspondent in Munich, of 1 December, on what is known there of the Imperial envoys' orders, "secret news from Vienna", and the advice to take every precaution. The draft follows it closely in other words. It supports the reading of these two pages and gives numerals: 1332 1330 is 198 and 1230 is 1. With them the date on image 17 reads as a day of December 1731. **This corrects our earlier rule "number minus 1229" and the value *tausend* for 1332**; see `verification/late-1731-second/proposed-values-second.tsv`. The day of the extract on image 18 right (1238) is then the 7th, not the 9th, and the reward on image 19 left (1235 1332 gulden) would be four hundred gulden. The readings of the first lot are left as they were.

**What they say.** Reports of an envoy, not established facts.

- 3 October: the beginning of the draft of images 5 to 8. The new Palatine envoy dined with Mörmann and asked about Count Starhemberg's mission in Munich; Mörmann hid that he knew more.
- 12 December: extract of a letter of Baron {Halberg} to {Hartmann}. He is sorry that Count {Kuefstein}'s negotiation has not had the wished-for {outcome}. A cover on image 15 says in clear "extract from Mannheim", and the clear papers name the Palatine chancellor von Hallberg.
- Papers "F" and "G", in clear below headings in cipher: what {Bartenstein} told {Hartmann} of the Bavarian conduct in the matter of the guarantee, and news to {Hartmann} from Baron {Francken} at {Regensburg}.
- November 1731, Wien 197, images 165 right and 166: C. de Seinsheim, from Schwetzingen, in French with eleven numbers of the *German* code. The Imperial envoy reproached him with a meeting of Unertl and the {French} envoy.

**Copies.** A second copy without the key covers image 17, and in the large code images 66 and 106: 230 numbers, no clear figure different, one blot read in two ways ([DISAGREEMENTS.md](verification/late-1731-second/DISAGREEMENTS.md)). The other pages stand in one copy, by an agent who knew much of the key.

## Values

The key is not changed. Proposals and contradictions, "proposed, not validated", are in `verification/late-1731/proposed-values-small-code.tsv`.

## Prior work

- **In this repository** (main, pull requests, issues): the two volumes stand in `research/leads.json` (leads 12906 and 12907) and as a gap in `moermann1731`. We found no copy or reading of these pages.
- **DECODE** (public record list, 28 Dec 2026, no account): no record for "Mörmann" or "Wien197". The first of eight pages for "Bavaria" (154 records) and the first page for "1731" and "Gesandtschaft" show nothing of this legation; the further pages were not opened.
- **Cryptiana** (S. Tomokiyo): no title in the list of articles names Bavaria or this envoy. "Some German Ciphers: 1540-1815" has Bavarian ciphers of the 16th century and of the Napoleonic years, none of 1700-1745.
- **Print:** a web search found no edition or decipherment of these drafts. It shows that M. Braubach, *Prinz Eugen von Savoyen*, vol. 4, cites reports of Mörmann of 1730 and 1731. We could not open those notes, so we do not know whether he used the same letters, perhaps in their deciphered form at Munich.
- **Not searched:** the letters as received in Munich, where a decipherment may stand; Google Books in full text (it asked for a check that we are human, and we stopped); Rockinger and other printed studies of the Bavarian chancery; French and Austrian editions for 1731.

## Remaining gaps

- open numbers, among them 1007, 1117, 1180, 836, 565, and 401 with a fraction - blocker: workable; for 704, 1330 and 1332 there are now proposals from a clear text (second lot).
- a second copy of the images outside the 17 texts - blocker: workable.
- the month sign of a few drafts - blocker: workable.
- the clear German papers of the Imperial conference in Wien 197, headed in cipher: looked at, not copied - blocker: workable.
- letters as received in Munich - blocker: needs-physical-access.
