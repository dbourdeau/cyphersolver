# Preysing (Munich) to Eyck (Paris), 1762 (BayHStA, Gesandtschaft Paris 21): key rebuilt from two letters deciphered at the time; a passage of 11 September decoded, not read

Status: already solved at the time, except one passage. Two letters are **already known in clear**, from the text written between their lines in 1762; nothing is deciphered there. What is new is the **key**, tested on a letter kept out (**35 of 39**), again on two pages added later (**77 of 84**), on letters of 1761 from the next volume (**89 of 107**, small images) and on a letter of October 1761 kept out until larger images were taken (**94 of 106**), and one passage of 47 numbers with no clear text above it: **decoded, not read** (27 of 35 words on grade A values, 0.77 for 0.95 needed; six more probable, two open).

Contributed by Brice Dudout, with Claude agents. No person has checked the copies or the reading against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Paris 21**: https://www.gda.bayern.de/mets/55f1bd40-3be4-43f5-b3da-065564881407 . The letters of 1761 are in the volume before, **Gesandtschaft Paris 20**: https://www.gda.bayern.de/mets/e000b315-5e50-4878-83af-8abba12a05b1 (address from our record of the images, not opened again). No image is copied here.

| Image | Letter | Numbers | Clear text |
|---|---|---|---|
| 15 right, 16 left | January 1762, signed "le Comte Max de Preysing" on image 16 | 195 | between the lines, for all but the last six |
| 35 right | 26 February 1762, "Répondu le 11 mars", first page | 129 | between the lines |
| 36, both pages | the same letter, middle | 302 | between the lines |
| 37 left | the same letter, last page, signed "le Comte Max de Preysing" | 80 | between the lines |
| 110 right | Munich, 11 September 1762 | 47 | none |
| 119 right | Munich, November 1762 | 43 | above three lines; **another cipher** |

The date 26 February 1762 stands on image 35, with "Répondu le 11 mars". The date 16 January and the name of the recipient come from our earlier survey of the volume on small images. Images 35 and 37 were added after the first version of this folder; the right page of image 37 is another letter of the same date, in clear.

## The passage of 11 September

> / l'_article_ de ce qu'il vous en _coute_ pour vous _mettre_ en {état} de nous bien _instruire_ de tout ce qui se passe dans les {cabinets} de France et de _Londres_ _relativement_ à la négociation /

Two new blind readers, given the key as it now stands, returned this same sentence with the same marks: **27 words sure** (every value grade A), **6 probable**, **2 restored**, of 35. *France et de Londres* is now supported by a letter of 1761; it rests on one place. The passage stays **decoded, not read**. (The earlier count of 28 sure words let in values seen once; on grade A values it was 23. The bar is now grade A only.)

**What the letters of 1761 say about the missing numbers.** The pages of Paris 20 were copied again from larger images and two agents, who knew neither the passage nor the numbers wanted, shared the clear text among the numbers. Rule set before: a value counts if both copies read the number alike, without doubt, and both agents give the same value there.

| Number | In 1761 | Kept | In the passage |
|---|---|---|---|
| 304 | *la Cour de* **Londres** (166 right, line 3) | yes, grade B, one place | *de France et de Londres* |
| 252 | **instru**-, *instruction*, *instructions* (165 right 2; 198 left 4 and 17) | yes, grade B, the ending varies | *instru-ire* |
| 835 | *prod-u-***ire** (221 left, line 4) | yes, grade B; *re* in 1762 | *instru-ire* |
| 1034 | **ti** (198 left 3 and 18; 221 left 21) | yes, grade A | *rela-ti-ve-ment* |
| 563 | **ve**, *pou-***vés** (seven places) | yes, grade A | *rela-ti-ve-ment* |
| 134 | not found | no | *état* is from the context only; *mesure* or *situation* would fit |
| 889 | not found | no | the end of *cabine-ts*, from the context |

**Correction.** The previous version of this folder said that 134 stood for *co* in *son côté* and so spoke against *état*. That was a misreading of small images: both new copies have **104** there (115 left, line 15). 134 does not occur in the pages copied from Paris 20.

