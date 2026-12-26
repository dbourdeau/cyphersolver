# philip1640: Philip IV to the Duke of Medina de las Torres (Naples) and to the Count of la Roca (Venice), Madrid, 25 and 27 May 1640 (ACA Autógrafos I,4,I and I,4,J; leads 12322 and 12323)

Status: in progress. **Both letters are read in part with a key already published here**, `targets/philip1638/key_K3k_read.tsv`, applied unchanged. 141 of 191 cipher words are sure (73.8 %); with the probable words 188 of 191 (98.4 %). One code word is not read.

Origen de los datos: Ministerio de Cultura (PARES). No image is in this folder.

## Documents

| | I,4,I | I,4,J |
|---|---|---|
| Shelfmark | Archivo de la Corona de Aragón, Colecciones, Autógrafos, I,4,I | same, I,4,J |
| PARES | [3265980](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3265980) | [3265999](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3265999) |
| Date, in clear | Madrid, 25 May 1640 | Madrid, 27 May 1640 |
| Address, in clear | "Duque de Medina de las Torres, Principe de Astillano, Primo mi Sumiller de Corps mi Virrey Lugar teniente y Capn genl en el Reyno de Nap." | "Conde de la Roca, Pariente, de los mis consejos de Guerra y hazienda y mi Embaxor en Venecia" |
| Cipher | 11 lines | 10 lines |
| Image 2 | back, no writing in cipher, no decipherment | back, blank |

Both are signed "Yo el Rey". The two leads had no sender or addressee and gave "Catalonia" as the place, from the archive that holds them. The PARES notices name both addressees; **neither letter concerns Catalonia**.

## Content

- **I,4,I.** The ambassador of the King of Poland in Madrid is not fit to handle his king's business: he does not live well and has neither authority nor manner. The viceroy is to say so to the persons the King of Poland has at Naples, adding that particulars will be given if that king wants them.
- **I,4,J.** The ambassador of Venice in Madrid has asked again for orders that would open the negotiation of the peace or a suspension of arms. The King sends la Roca a copy of the answer, with what the ambassador replied in the margin.

Background, from print: in 1639-1642 Medina de las Torres was negotiating a Polish levy with Ladislas IV, whose half-brother John Casimir was held in France (M. Conde Pazos, "El tratado de Nápoles", *Studia Historica: Historia Moderna*). The article quotes papers of Simancas and Madrid on this business; a search of its text gives neither of these two letters. The name of the ambassador is not in the cipher and is not supplied here.

## Method and result

1. Signs copied from the PARES images (1163 x 1562 and 1152 x 1576 px, the size the viewer saves), enlarged.
2. Protocol, key, script and both copies hashed before the script was run (`PROTOCOL.txt`, `FREEZE-1.txt`). Lines 1-2 of I,4,I had been read by eye with the key and are not scored; a few words of its lines 3-4 had been recognised while copying. I,4,J had not been decoded.
3. Score: 4-letter sequences, model from Don Quijote. Controls: 2,000 keys with values permuted inside length classes. Rule: z of at least 5 and no control reaching the key, on I,4,J and on both.

| Part | Signs | With a value | Score | Best control | z | Controls at or above |
|---|---|---|---|---|---|---|
| I,4,I, lines 3-11 | 212 | 194 | -2.136 | -2.566 | 5.46 | 0 of 2,000 |
| I,4,J, all | 209 | 191 | -1.989 | -2.763 | 8.60 | 0 of 2,000 |
| both | 421 | 385 | -2.064 | -2.759 | 7.82 | 0 of 2,000 |

**Deviation: there were two runs.** Run 1 is void: the file given as the corpus was a solver log called "quijote", not the book. It gave z 0.83, 1.61 and 1.40, a failure (`RESULT-1-void.txt`). Run 2 has the right text and changes nothing else (`ADDENDUM.txt`, `FREEZE-2.txt`, `RESULT-2.txt`), but it was made after run 1 had printed the decode. The hashes stayed on one machine until this commit; there is no outside time stamp.

## Key

The cipher is the one of `targets/genes1638` and `targets/philip1638` (Genoa, 1638). These letters show it still in use in May 1640, with Naples and Venice. K3k is not changed. Values it lacks are in `values_added.tsv` with their basis; every word that needs one is marked probable.

- **From contemporary clear copies of other letters:** 143 = diligencia (3594,151 with 150), los = servicio (3594,158 with 157), 12 = i (3595,308 with 309); gor, nas, 167 and 205 were already so listed.
- **Proposed in philip1638 without a clear, and found again here in other sentences:** n = d, hooked 86 = qui, 160 embajador, nos = trata, clu = bien, pel = vos, 324 cuando, 149 después.
- **From the sense of these letters only:** 300 = paz, 233 = instancia, ult = avisa, 7 = the figure 7 (K3k has f), and two strokes above a sign = the sign counted twice. 300 = paz also fits the open code in philip1638, L40, "se consiguiese en 300". That folder is not changed here.

## Second copy

A second model reader copied all signs from the crops, by shape, without the key, the first copy or a reading (`copy2_blind.txt`). Apart from signs it marked as doubtful and small marks (dots, strokes), one difference changes a value: 32 or 12, listed below. It used the same image files, so it is a check on the copying, not on the images. Both copyists are AI models; no palaeographer has checked the text.

## Transcription doubts

- 32 or 12 (I,4,I L08, after 42) - read: 32; checked: image, decode, transcription; the second copy has 12; 32 = ci gives diciéndoles, marked probable.
- 35 or 33 (I,4,I L09, first sign) - read: 35; checked: image, decode, transcription; the second copy has 33 with a doubt; 35 = sa gives saber, marked probable.
- 2 50 or 280 (I,4,I L10) - read: 2 50; checked: image, decode, transcription; 50 = al, 2 has no fitting value, so [mal] is restored.
- damaged sign (I,4,I L09, before ℓ 80) - read: ∂; checked: image, decode, transcription; paper torn; the sense wants 20 = e, so [estando] is restored.
- 207 twice (I,4,J L02) - read: 207 once; checked: image; the first is blotted, with a chevron above, and is written again.
- 8 after the closing chevron (I,4,J L10) - read: end mark, no letter; checked: image, decode, transcription. Not settled.

## Prior art

No target, pull request or edition found for either letter. Searched: this repository; Cryptiana (the page on Spanish ciphers of the time); J. C. Galende Díaz, "Felipe IV y la escritura cifrada en España" (1994), whose table is another cipher and whose list of cipher letters does not have these; Conde Pazos; four web searches. The DECODE site itself was not searched, nor the Polish series *Documenta Polonica* (volume 3 did not open). So this is not presented as a new reading.

## Remaining gaps

- 146 (I,4,I L06), "haciendo de 146 del celo" - blocker: open-codes; no attestation in the pairs of 1638-1639 held here.
- 47 probable words - blocker: no-key-material; making them sure needs a key with the added values, tested on a clear copy not used yet.

## Escalation

- [x] siblings: the pairs of `genes1638` and `philip1638` searched for every open code
- [x] clear-pages: backs of both letters seen, no decipherment
- [x] known-keys: K3k fits; no other key needed
- [x] print: see Prior art
- [ ] key-rebuild: not needed for these two letters
- [ ] retry: the minutes of these letters in Simancas (Estado, Naples and Venice, May 1640) were not looked for

## Credits

Key K3k: Brice Dudout (`targets/philip1638`), with values from a model reading recorded there. Finding of the two letters: PARES sweeps of this repository (`research/pares_ags`) and issue #3966, Brice Dudout. Work here: Brice Dudout, with Claude agents.
