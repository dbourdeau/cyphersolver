# Vienna, June to October 1724 (BayHStA, Gesandtschaft Wien 147): the key of `mirandola1723` passes on two openings of Bavarian drafts, read in part

Status: **read in part**. Two isolated openings from the middle of two German drafts. The key of `mirandola1723`, frozen before the copies, beats every shuffled key on them. 68 cipher words: 59 sure (0.867), 3 probable, 5 supplied, 1 open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 147, dated 1724 in the archive's list, https://www.gda.bayern.de/mets/c460eef5-ad54-4bed-946c-e1e946fe66d5. The covers name the Cifuentes affair.

| Image | Date | What | State |
|---|---|---|---|
| 133 left and right | between 7 June (image 127) and 30 June 1724 (image 187) | two pages from the middle of a draft | read in part |
| 277 left and right | between 9 August (image 241) and 22 October 1724 (pencil date, image 313) | two pages from the middle of a draft | read in part |

The dates come only from the neighbouring pages, seen on small images. Neither page names its writer or addressee. Drafts of 1725 from the same legation are by Franz Hannibal von Mörmann (`moermann1725`); we take him as the likely writer.

**Is there a clear text of the time?** None on these two images. The dispatches received in Munich were not seen.

## What they say

An envoy's report of talks, not established facts. Words in {braces} rest on context.

- **Image 133.** The Emperor and one Empress visited the other in her retreat and took her along *auf die paiss*, which we understand as hawking. So she could say no more, but she then asked the first Empress to speak with the Emperor. She has also written to her, and assures the envoy that she will see to everything.
- **Image 277.** The envoy gives thanks for what has been done. The satisfaction, he remarks, would be rather small, but he hopes that by the grace of the two Empresses something {better} will follow. He is told that there are several projects for settling the matter.

**Two Empresses.** The key has *kayserin* for both 718 and 721. Words written above the numbers in 1720 give "regierende" (the reigning one) for 718 and "Kayserin Amalia" for 721 (`moermann1720b`, PR #3960). `moermann1725` (PR #3965) found the same from the sense. The German text does not mark the difference; the translation does.

The "satisfaction" is probably the one asked of Count Cifuentes, the subject of the drafts of early 1725 in `moermann1725`. These four pages do not name him.

## Test

Protocol, keys, programs and image strips were hashed before the copies, the copies before the run (local hashes only). One run. The score is that of a German letter model where two neighbouring numbers meet.

| Test | Numbers with a value | Pairs | Score | Best of 200 shuffled | 200, equal length | |
|---|---|---|---|---|---|---|
| 1. **`mirandola1723` alone**, grades A and B, both images | 127 of 148 | 96 | **-2.488** | -3.089 | -3.153 | passed |
| 2. `moermann1726e` without grade D, both images | 145 of 148 | 118 | **-2.420** | -3.233 | -3.445 | passed |
| 3. the same, image 133 alone | 113 of 114 | 95 | **-2.327** | -3.120 | -3.397 | passed |
| image 277 alone, for information | 32 of 34 | 23 | -2.801 | -2.933 | -3.055 | too short |

Required: 40 pairs and a score above all 400. Image 277 alone has 23 pairs, and among 5,000 shuffled keys some score higher (-2.600), so by itself it proves nothing; it rests on the common key and on the sense. With a French model test 2 gives -2.977.

**Known before the test.** The coordinator had seen both images, and the words *satisfaction* on image 277 had been recognised with the key. Test 3 leaves that image out.

The two blind copies agree on all 148 numbers. Of the 29 places settled on the image, nearly all are clear words (`verification/settled-places.tsv`); the coordinator then knew the key.

## Counts

| Image | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 133 | 51 | 45 | 1 | 4 | 1 | 0.882 | 0.901 |
| 277 | 17 | 14 | 2 | 1 | 0 | 0.823 | 0.941 |
| together | 68 | 59 | 3 | 5 | 1 | 0.867 | 0.911 |

"Sure" means that every number has a value of the sibling folders outside grade D and that the word is whole.

- **Probable** (grade D): 667 *ich*, 1122 *unter* (*durch* would also fit), 380 *besser*.
- **Supplied:** *reden*, where the number is 221 *ti* instead of 201 *re*; *versicheret*, 1121 *von* instead of 1120 *ver*; *weitere* and *vertriesslichkeit*, each short of a letter or two; *derselben*, where the key has *dieselbe*. Both numbers are plain on the image, so the slips are the writer's if the reading is right.
- **Open:** *er* at the top of 133 left, perhaps the end of a word.

**Second reader.** Another agent read the settled numbers with the key, without seeing our reading. It marked the same 59 words as sure and made the same five corrections (`verification/second_reader.txt`). It could not read the abbreviated clear words of 277 left, lines 9 to 12; ours stand in brackets with a question mark.

## Key (`key.tsv`)

The 407 numbers of `moermann1726e` (PR #4033), unchanged; the last column but one counts the places here. No new value: all 67 different numbers on these pages were already in it. `verification/key-frozen.tsv` is the copy that was hashed.

## Prior work

- In this repository: `mirandola1723` (key, PR #3366) and the folders of the same code from 1719 to 1726. A search of files, issues and pull requests found nothing on Wien 147.
- **Not consulted:** DECODE, Cryptiana, printed works on the Bavarian legation and on Cifuentes.

## What remains

Only 2 openings are read here. Small images of every sixth opening show cipher on more than 30 of 70, in German drafts from February to December 1724.
