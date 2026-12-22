# odonnell1839: Leopoldo O'Donnell to Baldomero Espartero, Camarillas, 21 October 1839

AHN, DIVERSOS-COLECCIONES,195,N.51, PARES 4180419, images 8-9 (catalogue 5350). Origen de los datos: Ministerio de Cultura. The scans are [linked](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/4180419), not copied.

**Read in part.** 48 of 53 cipher words are sure (91 %), 3 carry a corrected sign, 2 are not read. Part of one line, about 5 to 7 numbers, is hidden by the PARES watermark and is not in the count.

[Reading](texts/reading.md) · [English](texts/translation.md) · [Raw decryption](texts/decryption.txt) · [Key](key.tsv)

## Key
Each number is one letter. The alphabet has 24 signs: a b c d e f g h i j l ll m n o p q r s t u x y z (u also stands for v).

| Numbers | Order |
|---|---|
| 1-24 | backwards, 1 = z to 24 = a |
| 25-48, 49-72, 73-96, 97-120, from 121 | forwards, starting again at a |

51 values were read on the first strip, from words the clear text suggests (*reconocimiento*, *fortificarle*, *mantener*, *punto*). All 51 fit this rule; the rule then gave the others. `key.tsv` marks which are which. The count shows one sign between l and m (13, 36, 60, 84); that it is *ll* is a guess, and no word confirms it. Nor does any word confirm *x*. The highest number in the letter is 125.

## Test
| Second strip, held out | |
|---|---|
| Groups (in the key) | 135 (135) |
| Score with the frozen key | -2.443 |
| Best of 200 shuffled keys | -6.393 |
| Without two words seen too early | -2.527 (best shuffled -6.463) |

The test passed. Details in [verification/README.md](verification/README.md).

## Limits
- *reconocimiento*: the last number is written over and reads 29 (e), where o is wanted. *propósito*: 37 for 39, and 65 for 63 (written over). *Alfambra*: 29, perhaps 23.
- Not read: 97 13 65 97 before *recibir*, where the sense wants *hasta*; and the word that starts with 52 (d) and runs under the watermark, perhaps *dominan*.
- Twelve sure words contain a number marked doubtful in the transcription; as transcribed, they need no correction.
- No person has checked the transcription or the reading. All readers are the same model.
- Catalogue 5351 and 5352, the other two cipher letters of the file, were not in hand. This key has not been tried on them.

## Prior work
Mark Vladimir Prizmic, "Three diplomatic ciphers partly read", Zenodo, 13 December 2026, [doi 10.5281/zenodo.25132015](https://doi.org/10.5281/zenodo.25132015), treats the three O'Donnell letters. Its abstract says that they are a homophonic letter substitution, that three cribs (*reconocimiento*, *reconoceré*, *Fortanete*) fix about 20 of 76 numbers, and that the rest is held up by the resolution of the images. We found it after our test, by a web search, and did not use it. We have read the abstract only: the values in the paper have not been compared with ours.

Nothing else found on 22 December 2026 in the catalogue, targets/, issues and pull requests, or one web search. Not checked: DECODE, Cryptiana and HCPortal live.
