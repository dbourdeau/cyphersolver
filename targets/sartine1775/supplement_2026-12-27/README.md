# Sartine to La Vallée, 26 June 1775: supplement of 27 December

**1,740 of 1,830 cipher words (95.1%), 90 holes**, by `scripts/count_words.py`; before, 1,735 (94.8%), 95 holes. The five
words come from three code groups that a decipherer of the time wrote out in 1765. This folder adds them to Craig Vander Galien's
[24 December supplement](../supplement_2026-12-24/README.md), which is not changed. Its transcription is used as it stands.

## The witness

Vallière, consul at Algiers, wrote to the duc de Praslin in this code on 11 and 25 January 1765 (Archives nationales, AE/B/I/132,
ff. 36r, 36v, 42r, 45v, 46r). The words were written over the groups at the time. We ordered the reproductions from the archive in
November 2026 while working on Vallière's letter of 1767 (`targets/valliere1767`) and had not compared them with the June 1775 letter
until now. The transcription, [witness_1765.txt](witness_1765.txt), was frozen on 25 November 2026 (sha256 of the working file
a38fcad7097fe7bec2e234c56e0766a0eb99313b1600a1125356110910d4172b), before we knew this letter. No image is included.

| group | 1765 | June 1775 |
|---|---|---|
| **355** = vaisseaux | f. 46r *leur vaisseau* = 539, 355, | f. 142r.13 *ses vaisseaux*; f. 142v.6 *soit vaisseaux, frégates*; f. 143r.8 *Les vaisseaux* |
| **8** = vant | f. 46r *passavant* = 404 510 8; *passavants* = 404 510 8 341 | f. 144v.16 *en se réservant* = 503 294 666 8 |
| **626** = faut | f. 45v *qu'il s'en faut de beaucoup* = 66, 413 626 222 445 | f. 138v.15 *fausse* = 626_/ 341 503 |

A comma or a stroke under a group takes one letter off its value: 355 with the comma is *vaisseau*, 355 without it, as in
June, *vaisseaux*; 626 is *faut*, 626 with a stroke *fau*. The figures of the three groups were looked at again on the 1765 image on
27 December 2026 and are clear.

## The rule

The rule was written and hashed (sha256 19f8adca8d5b3c350e7994e7be865cf2e3bbb600abcdf25ce189bf2671419c71) before the systematic
comparison and the recount, but after a first look in which 355, 437 and 288 had been noticed. A hole is closed only where the period word
facing the group is fixed by its neighbours, the figures are confirmed on the image, and the value gives a French word in June
with nothing supplied, at every place where the group stands.

Seen and **not counted**:

- **377** = navigation? 1765 has *naviguer* = 377/5 122, so 377 less five letters is *navig*; June f. 138r.4 *l'étendue de notre [377]*
  has the group whole. Vallière wrote it whole four times in 1767, where *navigation* fits. The period word shows only the cut form.
- **80** = principaux? 1765 has *printemps* = 80/6 467; 80 less six letters is *prin*. June has *les princip[aux] officier*.
- **677**: 1765 has *et* for 677/3; June 677_// 521 9 would be *établie*. The third letter is known from the sense only.
- **437** = traité (1765, twice). June f. 141v.1 has *des* 437 361; 361 is *le*. If it is a misread 341 (*s*), as at f. 143r.9, the words are *des
  traités*. The June image has to be looked at.
- **288** with a comma is *qu'* in 1765. June f. 147r.11 has it without a mark before 465 = *n*: *à moins [288]n refus* stays open.

1765 also bears out values that rested on the June context or later letters: 183 *tro* (trône), 324 *expedi*, 591 *ns* (pourrons), 613 *notre*, 322 *point*,
326 *car*, 641 *dema*, 587 *bo*. In *a lieu* (f. 36v) 636 stands without a stroke, where the June key has *lieux*; no word changes.

## A check of the whole key

The 24 December key was applied to the 329 groups of 1765 (312 have a value). The decode and the period words have 0.896 of their
letters in common; the best of 200 keys with shuffled values has 0.260 (mean 0.153). This was run after the values above had
been seen and was not registered. Some values of the key were first supported by our 1767 letter, whose key used these pages, so
it is not a fully separate test.

`python3 -IB check.py` rebuilds and counts; `--control` runs the comparison with 1765.

## Credits

The transcription, the key and the reading are Andrew Beling's and Craig Vander Galien's (see the parent folder and the 24
December supplement). The decipherment of 1765 is by an unnamed hand of the time. Brice Dudout, with Claude agents (Opus 5.5 for the
1765 transcription, Opus 5.6 for this supplement): the 1765 pages and the three values. No person has checked this supplement.
