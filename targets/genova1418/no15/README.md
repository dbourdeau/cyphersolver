# AGS Estado 1418, no. 15: the other dispatch of no. 14 (Pedro de Mendoza to Philip II, Genoa, 25 May 1585)

**Read in part. The rule written before the run is not met with the published key alone, and is met with the next-letter rule added.** Certain words for two independent readers (both AI models): 272 of 388 (70.1 %).

Origen de los datos: Ministerio de Cultura (PARES 6697827). No image here, only transcriptions of signs.

## The document
Six images, about 1000 x 1400 px, saved one by one from the PARES viewer in Brice Dudout's browser on 26 December 2026. Images 1 and 4 are in clear, 5 is blank, 6 has the address. Cipher on images 2 and 3. No decipherment on the images; the notice names none and gives no. 14 as a related unit.

It is the same letter as no. 14, which is marked "Dup.da": the clear text of image 1 is the same, and so is the cipher text, passage by passage. It was enciphered separately in part: 71.0 % of its signs face the same sign in no. 14, 81.2 % a sign of the same value (`COLLATION.txt`; with the lines of no. 15 shuffled, 200 times, at most 36.2 %).

## Result of the one run (`MEASURE.txt`)
| Key | Signs | With a value | Score | Best C control | Best V control | Rule |
|---|---|---|---|---|---|---|
| K0, published Cg.12, unchanged (decides) | 601 | **77.5 %** | -2.197 | -2.901 (z 4.8) | -2.654 (gap 0.457) | **fail** (80 % of signs valued required) |
| K1, with the next-letter rule | 601 | 89.0 % | -2.257 | -3.080 (z 5.0) | -2.657 (gap 0.400) | pass |

- The key stands above all 400 shuffled keys in both lines. K0 fails on coverage alone: this dispatch uses more cursive letters, which have no value in the published key.
- For K1 the cursive letters shuffled among themselves never reach the true values (0 of 200).
- Because most of the signs are those of no. 14, **this run is not independent evidence for the key**.

## What the pair shows
**1. The next-letter rule, seen without assuming it** (`LETTERS-TWIN.txt`). The two dispatches were aligned under the published key only, where cursive letters have no value. Where a cursive letter stands alone opposite a numeral of the other dispatch, the numeral has the value the rule predicts 23 times (r = qu 7 times; e = d, v = t, o = n, d = c, m = l). It does not 3 times (`o.` for *lo*, `o^` for *as*, `d` for *an*). Seven other differences oppose a dot and a comma under the same sign, which the copyists confuse. The rule is Satoshi Tomokiyo's (Cryptiana, `spanish3.htm`), not ours. This check was made after the run and was not in the protocol.

**2. Values of code words** (`TWIN-VALUES.tsv`), where one dispatch writes a code word and the other spells it out between the same neighbours:
- po = *liga* (twice, once in each direction); dum^ = *soldados*; gel = *parte*; 78 = *cargo*.
- 53 = *Argel*, 24^= = *Cossarios*: the sentence "De Argel ni de los Cossarios no ay cosa que poder añadir a mis precedentes" is in cipher here and in clear on image 4 of no. 14. The same sentence gives 23= = *cosa*, already in the published key.
- So "la jornada de 53", for which the Pope sent a brief, is the expedition of Algiers. Both readers, who did not know of no. 14, had guessed England.

Nothing is added to the published key. Each value rests on one place, except po.

**3. Closing groups.** Two cipher passages end in signs that make no sense: `A' m@ 9e h@ 2@ he o@ h q'` (image 2) and `A' m@ 12., s' ... 12| 13. q` (image 3). They begin alike and end alike, and no. 14 has nothing at the second place. *Hypothesis:* filler, opened by A' and closed by q. Both readers left them unread and one called them padding.

## Reading
`../reading_15.md`, translation `../translation_15.md`, counts `COUNT.txt` and `COUNT-WITH-TWIN.txt` (rates truncated).

| | Words | Certain for both |
|---|---|---|
| no. 15, cipher part (this decides the label) | 388 | 272 (70.1 %) |
| the same, with the 9 code words valued by the twin | 388 | 281 (72.4 %) |
| descriptive: without the 30 signs of the closing groups | 358 | 272 (75.9 %); with the twin 281 (78.4 %) |

The readers differ on yel (Francia / Roma); the pair does not settle it, nor 77 (Duque here, cardenal for the readers of no. 14).

## Method and deviations
Protocol hashed before any sign was copied (`PROTOCOL.md`, `FREEZE-1.txt`). Two blind copies per page (agreement 95.1 % and 90.4 %), 37 spots settled by a third blind copyist, merged copies hashed (`FREEZE-3.txt`) before decoding.
1. The author knew the reading of no. 14 when writing the protocol. Copyists, arbiter and readers were not told of it.
2. For the values of 53 and 24^= the other dispatch gives the words in clear handwriting, not in syllables. The protocol says "spells it out"; clear text is taken as such.
3. The clear pages (images 1 and 4) were looked at, not transcribed; for their text see no. 14.
4. Copyists, arbiter and readers are all Claude models. No human palaeographer.
5. The hashes stayed on one machine until this commit.

`copies/no14/` holds the frozen copies of no. 14 used for the collation, identical to `../copies/final/C02.txt` and `C03.txt`. To run the scripts, first `python3 scripts/fill_depot.py`.