**How far the small images could be trusted.** Of the 55 values given as provisional in `verification/suite-paris20/EXTENSION-900px.tsv`, 31 are confirmed as they stood, 7 have another value or cut, and 17 are not in the new key, several because the number itself had been misread. That file is kept as a record and should not be used.

## The cipher

Numbers from 13 to 1148, in no alphabetical order: whole words (1042 *nous*, 96 *pour*, 209 *avoir*), syllables (953 *fi*, 471 *pen*, 978 *ons*), letters (608 *t*, 785 *l*). The commonest words have several numbers (*de* 633, 681, 1088; *et* 549, 713, 814; *que* 128, 409, 929). 118, 147, 1037, 1044 and 1078 stand for nothing; 147 and 1037 fall at pauses. `key.tsv` has 230 values of grade A and 165 of grade B; 29 numbers of the letters of 1762 have none, four of them doubtful figures.

The clear text runs ahead of its numbers, by up to three lines. That is why image 16 seems to have none: *la somme qui doit | nous être payé comptant dans | le courant de ce mois ci* is written on image 15, and its numbers go on to the second line of image 16 (*nous* 1042, *le* 476, *de* 681 are known from elsewhere).

One to four strokes stand under some numbers. The same number occurs with and without; we found no rule.

## Test

Protocol, measuring program and rule for choosing the part kept out were hashed before any copy was made (local hashes only). The rule chose the January letter. An agent that had seen only the February letter made the key.

| | In place | Best of 5,000 permuted keys | Required |
|---|---|---|---|
| grade A, two letters or more | **35 of 39 (0.897)** | 0.564 | 0.80, 25 places, 0.30 above the control |
| grades A and B (no criterion) | 51 of 63 (0.810) | 0.349 (1,000 keys) | |

Measured once. "In place" means that the values can be laid in order on the clear text, each within one line of its own; this is a looser test than number by number, hence the high control. The margin over the control is 0.333 for 0.30 required.

Two changes were made before any key or measure, both dated in `verification/`: a wider window, when the masked images showed the shift of the clear text; and the pages of the second copy put in the order of the first, because the program had found no match at all between copies in different page orders.

**Second test, on images 35 and 37.** The key published first in this folder (from images 15, 16 and 36), unchanged, was measured on these two pages, which it had never seen. Protocol and key were hashed before the images were opened, copies before the measure; same program and same bar. All lines count: 209 numbers, 206 the same in both copies.

| | In place | Best of 5,000 permuted keys | Required |
|---|---|---|---|
| grade A, two letters or more | **77 of 84 (0.917)** | 0.393 | 0.80, 25 places, 0.30 above the control |
| grades A and B (no criterion) | 104 of 117 (0.889) | 0.265 | |

Measured once. Two reserves: images 35 and 37 belong to the same letter as image 36, which had served for the key, so this tests the values on new text but not on another letter; and the clear text was not copied from masked images this time (two blind copies, the first gives the same score).

**Third test, on five letters of 1761 (Gesandtschaft Paris 20).** The volume before this one holds letters from the same Preysing to the same envoy, with the same kind of figures and the clear text of the time between the lines. The key as it stands in `key.tsv`, hashed before any copy, was measured on ten pages of June to October 1761 (images 114 right, 115 left, 165 right, 166 and 198 both pages, 197 right, 210 left, 222 left). These texts are **already known in clear**.

| | In place | Best of 5,000 permuted keys | Required |
|---|---|---|---|
| grade A, two letters or more | **89 of 107 (0.832)** | 0.402 | 0.80, 25 places, 0.30 above the control |
| the same, other copy of the clear text | 86 of 107 (0.804) | 0.393 | |
| grades A and B (no criterion) | 112 of 144 (0.778) | 0.292 (1,000 keys) | |

So the code was in use from June 1761 to September 1762, and the key holds on letters it had never met. The reserve is the size of the images: 900 pixels for two pages, about 300 for a page. Only 266 of the 764 numbers were copied alike and without a doubtful figure by both copyists, and only those count. Two copies of the same small image count for one: they show that the reading is stable, not that it is right.

