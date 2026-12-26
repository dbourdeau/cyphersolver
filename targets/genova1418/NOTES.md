# genova1418: Pedro de Mendoza, Spanish ambassador at Genoa, to Philip II, May 1585 (AGS Estado 1418, nos. 9, 10, 14 and 15)

Status: in progress. **Three letters read in part with Philip II's general cipher Cg.12**, the key published in `targets/sfondrati1583`, unchanged. The rule written before the run is passed on the pages held out of all three. Certain words for two independent readers (both AI models): 75.8 % of no. 9, 88.1 % of no. 10, 72.0 % of the cipher part of no. 14. This is under the 95 % needed to say "read": the code words are open. For no. 10, only three lines were held out; the rest of its figure comes from image 1, which was copied with the key at hand.

**No. 15 (added 26 December 2026) is the other dispatch of no. 14**: read in part, 272 of 388 cipher words certain (70.1 %). On it the published key alone does not meet the rule (77.5 % of signs valued, 80 % required); with the next-letter rule it does. The pair gives values for six code words, among them 53 = *Argel* and po = *liga*. Everything on it is in `no15/README.md`, `reading_15.md`, `translation_15.md`; the text below is about nos. 9, 10 and 14, as written on 25 December.

Origen de los datos: Ministerio de Cultura (PARES). No image is in this folder, only transcriptions of signs.

## Documents
Archivo General de Simancas, Estado, legajo 1418 (Génova):

| No. | PARES | Date (in clear at the end) | Images | Cipher on | PARES title |
|---|---|---|---|---|---|
| 9 | 3580770 | Genoa, 10 May 1585 | 8 | images 1-5 | Carta cifrada |
| 10 | 3580775 | Genoa, 10 May 1585 | 4 | image 1, three lines of image 2 | Carta cifrada |
| 14 | 3580807 | Genoa, 25 May 1585, "Dup.da" | 5 | images 2-3, parts | summary in the notice, no decipherment named |

Nos. 9 and 10 are in catalogue 754. Image size about 1000 px. The images of 9 and 10 were already held from earlier work; those of 14 were saved from the PARES viewer in Brice Dudout's browser on 25 December 2026. Nothing was requested from PARES for this folder.

## Key (unchanged, by its authors)
- Cg.12: `targets/sfondrati1583/key.tsv`, `decrypt.py`, by tttzqw with Gemini 4 Carbon, and `key_addendum_2026-12-01.tsv` by Brice Dudout. This is key K0. It decides the test.
- K1 = K0 plus the rule that a cursive letter stands for the letter before it in the alphabet (o = n, m = l, v = t, d = c, e = d ...), fixed on image 1 of nos. 9 and 10 (`KEY-K1.md`). **The rule is not ours:** Satoshi Tomokiyo describes it for this cipher (Cryptiana, `spanish3.htm`), and `sfondrati1583` quotes it. What is added here is a test on unread pages.
- `scripts/fill_depot.py` copies the key files from the repository to `depot/`, where the frozen scripts read them.

## Method
1. Image 1 of nos. 9 and 10 was used to fix the list of shapes and choose the table (the 1577 Genoa table scores -3.97 and -4.60, Cg.12 -2.06 and -2.09). It had been seen before, so it is never measured.
2. Protocol, rule, keys and scripts were hashed before any held-out page was copied (`PROTOCOL.md`, `AMENDMENT-1.md`, `AMENDMENT-2.md`, `FREEZE-1.txt`).
3. Held out: no. 9 images 2-5, no. 10 image 2, no. 14 images 2-3. Each was copied twice by blind model copyists (shapes only; no key, name or language), from strips cut at different heights. The two copies agree on 82 to 96 % of the tokens. The other 142 spots were settled on the image by a third blind copyist. The merged copies were hashed (`FREEZE-3.txt`) before anything was decoded.
4. One run: `scripts/measure.py`, `MEASURE.txt`.
5. Two readers of the sense, independent of each other: `reading/A`, `reading/B`. `reading_9.md`, `reading_10.md` and `reading_14.md` give reader A's words with the lower of the two grades.

