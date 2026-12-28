# Wien 196/2 and 197, August to December 1731: the small German code

Status: decoded, not read. 866 cipher words: 728 sure (84.1 %), 110 probable, 0 supplied, 28 open; sure and probable together 96.8 %. The published key is applied unchanged. No person has checked the copies against the images.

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
| 196/2 | image 11 | 11 | 4 | 5 | 0 | 2 | 0.364 | 0.818 |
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
| both | together | 866 | 728 | 110 | 0 | 28 | **0.841** | 0.968 |

## What they say

This is what an envoy reports of talks, not established facts. Words in {braces} are probable. Fuller summaries are in `reading/wien197-german_en.md` and `reading/wien196-2-german_en.md`.

- **August.** The dispute over the renunciation of the Archduchesses and the Emperor's settlement of his succession. The draft asks how the {Pope} would act if the lands were to be divided, and cites a printed work of moral theology on war, on whether he can {forbid} a war for the common good; author and title fit A. T. Schiara, *Theologia bellica* (Rome 1702, reprinted in Germany in 1707). Book listings found by a web search confirm author, title and dates; we did not open the book. We could not check the numbers of the "difficulties" that the draft cites.
- **3 October.** The Palatine court will not give the guarantee unless the Emperor secures what was promised about {Jülich} and {Berg}.
- **8 December.** French letters from Munich are said to show that the court there has long known almost whole passages of what the Imperial envoys are to negotiate.
- **29 December.** After the Bavarian vote the Emperor's {confessor} tells Mörmann that it held unseemly things and hurts the Emperor.

## Values

The key is not changed. Proposals and contradictions, "proposed, not validated", are in `verification/late-1731/proposed-values-small-code.tsv`.

## Prior work

- **In this repository** (main, pull requests, issues): the two volumes stand in `research/leads.json` (leads 12906 and 12907) and as a gap in `moermann1731`. We found no copy or reading of these pages.
- **DECODE** (public record list, 28 Dec 2026, no account): no record for "Mörmann" or "Wien197". The first of eight pages for "Bavaria" (154 records) and the first page for "1731" and "Gesandtschaft" show nothing of this legation; the further pages were not opened.
- **Cryptiana** (S. Tomokiyo): no title in the list of articles names Bavaria or this envoy. "Some German Ciphers: 1540-1815" has Bavarian ciphers of the 16th century and of the Napoleonic years, none of 1700-1745.
- **Print:** a web search found no edition or decipherment of these drafts. It shows that M. Braubach, *Prinz Eugen von Savoyen*, vol. 4, cites reports of Mörmann of 1730 and 1731. We could not open those notes, so we do not know whether he used the same letters, perhaps in their deciphered form at Munich.
- **Not searched:** the letters as received in Munich, where a decipherment may stand; Google Books in full text (it asked for a check that we are human, and we stopped); Rockinger and other printed studies of the Bavarian chancery; French and Austrian editions for 1731.

## Remaining gaps

- open numbers, among them 1007, 1117, 1180, 836, 704, 1330, 1332, and 401 with a fraction - blocker: workable.
- a second copy of the images outside the 17 texts - blocker: workable.
- the month sign of a few drafts, and the pages of both volumes not looked at - blocker: workable.
- letters as received in Munich - blocker: needs-physical-access.
