# genova1582_171_172: Pedro de Mendoza to Philip II, Genoa, 19 December 1582 (AGS Estado 1416, nos. 171 and 172), and the cipher passages of no. 158

Part of `targets/sfondrati1583` (same key), beside `genova1582` (no. 153). Status: **read in part**. The profile of the parent folder is not changed.

Origen de los datos: Ministerio de Cultura (PARES), Archivo General de Simancas. No image or crop is here, only transcriptions of signs.

## Documents
- **1416,171** ([PARES 3578918](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578918)): cipher on images 1-3 (44 lines), then the closing formula in clear; image 4 is the address.
- **1416,172** ([PARES 3578922](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578922)): duplicate, 45 lines. The same message **enciphered again**: other letters for the same sounds, some words in code in one and spelt out in the other, small changes of wording.
- **1416,158** ([PARES 6713522](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/6713522)), Genoa, 28 November 1582: a letter in clear with five lines holding cipher.

## Key (unchanged, by its authors)
Philip II's general cipher Cg.12: `../key.tsv` and `../key_addendum_2026-12-01.tsv` (tttzqw with Gemini 4 Carbon; addendum by Brice Dudout) = K0. K1 = K0 plus the next-letter rule described by Satoshi Tomokiyo (Cryptiana), decoder `targets/genova1418/scripts/lib.py`.

## Copies
Two blind copyists for each letter; none saw both 171 and 172. Agreement on 822 of 851 signs for 171 (96.5 %), 824 of 851 for 172 (96.8 %), 84 of 87 for 158 (96.5 %). A third blind copyist settled the 53 differing or doubtful spots; 14 of them keep a `?`.

## Result of the one run (PROTOCOL.md, MEASURE.txt)
| | signs | with a value | score | best shuffled consonants | best shuffled vowels | letters in Spanish words of 4+ letters | best of 400 controls |
|---|---|---|---|---|---|---|---|
| 171, K0 | 813 | 84.7 % | -2.094 | -2.830 (z 5.28) | -2.577 (margin 0.483) | 46.3 % | 30.8 % |
| 172, K0 | 824 | 86.2 % | -2.038 | -2.833 (z 5.35) | -2.553 (margin 0.515) | 50.0 % | 32.9 % |

- **M1, each letter alone: passed for both.** No control reaches the key.
- **M2, the two letters against each other: not passed.** Where the two letters have different signs and both sides have a value (74 places), the key gives the same letters in 37 (50.0 %). The best of 400 controls gives 40.5 %, their means 12.2 % and 13.4 %; but the rule written beforehand asked for 60 %.
- **So the joint rule of the protocol (M1 and M2) is not met.** We did not run it again or change the threshold. `M2-PLACES.txt` lists the places: many are changes of wording or slips of the clerk, which the test counted as disagreements; this was seen afterwards and does not change the result.
- That the key is the right one rests on M1, on the reading, and on the earlier letter of the same ambassador (no. 153).

## Count (COUNT.txt), consensus of two readers
| | words | certain | certain + probable | published code words among them | own value for a code (not counted) | not read or not agreed |
|---|---|---|---|---|---|---|
| 171/172, one text | 506 | 407 (80.4 %) | 474 (93.6 %) | 53 | 14 | 18 |
| 158, cipher passages | 49 | 37 (75.5 %) | 47 (95.9 %) | 9 | 2 | 0 |

A word spelt out in one of the two letters counts as spelt. In this reckoning a published code word is probable, never certain; the parent folder counts a probable word as a hole, so there the figures are 80.4 % and 75.5 %. No clear copy or contemporary decipherment was found on the images, so no word is counted through one.
Under 95 %, 171/172 is not called read. Two of the 18 are only spellings on which the readers differ (*buelben*, *hele*), and eight are the run of 171b L20, which looks like filling; without that run, and with the two spellings, the share would be 476 of 498 (95.5 %). That reckoning was made afterwards and is not used. No. 158 is short and is not called read either.

## Content, as far as read
Santiago Samoris reaches Genoa on 16 December with offers for the King: Cambrai through one Belaguarda, the tower of Toulon for 2000 ducats, Carmagnola, and, through Villers and Tofin, ministers of the Prince of Orange, the release of Champagney and the return of Ghent. News of Don Antonio, of Navarre and of Geneva. Mendoza helped him on and had an eye kept on him until he left. No. 158: the importance of a post, or at least of its castle (Finale, from the clear text), for Milan and Genoa. Names are given as the syllables spell them, not checked against other sources.