**Fourth test, on a letter of 16 October 1761 (Gesandtschaft Paris 20, images 220 right and 221 left).** It had been copied from small images, never measured, and kept for larger ones. Protocol hashed before any copy from the larger images, copies and keys before the measure; same program, same bar, one run. All 241 numbers were copied alike by both copyists. The text is **already known in clear**. `key.tsv` as published was measured, then the key with ten pages of Paris 20 added (images 114, 115, 165, 166, 197, 198, 210, 222; the October letter not among them).

| | In place | Best of 5,000 permuted keys |
|---|---|---|
| published key, grade A, two letters or more | **94 of 106 (0.887)** | 0.330 |
| longer key, the same | **116 of 130 (0.892)** | 0.315 |
| only the values new or raised to A in the longer key | **26 of 28 (0.929)** | 0.429 |

Both copies of the clear text give the same scores. Nine of the fourteen misses of the longer key stand on three lines in a row (220 right 8 and 9, 221 left 1), where the clear text runs more than one line ahead, outside the window of the program.

Larger images changed the copies more than the key: on the same twelve pages the two copyists agree without doubt on **1003 of 1007** numbers, against about a third on images 900 pixels wide.

**A failed test, on a letter of November 1756 (Gesandtschaft Paris 15, images 300 right and 301 left).** Same key, same bar: **17 of 26 (0.654)**, best permuted key 0.538. The margin is 0.116 for 0.30 required, so **we do not say that this letter uses the same code**. The two copies of its clear text also disagree on 24 of about 118 words. Larger images have since been taken; it was not measured again.

The key of the third test adds the January letter, then images 35 and 37, to that of the first. `key.tsv` now adds the ten pages of Paris 20 and, after the fourth test, the October letter; in this last form it has no score of its own. Where the letters of 1761 disagree with the old key the majority decides: 556 (*bons*, *ses*), 471 (*pen*, *pens*), 795 (*avec*, *avé*) and 988 (*subside*, *subsides*) fall from A to B; 144, 518, 761 and 945, seen once before, change value. Seven doubtful numbers were looked at again on the image after the test: three settled, four left as "?". On images 35 and 37 three were settled in the same way (292, 813, 679).

## Copies

Images 35 and 37: two blind copies of the 209 numbers, two of the clear text; the numbers differ only by three doubtful figures. The rest, first version. Numbers: two blind copies, 587 numbers each, no line of different length; they agree without a doubtful figure on 301 of 302 (February), 188 of 195 (January) and 47 of 47 (September). Clear text: two copies of images 15 and 36, the second from images where the lines of numbers were covered by grey bands (the tops of some figures still show). They differ in spelling, capitals and marks of doubt, and in whether two endings on image 15 (lines 19 and 21) are struck out.

## Limits

- All copyists and readers are Claude agents; blind copies by the same model are not fully independent.
- Third test: the coordinator looked for the six missing numbers in the copies of 1761 after the test, which is why the clear text was then shared out by two agents who did not know them. A first run used an empty key by mistake and measured nothing (`verification/suite-paris20/AMENDEMENT-2.md`).
- The two copies of the clear text of 1761 disagree on 53 of about 570 words.
- The coordinator had seen all five images, the page kept out included, before the test; he made neither the copies nor the key of the test.
- 165 values rest on one place or disagree. Three of the six probable words of September (*article*, *instruire*, *Londres*) rest wholly on such values.
- Fourth test: the coordinator had seen neither page before the measure, but had seen one page and one band of Paris 20 (image 115), and knew the six numbers wanted; he made no copy and shared out no clear text. The larger images are screen captures: on three pages the mouse pointer hides part of a figure or word.
- How the images of Paris 20 were taken, from the log of the agent who took them: page by page in Brice Dudout's own Chrome, one tab, by moving through the viewer and capturing the screen (1568 x 678 pixels, up to four bands a page), no script and no curl, on 24 December 2026, after reading robots.txt (none found) and the conditions of use of gda.bayern.de (CC0 or Public Domain Mark). The present work made no request to that site.
- Five values are not settled by the new pages: 102 is *ser* or *er*, 509 *venu* or *nu* (*con-te-nu*), 560 *désirs* or *désire*, 135 *e* once stands for nothing, 874 *s* does not fit one place (image 35, line 17). The division of *avons fait*, *la Cour Palatine*, *goût*, *attiré*, *doivent* and *craints* among their numbers is left open.
- The coordinator had seen images 35 and 37, and read their copies, before the second test was run; the program and the key were fixed.
- Image 119: one copy of its clear text, two of its numbers. No key is given: 43 numbers are too few to test one.
- Protocol, programs and copies are in French.

