# Munich to the Bavarian envoy in Paris, January 1757 (BayHStA, Gesandtschaft Paris 16): already known in clear; key rebuilt and tested

Status: **already known in clear.** The person who received these three letters wrote the plaintext above the numbers in 1757. Nothing is deciphered by us. What is new is the **key**, cut from that clear text: 362 numbers with a value, out of 380 on the pages. An earlier and poorer form of it, made on small images, was tested on two images kept out and passed with a low rate. **The present key, made again on full-size images of the same pages, has no test of its own**: no page is left to test it on.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies or the reading against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Paris 16** (1757): https://www.gda.bayern.de/mets/eb29b852-b078-4dc5-91e8-0bc655e0f633 . No image is copied here.

| Images | Letter | Numbers | Clear text |
|---|---|---|---|
| 12 right to 14 left | Munich, 24 January 1757, the letter "ostensive" (for showing), signed "B de Schroff" (last letters doubtful here) | 221 | above the numbers; image 12 all in clear |
| 14 right, 15 left | Munich, 25 January, "Monsieur et cher ami" | 73 | above the numbers |
| 22 right to 28 left | 26 January, "Monsieur et tres cher ami", unsigned; a long note in the margin of image 27 | 922 | above the numbers |
| 28 right | slip in clear, bound after the letter | none | a summary of the secret point |

The three letters follow each other: the second calls the first "ma lettre ostensive du date d'hier", the third cites "ma lettre d'avant hier". That one person wrote all three is our inference. The recipient's name is not on these pages; that it is the Bavarian envoy in Paris is inferred from the volume and the contents. The folder `eyck1756` (Gesandtschaft Paris 15, 1756) has a letter plainly signed "B de Schroff", to the same envoy, with the same friend, Preysing, Folard and Branca: this makes the reading of the signature probable. The hands were not compared.

**No passage without clear text was found**, now also on the full-size images. Numbers under a bare ruled line belong to the clear text of the next line, which runs ahead. What the recipient left out is single numbers: 613 and 154 (letter of the 24th), 635 (image 24 left).

**Where the numbers and the clear text differ.** Image 27 right: the clear text has *que l'Electeur voudra faire*, "l'Electeur" added in the margin; the number is 267, *vous* at its nine other places, so the letter says *que vous voudrez faire tout ce que la Cour de France demande*. Image 14 right: *demain je vous écrirai* stands over 110.1046.66.918, *après demain*; "après" is struck in the clear text.

## What the letters say

*24 January, to be shown.* The Elector has heard no more, since Folard left, of the military arrangement planned with "ce ministre", and asks how it was received; the Count of Saint Germain; a quarter of the French subsidies is overdue and a second is falling due: is the attack on Louis XV of 5 January the cause? The bills of exchange go to Count Preysing. The envoy is to keep to the orders that come through Preysing, sometimes through the writer.

*25 January.* Stand firm with me; more tomorrow.

*26 January.* Folard told the writer that the Court of France wishes the Elector to give a corps of troops to the service of Vienna; the writer suspects that Vienna is behind it, after all that was preached "en faveur de la Neutralité", and asks for the envoy's view on a separate sheet. The Elector himself has asked Folard whether France could lend the Count of Saint Germain to arrange his army. The writer advises on the quarrel with Preysing and the bills of exchange. He then denounces "notre intriguant de Branca", who has won over "M. Praitlon"; Praitlon, perhaps with Count Seinsheim, had the Chevalier Du Buat ask Rouillé whether the Elector might send a Bavarian as minister to Paris, take the side of Vienna and make a treaty for auxiliary troops. The note in the margin says that these people serve Vienna at the expense of France. France, says the letter, wanted the envoy's appointment.

`reading/` has the clear text of all three, with the few doubts marked. Who "Praitlon" is (perhaps Praidlohn) and who "Velbruck" is are not settled here; we checked no printed source.

## The cipher

