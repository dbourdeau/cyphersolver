# Key 5 of Gabbrielli's *Chiavi delle cifre* vol. 1: "Fibindaccius (de) Bindaccius de Ricasolis", 1430

Source: Archivio di Stato di Firenze (ASF), P. D. Gabbrielli, *Chiavi delle cifre delle lettere ai Dieci di Balìa dal 1424 al 1530*, vol. 1 (1863-64), key 5, one page, headed "an. 1430 / Cifra / Carteggio de' X di Balìa, filza n. 8 / 5. Fibindaccius (de) Bindaccius de Ricasolis commissarius", signed Gabbrielli. DECODE record 5691 (`ASFi_SIVol1_5`, image 31120, reader account); also frame 58-7 of the Ilardi microfilm, Yale University Library reel 58 (doi:10.60600/YU/XKVOWE, CC0). Keys 6 and 7 of the same volume (the Fieschi, 1430) use the same alphabet.

A 19th-century reconstruction, not a key of the time. Read twice from the photograph by shape names fixed before decoding (`GLYPHS5.md`): reader A (`verification/test/key/KEY5_A.tsv`) and a blind reader B (`verification/blind_fib/KEY5_B.tsv`); all 51 signs and values agree.

| value | sign (GLYPHS5.md name) | note |
|---|---|---|
| A | `phook` |  |
| B | `eq` |  |
| B | `9` | written under A/B border; reader A places it under B |
| C | `7` |  |
| C | `hash` |  |
| D | `8` |  |
| D | `10` |  |
| E | `4` |  |
| E | `11` |  |
| F | `5` |  |
| F | `12` |  |
| G | `oT` |  |
| G | `rodo` |  |
| H | `dumbbell` |  |
| H | `plus` |  |
| I | `xdot` |  |
| I | `tau` |  |
| I | `ocrosso` |  |
| L | `6` |  |
| L | `lambda` |  |
| M | `6loop` |  |
| M | `alpha` |  |
| N | `oodots` |  |
| O | `8cross` |  |
| P | `H` |  |
| Q | `HHH` |  |
| Q | `g` |  |
| R | `phi` |  |
| R | `o` |  |
| S | `odot` |  |
| S | `Hbars` |  |
| S | `otail` |  |
| T | `2` |  |
| T | `2o` |  |
| U | `ostem` |  |
| U | `eqo` |  |
| V | `eqo` |  |
| V | `ostem` |  |
| Z | `7p` |  |
| NULL | `y` |  |
| NULL | `dots2` |  |
| NULL | `9dot` |  |
| NULL | `ocrossdot` |  |
| NULL | `2phi` |  |
| NULL | `SS` |  |
| del | `8c` |  |
| et | `caret` |  |
| che | `Sdot` |  |
| come | `alphax` |  |
| per | `hbar` |  |
| tra | `phi3` |  |

## The three signs that had looked unlisted (corrected 2 Jan 2027)

The first version of this file said the letters use an open S that the key lacks, that λ stands for per against the key, and that the clerk of R3767 writes A with the key's third S. A closer look at the photograph of Gabbrielli's page and a shape check by two readers who saw no values (`verification/shapes/`) show that the first and the third were misnamed, and that the second is two signs of the key which the hand does not keep apart:

- **The open S is the key's 8 (D)** with a gap in its upper loop. Both readers allowed the key's 8 at all 42 places and gave it as the best shape at 38.
- **Gabbrielli's per sign is a stem standing on two arched legs**, not "an h with a bar" as `GLYPHS5.md` described it. His second L (`lambda`) is the same kind of fork with straight legs. The hand draws both close together. Of 19 places, both readers saw the per sign first at five and the l first at fourteen; at nine of those at least one of them allowed per. The reading takes *per* at nine places where l makes no sense (two with the image, seven against the readers' first choice). Five places where l makes sense too (*l'altre*, *l'essere*, *l'avere*, *l'avenire*, *llo passato*) and five seen only as the straight fork stay open.
- **The A of R3767 is the key's A sign** (`phook`) written flat, with the stroke passing over the loop: both readers at 15 of 16 places tried.

No value of the key is changed or added. Two signs of R3767 remain outside it in use: a vertical pair of dots (six places, where a is wanted; the key's null is two dots) and a sign drawn like the key's tra (four places, where m is wanted). Both are proposals and are counted as holes.

Signs of the key never seen in the three letters: eq, plus, xdot, g, 2o, 9dot, SS, 8c (del).

Keys 6 and 7 of the same volume (DECODE R5692, R5693) are the same table (verification/fieschi/key/KEY_COMPARE.txt), except that key 5 alone gives R a second sign (used once in R3767, *stare*); letters R3767 and R3768 were tested with key 6 (verification/fieschi/freeze/key6_settled.tsv) on the first transcriptions.
