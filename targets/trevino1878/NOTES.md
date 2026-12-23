# trevino1878: Generals Treviño and Naranjo, Monterrey, to the Minister of War, April to June 1878: four part-cipher telegrams in one key

Status: read in part. 111 of 134 cipher words are sure (83 %). The key passed a held-out test. No person has checked the images or the readings.

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, on Memórica México. The scans are linked,
not copied. The Memórica records of files 9919 and 9922 give the licence « Uso educativo no comercial »; the licence of file 9920 was not noted.

| Text | Sender | Scan | Numbers | Cipher words | Sure | Not sure |
|---|---|---|---|---|---|---|
| [10 June 1878](texts/reading_9920-50.md) ([English](texts/translation_9920-50.md)) | Treviño | [exp. 9920, p. 50](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9920.pdf#page=50) | 198 | 38 | 36 | 2 |
| [16 May 1878](texts/reading_9922-16.md) ([English](texts/translation_9922-16.md)) | Treviño | [exp. 9922, p. 21](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9922.pdf#page=21) | 227 | 45 | 40 | 5 |
| [5 April 1878](texts/reading_9919-04.md) ([English](texts/translation_9919-04.md)) | Naranjo | [exp. 9919, p. 6](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9919.pdf#page=6) | 91 | 18 | 13 | 5 |
| [7 May 1878](texts/reading_9919-18.md) ([English](texts/translation_9919-18.md)) | Naranjo | [exp. 9919, p. 24](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9919.pdf#page=24) | 151 | 33 | 22 | 11 |

A word is *sure* when the key gives it with no wrong, missing or extra number. All others are in `[?...]` in the readings.

The first telegram (catalogue 11481) was published here on 22 December 2026 as decoded, not read, because nothing was left to test the key on.
The other three, and the test, were added on 23 December.

## What they say

- **5 April, Naranjo.** Pay comes a month late. In cipher: this month's money will not reach Monterrey before the middle of May.
- **7 May, Naranjo.** Funds promised at Zacatecas were withdrawn. In cipher: rumours of the revolt, want of money, information that the convoy will
  be attacked on the road, and towns (Linares, Matehuala) that must not be occupied.
- **16 May, Treviño.** He had already given the order the Ministry sends. Colonel Mier at Linares with a column, with General Cuéllar, and Colonel
  Rodríguez with cavalry, are to act against the rebels.
- **10 June, Treviño.** No money; the officers ask for it every day.

## Key

Homophonic substitution, numbers 1 to 89, one letter per number; full list in [key.tsv](key.tsv). The two generals use the same table. The first 43
values were solved by hand from the clear words of the telegram of 10 June. The others come from telegrams that lie in files 9922 and 9919 next
to a clear text written out by the Ministry. In those pairs no value contradicts the first table. `47` has three uses with three values and is left open.
`20` and `28` are less sure for Treviño (see the notes in the file).

## Test

Telegrams with a period clear text were kept apart; their cipher was transcribed and hashed before the clear text was opened.

| Held-out text | Numbers | Letters that agree | Best of 200 shuffled keys |
|---|---|---|---|
| Treviño, file 9922 f. 29 and 34 | 747 | 0.910 | 0.360 |
| Naranjo, file 9919 f. 13 | 237 | 0.937 | 0.353 |

The bar, fixed before, was 0.85 and 0.25 above the best control. A second agent then transcribed the period clear texts from the images alone. The two copies differ in 2 of 432
cipher words; with these corrected no key value changes and Naranjo's score is 0.933. Details and files: [verification/heldout](verification/heldout/README.md).

## Checks from the files

- 16 May: the Ministry's order of the same day (9922, p. 23) sends columns by Linares and Galeana against Amador. Its answer on the back of the
  telegram (p. 22) names the columns of Mier and Rodríguez, and Cuéllar. Both were opened after the decoding.
- 10 June: the answer on p. 51 of file 9920 speaks of the Treasury's funds at San Luis and Zacatecas.
- 7 May: pencil strokes on the sheet divide the cipher into words as we do, which suggests that a clerk read it at the time. His text is not in the pages we opened;
  the draft answers (f. 20 to 23) do not give the passages.

## Transcription doubts

- `17` or `19`, line 3, eighth number (9922-16) - read: 17; checked: image, decode, transcription; gives *comunicarme*
- `19` or `17`, line 3, twelfth number (9922-16) - read: 19; checked: image, decode, transcription; gives *es*
- `59` or `57`, line 12 (9922-16) - read: 59; checked: image, decode, transcription; gives *deben*
- `63` or `6 3` (9919-18, passage 2) - read: 63; checked: image, decode, transcription; gives the *d* of *datos*
- `32` or `37` in *no [?se]* (9919-04) - read: 32, underlined on the sheet; checked: image, decode, transcription
- `26` in the second *conducta* (9920-50) - read: 26, where the sense wants 36; checked: image, decode, transcription; gives *conducla*
- `50` in *pronto* (9920-50) - read: 50, the 0 a filled blot; checked: image, decode, transcription; gives *prpnto*; the blind second transcription gives 5 (*o*) as the alternative
- `1` in *fondos* (9920-50) - read: 1; checked: image, decode, transcription; the second transcription notes a paper hole before it that may hide a figure

## Remaining gaps

- 23 words, 22 with a slip and one (que, 16 May) resting on a value learned later - blocker: no-key-material; the numbers on the forms do not give the word and the senders' drafts are not in the files

## Escalation

- [x] siblings: files 9919, 9920 and 9922. Opened in the review of #3327: 9922 p. 37 (Treviño, 24 May 1878) reads with the key, *relativo* `dscobedo y los que lo acompañan` (Escobedo and those with him; not counted above). 9922 p. 75 (Treviño, Saltillo, 20 July 1878, 21 numbers) does not read with it; the Ministry noted on the sheet that not one word could be understood
- [x] clear-pages: the Ministry's drafts and answers in the three files; no clear text of these four telegrams in the pages opened
- [x] known-keys: this key passed the held-out test; the keys compared are under Prior work
- [x] print: Archivo del General Porfirio Díaz, vol. XXIX, May and 1-13 June 1878, searched by word in the UNAM text (review of #3327): none of these telegrams; p. 74 prints the order "A Treviño en clave", 15 May 1878, that the telegram of 16 May answers. HCPortal's register: no record
- [x] key-rebuild: extended from the period clear texts of files 9922 and 9919
- [x] retry: the added telegrams were decoded with the extended key; the holes left are slips on the forms

## Prior work

Searched on 23 December 2026: this repository (main 205ce9305af), pull requests and issues; DECODE public search (Treviño 0 records, Naranjo 0, shelfmark
481.4: 29 records, none Mexican). Nothing on the three added telegrams. Compared on 23 December with what is published on the same series: diezgutierrez1878 (#3105, Precatio), canales1878 (#3082), diezgutierrez1878b (#3212), trevino1878
(#3213), patino1878 (#3215), the open pull requests of Precatio (#3084, #3107, #3112, #3116) and the issues of 0xmontalvo (#3246, #3263, #3264, #3265, #3298). None
of them covers files 9919 or 9922. **Not searched:** Cryptiana live, the other volumes of the printed Archivo del General
Porfirio Díaz, and biographies of Treviño and Naranjo. No claim of priority.

Treviño's telegram of 11 June 1879 (catalogue 11502), read by 0xmontalvo in #3264, is in another key.

0xmontalvo read the telegram of 10 June independently with the same key (issue #3246) and gives the priority of the key to our pull request #3213.

## Deviations

- `docs/_check_reading.py` rates the four readings below its 0.70 line (0.25 for 9922-16, 0.50 to 0.60 for the others): the unsure words are spread over most sentences.
- The freezes were not posted on #1023.
- `32` = q was learned from a Naranjo telegram after 9922-16 had been decoded. The word *que* it gives there is not counted as sure.
- The first transcriber had the key when he transcribed. The second reader had only the images: 469 numbers of 469 agree. Both are the same model.
- The comparison with other Mexican keys is in `verification/key_comparison.txt` (made for the first table).

## Credit

Daniel Bourdeau's vetting pass: catalogue entry 11481. 0xmontalvo: independent reading of 9920-50. dudout (Brice Dudout, with Claude agents): transcriptions, key, test, readings.
