# Munich to the Bavarian envoy in Paris, January 1757 (BayHStA, Gesandtschaft Paris 16): already known in clear; key rebuilt and tested

Status: **already known in clear.** The person who received these three letters wrote the plaintext above the numbers in 1757. Nothing is deciphered by us. What is new is the **key**: 192 numbers with a value, cut from that clear text and tested on two images kept out. The test was passed with a low rate, on small images.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies or the reading against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Paris 16** (1757): https://www.gda.bayern.de/mets/eb29b852-b078-4dc5-91e8-0bc655e0f633 . No image is copied here.

| Images | Letter | Numbers | Clear text |
|---|---|---|---|
| 12 right to 14 left | Munich, 24[?] January 1757, "ma lettre ostensible", signed "B. de Schroff" (reading uncertain) | 221 | above the numbers; image 12 all in clear |
| 14 right, 15 left | Munich, 25 January, "Monsieur et cher ami" | 73 | above the numbers |
| 22 right to 28 left | 26 January, "Monsieur et très cher ami", unsigned | 917 | above the numbers, partly too faint or small to read |
| 28 right | slip in clear, bound after the letter | none | a summary of the secret point |

The three letters follow each other: the second calls the first "ma lettre ostensible du date d'hier", the third cites "ma lettre d'avant hier". That one person wrote all three is our inference. The recipient's name is not on these pages; that it is the Bavarian envoy in Paris is inferred from the volume and the contents.

**No passage without clear text was found** on these images. A line that seems bare (image 14 left, fourth line of numbers) is covered by the gloss above it, which runs ahead of the numbers: *s'at-tend d'une re-ponse à moi*. Two single numbers (342 or 377 before "l'Electeur" on image 22, 416 on image 26) have none.

## What the letters say

The Elector is surprised that a quarter of the French subsidies is overdue, asks whether the attack on Louis XV of 5 January explains it, and wants the bills of exchange sent to Count Preysing. In private, the writer reports that the Chevalier de Folard told him the Court of France wishes the Elector to give a corps of troops to the service of the Court of Vienna, and suspects that the idea came from Vienna. `reading/` has the clear text as far as we could read it, with doubts marked; the third letter is far from complete.

## The cipher

Numbers from 5 to about 1284, in no alphabetical order, for words (288 *que*, 610 *lettre*, 706 *cour*), syllables (681 *at*, 489 *bu*, 620 *er*) and names (900 *l'Electeur*, 1107 *M. Rouillé*, 1201 *M. de Folard*, 1118 *M. le Comte de Preysing*). Common words have several numbers (*que* 288, 741, 984; *et* 10, 58, 77; *vous* 267, 290, 888; *à* 110, 282, 532). Values that hold across letters: 681 *at* in *attribuer, s'attend, attention, Buat*; 655.193.1097.620 *qu-ar-ti-er*, and 1097 *ti* again in *tertium*; 1016 *ze* in *zele* and *Sandizel*; 918 *main* in *demain, sous main, Germain*.

`key.tsv`: 64 values of grade A (two places or more), 128 of grade B (one place, or two weak ones), 18 of grade C (doubtful, not counted). They cover 705 of 1,211 numbers in one copy and 732 of 1,212 in the other.

**It is not the key of `preysing1762`**: there the Elector is 958 and 930 is *il*; here they are 900 and *par*. No other key in this repository has these values (search on 900, 1107, 1118 and 1201 with their names, 24 December 2026).

## Test

Images 15 and 25 were set apart on their numbers alone, before any image of the volume was opened in this work. Two agents copied them; their reports gave no content. Copies, key, program and rule were hashed before the measure (local hashes only). Measured once: a value counts when it is found, in order, in the clear text of its run of numbers.

| | Found | Rate | Best of 600 keys with shuffled values | Required |
|---|---|---|---|---|
| copy 3 | 22 of 57 | **0.386** | 0.246 | 0.30 and above every shuffled key |
| copy 4 | 21 of 54 | **0.389** | 0.259 | the same |

Passed. What limits it:

- The bar of 0.30 was set after seeing the same measure on the working images (0.589 and 0.535), where unread gloss words and doubtful figures already cap it.
- Only 57 of the 156 numbers kept out had a value in the key.
- Part of the misses are copying errors: both copyists read *de Preysing* as "Detruyning", and *votre zele* 223.1016.72 as 223.1096.72.
- The key builder knew eight pairs beforehand from a survey note that did not say which image they came from.

`key.tsv` differs from the tested key (`verification/cle-test.tsv`): 26 values were set or changed after images 15 and 25 were opened, some of them on images 13 to 28 that had served for the key, and four entries were dropped. They are marked "after the test" and have no score of their own. The protocol says "199 numbers at most"; the tested table has 200 lines. The hashed file is left as it is.

## Copies

Images are 900 pixels wide for two pages, about 330 for a page. Two agents, blind to each other, copied numbers and clear text of the working images: they give the same number for 802 of 1,099 (this count includes image 6). With images 15 and 25: 901 of 1,211. Two copies of one small image count as one witness. In `transcription/`, a number the copies give differently is written `a|b`; `decryption/` is the key applied by program.

Image 6 right (another hand, a letter of 24[?] January) has 41 numbers on which the copies agree 9 times: copied in `verification/copies/`, not used.

## Limits and open work

- Full-size images of 13-15 and 22-28 would settle most doubtful figures and unread gloss words. They were not requested.
- Images 84 to 233 of the volume were not seen.
- Images 41 and 42 hold official letters with numbers and clear text of the time. A link with the code of Preysing's letters of 1756 (Gesandtschaft Paris 15, `preysing1762`, "code A") is possible and **not settled**; nothing of them is used here.
- A name written 893.656.970 (images 26 left and right), 661.1006.579.1055 and 1147 are not read.

## Prior work

This repository, its pull requests and issues (24 December 2026): nothing on Gesandtschaft Paris 16. Images 5, 6, 7, 12, 16, 21 and 29 were opened to look for a separate clear text: only image 12 (start of the first letter) and the slip on image 28 belong here. **Not searched: the live DECODE site, printed editions, Cryptiana, a biography of the persons named.**

## Provenance of the images

Downloaded on 24 December 2026, 03:00 to 03:07 UTC, by a Claude agent: a fetch loop in a tab of Brice Dudout's own browser on gda.bayern.de, one image about every 5 seconds, 900 pixels wide, images 1 to 83, no refusal, each request in a log; stopped there on instruction. The site's robots.txt answered 404 and its terms of use (CC0 or Public Domain Mark, archive and shelfmark to be cited) say nothing on automated access. No request was made to the site for this folder.
