# perea1922: two letters from Minatitlán to Félix Díaz, March and May 1922

Status: **already solved** (deciphered in 1922). The key gives 201 of 205 cipher words letter for letter. Every cipher run has its clear written over it by a hand of the time, so the content was already known in 1922. An AI reviewer graded both texts A at the merge (PR #4621); no person has checked them.

CEHM-Carso, Mexico City, Fondo DCXXI (Archivo de Félix Díaz). Typed letters in clear; names and key words are in two-digit numbers. From lead 12919.

[Transcription](transcription.txt) · [key](key.tsv) · [the decipherment of 1922](period_decipherment_DCXXI.4.428.1.tsv) · [checks](verification/) · readings and English in [texts/](texts/)

| Letter | Date | Clean cipher words | State |
|---|---|---|---|
| [DCXXI.4.427.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/427/2/DCXXI.4.427.2.0001.jpg) | Minatitlán, 26 March 1922 (date in cipher) | 144 of 146 | already solved |
| [DCXXI.5.487.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/5/487/1/DCXXI.5.487.1.0001.jpg) | Minatitlán, 20 May 1922 | 57 of 59 | already solved |

**The writer.** The CEHM record of [DCXXI.4.428.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/428/1/DCXXI.4.428.1.0001.jpg) names Carlos Perea in square brackets. That sheet is a decipherment of 4.427.2. We could not read the signatures with certainty. 5.487.1 has the same table and the same place; that it is the same writer is our inference.

## Prior work
- **Both letters are glossed letter by letter**, in pencil, on the pages. The table comes from those glosses.
- **DCXXI.4.428.1 is a typed decipherment of 4.427.2**, made at the time and kept with it.
- **The design of the table is not new.** It is a circle of 37 places, the 27 letters and then the ten figures 0 to 9. Argumedo's table ([argumedo1921](../argumedo1921/NOTES.md), printed by Narváez in 2015) is the letters of the same circle with A at 34, and Pablo García's (DCXXI.5.485.1, in `research/hunt_2026-12-23/mexico5`) has A at 19. Here A is at 23. We found no table with A at 23 written out in this repository. It is a separate target under the rule "one key, one entry"; it could as well stand beside argumedo1921.

Searched on 28 Dec 2026:
- this repository (targets, research, catalogue, `research/leads.json`) and its pull requests, by shelfmark and by name;
- the web, five searches: no reading of these letters came up;
- Cryptiana: the index and the page of unsolved ciphers name no Mexican cipher of this kind;
- Narváez 2015 (*Documenta & Instrumenta* 13, pp. 107-132): pp. 122-128 opened. Its letters from the Félix Díaz papers are those of Argumedo and Wellington, not these.

**Not checked:** the content of DECODE by search (its public list opened, 10,106 records, but our search address was ignored and showed the unfiltered list; the check of 23 Dec 2026 in [perez1923](../perez1923/NOTES.md) went through the full list and found nothing Mexican), HCPortal, Narváez's book of 2019, the other pages of Cryptiana. No claim of priority.

## Key
23 = a, 24 = b ... 37 = ñ, 01 = o ... 12 = z, then 13 = 0 ... 22 = 9. Not seen: 33 (k), 20 (7) and 21 (8), given by the order of the circle only.

Argumedo's letters leave 24 to 33 unused. In this design those ten places would be the figures. That is a guess from the pattern and was not tested.

## Test
The table was taken from the glosses of 5.487.1 and of pages 1 and 3 of 4.427.2. We then hashed it with a protocol, copied page 2 of 4.427.2, hashed the copy, and applied the table once.

- 30 runs, 521 numbers, 25 different, none without a value.
- **All 30 runs give Spanish words or names, letter for letter**; no value had to be changed. The bar was 0.90.
- Score -2.651, against -4.187 for the best of 1000 tables with the letters permuted.
- After the fact: of the 37 settings of the circle, A at 23 scores best; the next is -5.000.

**This is a test of the table, not a blind reading.** The gloss is pencilled between the numbers of the same page and was visible while we copied, and we had looked at the page once before.

Then we opened DCXXI.4.428.1. It has the same words as our page 2, with one real difference: the cipher has *desarmando toda la fuerza*, the sheet "desarmandolo de la fuerza". The sheet leaves out the box number and shortens the address.

Rerun: `python3 verification/test.py`, `python3 decrypt.py`.

## Second copy
Another agent of the same model family copied the numbers of both letters, then the pencil gloss, then the typed sheet, without our copy or the key ([second_copy/](verification/second_copy/), `verification/compare.py`, output in `verification/compare.txt`).

- **Numbers: 1160 in each copy after one correction to ours, one disagreement.** Our first copy had left out three short runs of 4.427.2, on pages 1 and 3 (*jefe*, *mi general* twice). We checked them on the images and added them; the counts above include them. Page 2, used for the test, is the same in both copies.
- **The one disagreement** is in *Díaz* of the address (p1.02): 12 here, 18 there and marked doubtful. A pencil stroke crosses the second figure. The gloss has *z*, so we keep 12.
- **Gloss: 907 of the 916 letters the second copy could set against a number agree with the key.** The nine others: five in p1.01, where the gloss is short and the copy lines it up wrongly; the 12 or 18 above; one *e* for *o* and one *y* for *u*, both marked doubtful; and one *n* for *ñ*, a tilde left out. None speaks against a value of the table.
- The gloss is on the same images, so the second copy of the numbers was not made without seeing it. The agent also saw the typed sheet before it wrote down the gloss.

## What the cipher words say
- **26 March 1922.** The adherence of old companions is reported, with the names of Generals Benito Torruco and Álvaro Talor. The writer wants to be in touch with General Alberto Pineda. General Enrique Díaz has gone over with his men from the canton of Acayucan and asked to serve under Guadalupe Sánchez; Álvaro Díaz and Agustín Reyes are called perjured. The writer says the force was disarmed and that Enrique Díaz fled to Puerto México.
- **20 May 1922.** The writer has a contingent under arms, speaks of the landing of the addressee and of the equipment promised, and names "the 30th or 31st of this month or 1 June" for the movement.

This is what the letters say; it was not checked against other sources.

## Transcription doubts
- `14-18-17-22` (4.427.2, p1.02, the box number) - read: *1549*; checked: image, decode; the sheet of 1922 leaves it out
- `12` (4.427.2, p1.02, in *Díaz*) - read: 12; checked: image, decode, transcription; 18 in the second copy, see "Second copy"
- none on page 2: every figure is legible; the gloss letters over the first two runs are faint

## Remaining gaps
- four slips of the typist (*minatlan, toruco, arma2, mrvimiento*) - blocker: no-key-material; the gloss has the right word
- 33, 20 and 21 - blocker: no-key-material; they do not occur
- no check by a person - blocker: workable

## Escalation
- [ ] siblings: other letters from Minatitlán were not searched for
- [x] clear-pages: all pages of both letters and DCXXI.4.428.1 opened
- [x] known-keys: the tables of the Félix Díaz papers in this repository were tried; none fits, the circle at another setting does
- [x] print: see "Prior work", with what was not checked
- [x] key-rebuild: every number that occurs has a value
- [x] retry: numbers and gloss copied a second time; see "Second copy"
- [n/a] physical: the public scans are legible

## Images
CEHM's public viewer, no login. The page says "Todos los derechos reservados". The scans are linked, not copied; no image is in the repository.