## Result of the run (`MEASURE.txt`)
Published key unchanged (K0). Score: order-4 letter model on Don Quijote. C = consonant values shuffled, V = vowel values shuffled.

| Held-out pages | Signs | With a value | Score | Best C control | Best V control | Controls | Rule |
|---|---|---|---|---|---|---|---|
| no. 9, images 2-5 | 1,578 | 87.3 % | -2.024 | -2.877 (z 5.7) | -2.539 (gap 0.515) | 200 + 200 | pass |
| no. 10, image 2 | 50 | 96.0 % | -2.022 | -2.538 | -2.134 | 2,000 + 2,000 | pass (short text) |
| no. 14, images 2-3 | 555 | 83.2 % | -2.050 | -2.814 (z 4.95) | -2.503 (gap 0.453) | 200 + 200 | pass |

No shuffled key reaches the true key. For no. 10 the held-out passage is three lines: it confirms the key on a short passage and no more.

**Next-letter rule (K1).** The share of signs with a value rises to 90.6 % (no. 9) and 90.8 % (no. 14). Shuffling the values of the cursive letters among themselves (family L) gives a mixed result: on no. 14 the rule beats all 200 shuffles, on no. 9 it does not (87 of 200 score as well or better). By the condition written beforehand, the rule is confirmed on no. 14 and **not confirmed on no. 9**. `LETTERS.txt` (made after the run, descriptive) tries 18 values for each letter: o = n, m = l, v = t, e = d come first in both letters; the rare values qu (r), x (y) and z (a) score low, as a letter model would make them, and rest on the words alone (r: *querido*, *quiera*; a: *Sanz*, *zelo*). `o` = n was left untested in `sfondrati1583` for want of examples; here it occurs 16 times on held-out pages.

## Reading (`COUNT.txt`)
Cipher words only; a code word counts as a word and is never "certain". Rates are truncated.

| | Words | Certain for both | Probable | Not read | Certain without code words |
|---|---|---|---|---|---|
| no. 9, whole | 1,211 | 919 (75.8 %) | 212 | 80 | 919/1,044 (88.0 %) |
| no. 9, held-out images 2-5 | 979 | 733 (74.8 %) | 182 | 64 | 733/835 (87.7 %) |
| no. 10, whole | 288 | 254 (88.1 %) | 27 | 7 | 254/261 (97.3 %) |
| no. 10, held-out image 2 | 27 | 23 (85.1 %) | 4 | 0 | 23/24 (95.8 %) |
| no. 14, cipher part (held out) | 351 | 253 (72.0 %) | 66 | 32 | 253/301 (84.0 %) |

**Content** (translations: `translation_9.md`, `translation_10.md`, `translation_14.md`)
- **No. 9:** the Duke of Nevers lands at Genoa on 5 May on the way, he gives out, to the baths of Lucca. He wants a bull approving the resolution of Guise and the other princes, as the late Pope Gregory had granted by word of mouth. A courier from Guise presses him to go home. Mendoza advises supporting the bull and the princes.
- **No. 10:** news from Provence of 2 May: Vins, men drowned in the Durance, two Genoese taken by the Grand Prior; Guise's men two leagues from Paris; the princes wait for Nevers and the Pope.
- **No. 14:** a papal brief sent on by the Grand Duke of Tuscany; Nevers ill at Pisa; the Cardinal of Joyeuse on his way to Rome; Alfonso d'Ornano and his Corsicans; Navarre and Montmorency.

**Checks inside the documents.** In no. 14 the cipher gives *Luys do ua ri* where the clear text of image 1 names "luis douara" on the same business, and in no. 9 *conde de Oliuares*, whom the clear text of no. 14 names as the man in Rome. The PARES notice of no. 14 (Cardona, Sixtus V, Piombino, Tuscany, bread at Naples) agrees with the clear text and does not contradict the cipher.