Numbers from 3 to 1284, in no alphabetical order, for words (288 *que*, 10 *de*, 610 *lettre*, 848 *Roi*), syllables (681 *at*, 490 *con*, 1097 *ti*), letters (277 and 503 *e*) and names (900 *l'Electeur*, 1107 *M. Rouillé*, 1201 *M. de Folard*, 1118 *M. le Comte de Preysing*, 1137 *M. Praitlon*, 1147 *le Comte de Seinsheim*, 1284 *Branca*). Common words have several numbers. A name can also be spelled: 893.656.970 *Gué·bri·ant*, 661.1006.579.1055 *Prait·l·o·n*.

`key.tsv`: 220 values of grade A (seen in the clear text at two places or more), 142 of grade B (one place), 10 of grade C (doubtful, not counted). They cover 1,196 of 1,216 numbers. 18 numbers have no value we trust, among them 613, 154, 387, 635, 580, 1095.

**It is not the key of `preysing1762` nor that of `eyck1756`**: of 138 and 118 numbers with a value in both, none has the same. No other key in this repository has these values (search on 900, 1107, 1118 and 1201 with their names, 24 December 2026).

## Test of the first key

*This is the measure made on 24 December 2026 on the key and copies from small images. It is kept as it was and not run again; `verification/fullsize/ERRATUM.md` says what was wrong in that key.*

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

The tested key is `verification/cle-test.tsv`, not `key.tsv`. Of its 182 values of grade A, B or C, 133 stand, 23 are replaced and 26 belong to misread numbers that are not on the pages. The worst case is 10, given as *et*, grade A: it is *de*. The protocol says "199 numbers at most"; the tested table has 200 lines. The hashed file is left as it is.

**No new test.** Images 15 and 25 are spent, and the other full-size pages all served for the key.

## Copies

Two copies of the full-size images (4,703 pixels for two pages) agree on **1,207 of 1,216 numbers (0.993)**; the nine others were settled on enlarged crops, five of them with a doubt left. The first copy is by the agent who made the key, the second by two agents who had not seen it. In `transcription/`, `~` marks a doubtful figure and `?` one not settled; `decryption/` is the key applied by program.

The first copies, from images 900 pixels wide, agreed on 901 of 1,211. **176 of those 901 agreed numbers (19.5%) turn out to be wrong**: two blind copies of one small image share their errors.

Image 6 right (another hand, a letter of 24[?] January) has 41 numbers on which the two small-image copies agree 9 times: copied in `verification/copies/`, not used.

## Limits and open work

- No person has checked the copies, the key or the reading. The values of grade B rest on one place each, and many cuts between neighbouring syllables are our choice.
- Doubtful words: *l'incident* (image 13 right), *reçüe* (13 left), the day of the reply (22 right), *benefice* (25 right), *de lieu et [...]aison* (27 right).
- A test of this key needs another letter in it. Images 6, 41 and 42 have numbers and exist here only as small images; whether they are in this code is not settled. Images 84 to 233 of the volume were not seen.
- **DECODE record R8000** (Haslang, 1757, British Library, Add MS 32270, f. 185) is still to be compared with this key.

## Prior work

This repository, its pull requests and issues (24 December 2026): nothing on Gesandtschaft Paris 16. Images 5, 6, 7, 12, 16, 21 and 29 were opened to look for a separate clear text: only image 12 (start of the first letter) and the slip on image 28 belong here. The live DECODE site was searched on 24 December 2026: no record of this volume; its record R8000 (Haslang, 1757) is of the same year and still to be compared. **Not searched: printed editions, Cryptiana, a biography of the persons named.**

## Provenance of the images

The small images were downloaded on 24 December 2026, 03:00 to 03:07 UTC, by a Claude agent: a fetch loop in a tab of Brice Dudout's own browser on gda.bayern.de, one image about every 5 seconds, 900 pixels wide, images 1 to 83, no refusal, each request in a log; stopped there on instruction. The site's robots.txt answered 404 and its terms of use (CC0 or Public Domain Mark, archive and shelfmark to be cited) say nothing on automated access. No request was made to the site for this folder. The full-size views of images 13-15 and 22-28 came later the same day; their hashes are in `verification/fullsize/IMAGES.sha256`, and the new copy made no request to the site.
