# Preysing (Munich) to Eyck (Paris), 1762 (BayHStA, Gesandtschaft Paris 21): key rebuilt from two letters deciphered at the time; a passage of 11 September decoded, not read

Status: already solved at the time, except one passage. Two letters are **already known in clear**, from the text written between their lines in 1762; nothing is deciphered there. What is new is the **key**, tested on a letter kept out (**35 of 39**), and one passage of 47 numbers with no clear text above it: **decoded, not read** (20 of 35 words on grade A values; 26 with values seen once).

Contributed by Brice Dudout, with Claude agents. No person has checked the copies or the reading against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Paris 21**: https://www.gda.bayern.de/mets/55f1bd40-3be4-43f5-b3da-065564881407 . No image is copied here.

| Image | Letter | Numbers | Clear text |
|---|---|---|---|
| 15 right, 16 left | January 1762, signed "le Comte Max de Preysing" on image 16 | 195 | between the lines, for all but the last six |
| 36, both pages | February 1762 | 302 | between the lines |
| 110 right | Munich, 11 September 1762 | 47 | none |
| 119 right | Munich, November 1762 | 43 | above three lines; **another cipher** |

The dates 16 January and 26 February and the name of the recipient come from our earlier survey of the volume on small images; they are not on the five images used here. Images 35 and 37, the rest of the February letter, were not available at full size and are not copied.

## The passage of 11 September

> / l'article de ce qu'il vous en _coute_ pour {vous} _mettre_ en {état} de nous bien {instruire} de tout ce {qui} se passe dans les {cabinets} de France et de [304] {relativement} à la négociation /

Two blind readers gave the same sentence, with the same 26 words sure; one of them left *instruire* open. 304 is a court or a country and is not read. Values the context suggests, **proposed only and not in `key.tsv`**: 249 *vous*, 134 *état*, 321 *qui*, 889 *ts*, 1034 *ti*, 563 *ve*.

## The cipher

Numbers from 13 to 1136, in no alphabetical order: whole words (1042 *nous*, 96 *pour*, 209 *avoir*), syllables (953 *fi*, 471 *pen*, 978 *ons*), letters (608 *t*, 785 *l*). The commonest words have several numbers (*de* 633, 681, 1088; *et* 549, 713, 814; *que* 128, 409, 929). 118, 1044 and 1078 stand for nothing. `key.tsv` has 98 values of grade A and 129 of grade B; 35 numbers have none.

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

`key.tsv` adds the January letter afterwards and has no score of its own. Seven doubtful numbers were looked at again on the image after the test: three settled, four left as "?".

## Copies

Numbers: two blind copies, 587 numbers each, no line of different length; they agree without a doubtful figure on 301 of 302 (February), 188 of 195 (January) and 47 of 47 (September). Clear text: two copies of images 15 and 36, the second from images where the lines of numbers were covered by grey bands (the tops of some figures still show). They differ in spelling, capitals and marks of doubt, and in whether two endings on image 15 (lines 19 and 21) are struck out.

## Limits

- All copyists and readers are Claude agents; blind copies by the same model are not fully independent.
- The coordinator had seen all five images, the page kept out included, before the test; he made neither the copies nor the key of the test.
- 129 values rest on one place or disagree. Six of the 26 sure words of September rest on such values.
- Image 119: one copy of its clear text, two of its numbers. No key is given: 43 numbers are too few to test one.
- Protocol, programs and copies are in French.

## Prior art (23 Dec 2026)

This repository, its pull requests and issues: nothing on Preysing and Eyck. The Bavarian code of 1799 (`cetto1799`) has numbers above 1000 only and is another one. DECODE, public search: nothing for "Eyck"; for "Preysing" one record, R8003, a numerical key marked "Haslang, Preysing &c." (British Library, Add MS 32270 f. 189). **DECODE R8003, Haslang, BL Add MS 32270 f. 189, compared: a different key.** That table runs from 1 to 1000, ours to 1136. An agent who had not seen our key copied its entries for our numbers: of the 175 numbers with a value in both, **none has the same value** (0 of 80 for grade A; entries shuffled at random give 0.3 on average). It does not give the clear text of image 119 either. The image was seen through an account and is not reproduced here, nor is the table. Two web queries found no edition. Printed editions, biographies and Cryptiana were not searched.

## Remaining gaps

- 304 (a court or a country) and the other 34 numbers without a value - blocker: workable; images 35 and 37 carry the rest of the February letter in this cipher and are not copied.
- Passage of 11 September, nine words not sure - blocker: workable; the same two images may confirm 249, 134, 321, 889, 1034 and 563.
- Image 119, November 1762, another cipher - blocker: too-short; 43 numbers.
- Strokes under the numbers - blocker: not-attempted; copied in `verification/copies/n1.txt`, no rule found.

## Escalation

- [ ] siblings: images 35 and 37 not copied; the rest of the volume was seen on small images only.
- [x] clear-pages: text between the lines of images 15 and 36; none above the passage of 11 September.
- [x] known-keys: DECODE R8003 and `cetto1799` compared, other keys.
- [ ] print: see "Prior art"; printed editions not searched.
- [x] key-rebuild: the January letter added after the test.
- [ ] retry: the passage of 11 September, once more values are known.

## Files

`transcription/`, `decryption/` (key applied, nothing corrected), `reading/` (with English translations), `key.tsv`, `verification/` (protocol, amendments, hashes, copies, tested key `cle-test.tsv`, programs, result `MESURE.txt`).