## For the key (key_proposals.tsv)
Nothing is added to a key. The pair spells out seven code words: `44` amigo, `Jel` plaça, `48^=` dineros, `xel` Reyna, `lol` porque, `hol` persona, `ful` para; the last five had been published before from the sense. It also suggests `35|` = bra (the published key has 35 = y) and `J|` = ha. From the sense, in two places or more: `28|=` cuenta, `de` gouernador, `83` castillo.

## Prior art
On 31 December 2026: nos. 171, 172 and 158 are not in `targets/`, and we found no PR for them. DECODE, CODOIN, Devos (1950) and the PARES notices were **not** consulted for a decipherment. We make no claim that the text is unknown.

## Limits and deviations
1. Copyists, third copyists and readers are all Claude models; **no person has checked the copies or the reading.** The images are about 980 x 1410 px.
2. The hashes were made on one machine, with no outside time stamp.
3. The author of the protocol had seen the cipher pages and the key before writing it (declared there), and had noticed that the two letters use different signs.
4. The first copyist of 171 looked again only at doubtful signs, not at everything a second time; the same holds for the first copyist of 172, who did it without reopening the strips. Both third copyists used the shell once to list files before reading that they should not.
5. The merging script joined the cursive `a` and the small triangle, which differ by the next-letter rule (`a` = z). Seen after the reading: it concerns *diz*, four places, still counted as probable.
6. The small m over 10 (10,000 ducats) was seen by the author of the protocol, after the reading.
7. The measure needs the text of Don Quijote for its letter model; that file is not here.

## SHA-256 of the files frozen before the next step
- `8119ebe13399e305aa1504a1e66bff440a1399982b134eff4149181b83532cc3` PROTOCOL.md
- `18a167694332bb00f8a6a5a5b6e9718562b2b84a0669fd1d3939e4f7f95021dd` CALIBRATION-153.txt
- `66775465f2252ee3afd95de837eacfc7ba83cc9cf1680264f6a4d94fea9f7290` copies/SIGNS.md
- `c4756ec88535afc3445cd939f2659325189cf5202640902addd0d4421e8cebf0` scripts/measure.py
- `b7242fec4ef49e48c536e2a8a9f67edc357de7d8e0c25f342351e69b9179c048` copies/final/158a.txt
- `7bd9d7c9874faa374098a85d5d08733ebae58aef741f094ad22856324bf53ef1` copies/final/158b.txt
- `42fc6abe311cbfc5b1b50fcafca765540fb30fef4df9fff2a89c12f00b73e442` copies/final/171a.txt
- `d15cda02eb91a652875c1c9eeaaa4b1246c0e5bfac7dfe30fb677b8b8dfbc934` copies/final/171b.txt
- `3629aea44472451bdba2a5f2733cab93015a284b72cb2dbb5cec8c199be0ff13` copies/final/171c.txt
- `044a8ebbd5da97270b0d2912db0cdf097982e938363b5a749f39980adf8af9f4` copies/final/172a.txt
- `9956d15b6a497b042aa1e0da5d0c4883893fff38b0541eca7410cd05c2f7f45f` copies/final/172b.txt
- `6b27a88ce902ba1417298eff8e762609e7001417ac08236c8e9c047018f62c99` copies/final/172c.txt
- `1e55c7e6d70cf3970fc08f031ddde8356e78876581f68afc75edde7bd0e62e7c` reading/CODES.tsv
- `0a829e3325d2bff32a8c1c262c0f68612d24665bc2334235ed97fb43f6676561` reading/READER-TASK.md
- `fa9e072b6cc346b41322f5dac356e2cf5cd73e7da4c2e7ef4b2f41f31bd4808a` MEASURE.txt

## Credits
tttzqw (key); Satoshi Tomokiyo (next-letter rule); coforfe (issue #5498) and CraigVG (issue #5493) for code words, and coforfe for their alphabetical order; `genova1418` for code words and its decoder. Work by Brice Dudout with Claude agents, 31 December 2026.