## Prior art (23 Dec 2026)

This repository, its pull requests and issues: nothing on Preysing and Eyck. The Bavarian code of 1799 (`cetto1799`) has numbers above 1000 only and is another one. DECODE, public search: nothing for "Eyck"; for "Preysing" one record, R8003, a numerical key marked "Haslang, Preysing &c." (British Library, Add MS 32270 f. 189). **DECODE R8003, Haslang, BL Add MS 32270 f. 189, compared: a different key.** That table runs from 1 to 1000, ours to 1136. An agent who had not seen our key copied its entries for our numbers: of the 175 numbers with a value in both, **none has the same value** (0 of 80 for grade A; entries shuffled at random give 0.3 on average). It does not give the clear text of image 119 either. The image was seen through an account and is not reproduced here, nor is the table. Two web queries, and a third when images 35 and 37 were added, found no edition; DECODE was not asked again then. Printed editions, biographies and Cryptiana were not searched.

**24 Dec 2026, for Paris 15 and 20:** repository, pull requests and issues again, two web queries: nothing. DECODE was not asked again. Later the same day, open pull requests, issues and the repository once more: nothing new. No new web search was made for the larger images.

## Remaining gaps

- The 29 numbers of 1762 without a value, 134 and 889 among them - blocker: workable; other glossed letters of the same years, in Paris 20 or 21, may hold them.
- Passage of 11 September, eight words of 35 not sure (six probable, two restored) - blocker: workable; needs a glossed place for 134 and 889, and a second one for 304, 407, 252 and 835.
- Letter of November 1756, Paris 15, images 300 right and 301 left - blocker: not-attempted; failed the test on small images, larger ones have been taken and not used.
- Private letters of 1756, Paris 15, numbers up to 939: moved to their own folder, `eyck1756`, sent separately. They are in another code. The earlier version of these notes said that they were in Preysing's own hand; their text speaks of him as another person, so that was wrong.
- Image 119, November 1762, another cipher - blocker: too-short; 43 numbers.
- Strokes under the numbers - blocker: not-attempted; copied in `verification/copies/n1.txt`, no rule found.

## Escalation

- [x] siblings: Paris 20 (1761), same code, tested on small images, then on larger ones; Paris 15 (1756), one letter tested, failed; the rest of Paris 21 was seen on small images only.
- [x] clear-pages: text between the lines of images 15, 35, 36 and 37; none above the passage of 11 September.
- [x] known-keys: DECODE R8003 and `cetto1799` compared, other keys.
- [ ] print: see "Prior art"; printed editions not searched.
- [x] key-rebuild: the January letter, then images 35 and 37, then twelve pages of Paris 20, each added after the tests.
- [x] retry: the passage of 11 September with images 35 and 37, then with Paris 20: 27 of 35 words on grade A values, still not read.

## Files

`transcription/`, `decryption/` (key applied, nothing corrected), `reading/` (with English translations), `key.tsv`, `verification/` (protocol, amendments, hashes, copies, tested key `cle-test.tsv`, programs, result `MESURE.txt`; the second test is in `verification/suite-035-037/`, the third, the failed one and the provisional values in `verification/suite-paris20/`; the fourth test, on larger images, in `verification/suite-pleine-taille/`).