**Code values proposed by both readers** (hypotheses, not in any key): 58= Duque; ful para; rum V.Md.; 95 como; sa mas; nul principe; 77 cardenal; fol Papa; xel Reyna; xal Rey; xil reyno; com seruicio; pum^ hereges; 99= Francia; Co gente; Ma instancia; 55 armas; dul orden; quie^ lugares; sole^ razones; vil resolucion; hem Su Santidad; yel Roma; 78= estado; 48= dinero; 71= escudo; 84 catolico; 21= correo; va mucho; xa muy; 57 assi; 51 aqui; 85^ caballos. Several (58=, rum, xal, xel, 78=, ful, xa, 95) were proposed before in `sfondrato1582`. Settled since by no. 15: po = *liga* (`no15/TWIN-VALUES.tsv`). The readers differ on yu (señor / negocio; `sfondrato1582` has negocio, used in the translation) and po (liga / empresa).

## Deviations, stated plainly
1. **Flaw in the list of shapes.** It said that most numbers were 1 to 36, so both copyists often split numbers such as 95. The arbiters were told, before any decoding, that numbers up to 99 exist (`AMENDMENT-3.md`). Three pairs `9 5` were joined to `95` in `scripts/merge.py` on the arbiter's written report.
2. **The program crashed once** on a division by zero, before printing any score (the L family has no spread on no. 10). It was mended and run again, with copies, keys, seed and rule unchanged (`AMENDMENT-4.md`, `FREEZE-4.txt`; the earlier versions are in `scripts/*_before_amendment4.py`).
3. **Image 1 of nos. 9 and 10 was copied by someone who had the key.** Its words are in the whole-letter figures, not in the measured ones.
4. **The input of the sense readers** repairs two spellings after the run (`5;` = im, 5 = j before a and e; `scripts/reading_input.py`). It has no effect on the measure.
5. **No human palaeographer.** Copyists, arbiters and readers are all Claude models: independent runs, but of one family. Copyists saw folder names and the clear lines beside the cipher.
6. **No outside time stamp.** The hashes stayed on one machine until this commit.

7. **`docs/_check_reading.py` was not run** (it needs numpy, which is not installed here).
8. `FREEZE-1.txt` lists the first versions of `scripts/lib.py` and `scripts/measure.py`, kept as `scripts/*_before_amendment4.py`.

## Prior art (25 December 2026)
- **cyphersolver:** nos. 9 and 10 appear only in catalogue 754; no target, no pull request found.
- **PARES:** the notices of the three letters name no decipherment, and none is on the images. Catalogue 754 warns that a title does not say whether a decipherment is filed with the letter: other pieces of the legajo were not looked through.
- **Print and web:** three web searches found no edition or decipherment. DECODE, the CODOIN, Devos (1950) and Jensen (1964) were **not** consulted for these letters. So no claim that this reading is new.

## Remaining gaps
- code words without a value - blocker: open-codes; proposals above, none entered in a key
- the rest of legajo 1418 (a decipherment or draft filed elsewhere) - blocker: not-attempted
- Devos 1950 and Jensen 1964 for Cg.12's code words - blocker: not-attempted
- `4 8 4|` after "la fe" (twice, both readers think of *catolica*) - blocker: workable

## Escalation

- [x] siblings: no. 15, the other dispatch of no. 14 (`no15/`)
- [ ] siblings: Estado 1418,81 and Mendoza's other letters of 1585 not tried
- [ ] clear-pages: no decipherment is named in the PARES notices; the rest of the legajo was not searched
- [x] known-keys: Cg.12 (`targets/sfondrati1583`) fits all three letters
- [ ] print: Devos 1950 and Jensen 1964 not seen
- [ ] key-rebuild: values proposed for code words, none tested on another letter
- [ ] retry: to do when code words are settled

## Next steps
- AGS Estado 1418,81 (copy of a cipher letter, Rome, 10 May 1585) and the other letters of Mendoza of 1585, with the same key.
- Test the proposed code values on letters not used here.
