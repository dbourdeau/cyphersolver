# Round 4 (1 Jan 2027): why the holes were there, the corrected key, and the two bare pages read

Work by AI agents for Andrew Beling. Independent AI check; no person has compared the readings with the scans.

## What was Jason Alan Merchant's, and what is new here
On 10 Dec 2026 (issue #1650 and gist 1ff9ed3facec7ba3335d3ec07d5081d6, filed here as `lead2330/`) Jason Alan Merchant published, for two other leaves in this key
(427 cc. 48r and 237r):
- the dot rules: a pair of letters with dots above is a null, and a dot above a high pair makes a word sign;
- the letters 18 q, 30 i, 40 o, 11 f, 22 z, 50 u;
- the words non (38^), per (52^), come (53), più (55^), quel (67^), quale (68^), V. Ecc.a (65), con (93/43), il (y3 = 93), et (23), Duca (given as 84, which is 54), and che as 42/92.

We used neither those leaves nor those values to build the key, but we knew them, and **with the round-2 table and Merchant's values alone, on the corrected copy, 266 of the 291 words
already read (105 on c. 386, 161 on c. 675)**. Merchant did not publish a reading or a decode of either page.

New here: the corrected copies of both pages (the figures 4, 9 and 15 told apart, dots kept); the same values found again under words of the time on the three glossed pages, seen on the
images; the values danari (58), Re (77^), Imperatore (87) and Monsignor (28^), which add the last 7 words, and qua (70^, 71^), Venetia (97^) and Mirandola (31), which these two
pages do not use; the finding that 53^, 68 and 69 without their usual dot are other signs; both readings, the translations and the counts.

## Gabbrielli's table of 1865, seen after the readings were posted
P. D. Gabbrielli's "Alfabeti delle Cifre del Carteggio Universale di Cosimo I" (ASF, 1865) has a table headed "Babbi Francesco", 1555, filze 444 and 445 (DECODE R6095), and a twin headed "Anonimo"
with Babbi's name as a guess (R6062). `gabbrielli_r6095.tsv` is our transcription; `with_gabbrielli.py` makes the comparison and the second count. Our key and both readings were finished before it was seen.

**It confirms the key, but does not prove it.** Of the 48 signs in `key.tsv` 43 have the same value. The volume does not say where its tables come from; this one may have been rebuilt from these same letters,
or copied from a period key. So it is not counted as an independent witness, and **the two counts are kept apart**:

| page | words | our key, as posted | with Gabbrielli's table | the same, image alone |
|---|---|---|---|---|
| 445 c. 386 | 116 | 106 (91.4%) | 112 (96.6%) | 106 |
| 402 A c. 675 | 175 | 167 (95.4%) | 172 (98.3%) | 140 |
| both | 291 | 273 (93.8%) | 284 (97.6%) | 246 (84.5%) |

**The five differences**, decided by the decipherments of the time and the sentence. None changes a count.
- 9 with a dot below = b: the table writes 9 without a dot. The dot is plain on the leaves (habbi, buona), and a figure alone must have one. We keep the dot.
- 24 = l: the table has only 14 = l, and 24 = Arcivescovo. Every "24" stands inside a word with l, so the value is sure; the sign is most likely a joined 14. Value kept.
- 31 = Mirandola: the table has 31 with a dot above for Mirandola and 31 for Alemanni. The words of the time over 444 c. 113 say "alla Mirandola"; no dot is to be seen on that figure. The word is right there; as a rule the
  dotted form is the better one, and the writer probably left the dot out.
- 71 with a dot above = qua: doubtful, not to be relied on (it stays in `key.tsv` only so that the posted count can be rebuilt). The table has Que, and qua only for 70. On 444 c. 127 L01 ("tornato qua") the second figure is a small open shape that could be a 0. Not used on the two pages.
- 77 with a dot above = Re: the table has Re di Francia, and Re for 75. The slip has "servitio del Re" and the King of France suits the sense on both pages. Both fit; the readings keep "Re".

**The open signs.** 51^ Papa, 53^ Perchè, 69^ Quanto, 69 Francesi, 90^ Siena, 68 Francia, 44 Cardinale, 82^ Signore, 91 Italia. Our posted guesses papa, quanto, Franzesi, Siena, Francia and cardinale agree; **Senesi for 91 was
wrong**: it is Italia ("queste cose de Italia"). 69^ on c. 386 L08 is an unsure figure. For 44
there is also a word of the time: cardinale over 456 c. 281r, on Jason Alan Merchant's published alignment, which likewise has 75 Re, 76 regina and 51 corte as in the table (that alignment records no dots above). 17 with one dot at the end of c. 675 is not in the table (17 with two dots is a null).
**444 c. 127 L09** is explained: 54 with a dot is Poi, so the page says "poi che" where the slip has "per che".

**Lead 2330**, on Jason Alan Merchant's transcriptions, no image opened. 427 c. 48r: our key gives 52 = capitano, and the table fills 36^ Marchese, 72^ Qui (twice), 73^ Quando and 69 Francesi: 97 of 101 words instead of 91 ("la lettera
del Marchese per quel capitano Gabriello", "et non qui", "del Lodrone, e qui", "quando seruiua Francesi"). 427 c. 237r: the table fills 75 Fortezza ("preso in fortezza"), 73^ Quando, 72^ Qui, 31^ Mirandola and 53^ Perchè:
100 of 157 words (63.7%) instead of 95 on the strict count. It stays decoded, not read: what is left is mostly wrong figures, and needs the image.

## What was wrong
The rounds of 28 Nov 2026 used labels for written shapes (`y`, `u`, 9, 4) and dropped the dots above. Set against the three pages
with decipherments of the time, the images show:
- the round figure with a bar to the right is always **4** (the old copies wrote 4 or 9, hence "9. = s");
- the open figure with a long tail is **9** (the old `y`): 9. = b, 19 = r, 59 = di, 93 = il, 97 = Venetia;
- the joined `u` is **15** = m, and the old "92" is **42** = che;
- **the place of the dot is part of the sign.** Dot below: one figure, one letter. No dot or one dot above: two figures, a letter pair or a word.
  A dot above each figure of a pair: null. 52^ is "per" and 52 is "cap.no"; 68^ is "quale" and 68 is something else.

## The key (`key.tsv`)
Every value stands under a word of the time on 444 c. 127 (slip c. 126), 445 c. 368 (slip c. 367) or 444 c. 113. No value was taken from the bare pages
or from 456 c. 281r. Ten word signs rest on a single place: 28^, 31, 53, 55^, 65, 68^, 70^, 71^, 77^ and 93. The key was hashed (local hash only, no outside
time stamp: `frozen/FREEZE.sha256`) before the blind copies were decoded with it, but the same agent had already seen an earlier decode of both pages, so
this is not a clean held-out test. Two changes after the hash, both making the count lower: 53^ with a dot above is no longer "come" (the gloss has 53 without a dot),
and 68 and 69 without a dot are open. `key.tsv` also writes the dot out in a column of its own.

**Test on a page that did not build the key.** Jason Alan Merchant's published alignment of 456 c. 281r (`lead2330/babbi1555_456_281r_alignment.txt`, another
copyist, another writer's page) has 249 signs: 241 agree, none disagree, 8 are signs the key lacks (50 u, 76, 75, 44, 51). The best of 1,000 shuffled keys
agrees on 81. The alignment has not been checked on the image, its values were known to us before, and it does not record dots above.

## Counts (`round4.py`)
| page | words | read | share | holes | image alone | round-2 values and Merchant's | round-2 values only | before (28 Nov) |
|---|---|---|---|---|---|---|---|---|
| 445 c. 386 | 116 | 106 | 91.4% | 10 | 101 (87.1%) | 105 (90.5%) | 76 (65.5%) | 75 of 120 |
| 402 A c. 675 | 175 | 167 | 95.4% | 8 | 135 (77.1%) | 161 (92.0%) | 119 (68.0%) | 109 of 175 |
| both | 291 | 273 | 93.8% | 18 | 236 (81.1%) | 266 (91.4%) | 195 (67.0%) | 184 of 295 |

"Image alone" leaves out every word with a figure the blind copyist was unsure of; it includes the 4/9 shape rule above, which settled 29 brackets `[4/9]` or `[9/4]` of the blind
copy at once. "Round-2 values only" counts words all of whose signs had the same value in the round-2 table once the labels are corrected.

Why c. 386 has 116 words and not 120: the old reading took some word signs for loose letters, so one word was counted as two or more ("io si" is "et che", "se nie" is "senza",
"s'a un" is "o un"), and it marked undivided stretches `[...]` as one word each, which now divide. The gains and losses come to four fewer. Every figure of the page is used and no difficult word was left out.
On c. 675 the same changes cancel out at 175.

**Planned test 2, letter runs of the bare pages** (`frozen/PROTOCOL.md`). Letter 4-grams, in a model made from the clear texts in `slips/` as they stand, against 1,000 shuffles of the letter
values: c. 386 -3.060 (best shuffled -3.260), c. 675 -3.090 (best -3.270). Both pass. The model is small (about 3,000 letters) and the margin is narrow; with 3-grams, not planned, it is
wider (-2.734 against -3.553, and -3.055 against -3.588). This shows that the letters are right as a set, not each word sign.

**444 c. 127 L09.** The slip has "per che" and the page clearly shows 54 with a dot above, then 42. This was open when the readings were posted; see Gabbrielli's table above (54^ Poi: "poi che").

## How it was copied
A helper who saw neither key nor reading copied both pages from line images (`blind/`, 652 and 857 figures, 31 and 66 unsure places). The settled copies
(`transcription_*.txt`) follow it, apart from the shape rule and the choices marked `?`, which were made with the key and the sentence among the shapes the
ink allows. A second agent compared all 32 lines with the images and recounted with an own script; that check turned 53^ into a hole and added two `?`. It saw the
decode, so it is a comparison and not a second blind copy. A third agent, which did not build the work, copied six lines of each page blind (591 figures): 585 agree. One difference counts:
386 L06, first figure, 1 or 2 (now `?`; "essere" needs 20). It reached the same counts with its own script.

## Signs still open
With our key alone: 51^ (twice), 53^, 69 (twice), 69^, 90^, 68, 91, 44, 82^ and 17^. With Gabbrielli's table only 17^, at the very end of c. 675. What no key can give: two first figures hidden in the binding and two words written with a letter
missing or wrong (c. 386 L10, L11, L13), and two blots (c. 675 L14, L15).

## 427 c. 237r (lead 2330)
No image of this leaf is on our disk, and the archive's image server did not answer on 1 Jan 2027, so it was not copied again. `recount_427_237r.py` runs the round-4 key over Merchant's transcription:
95 of 157 words (60.5%) come straight from it, 62 are holes, most of them one wrong figure or one missing dot. The count made here on 10 Dec from Merchant's own marks was 126 of 163. It stays decoded, not read. What is
missing is one image, ASF Mediceo del Principato 427 c. 237r (PAD id 579478), so that the figures can be copied again with their dots.
