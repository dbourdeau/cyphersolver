# Test of the one-value-per-form sign table on R9616: it holds (24 December 2026)

**Table B is not applied.** The repository's sign table, `key_codes.tsv` and every count stay as they were; the decision is the maintainer's.

Table B gives each of 41 sign forms one value, read off Tomokiyo's drawn alphabet, where the repository's table keeps several. It was proposed on R9608 and completed on R9612 and R9628. This is the test on a letter not used to set it: **R9616** (RAH Salazar 9/24 ff. 224r-228r, 26-30 June 1522, CSP Spain 2 nos. 439-440).

The protocol, `protocol/table-b-2412/PREREG-TABLE-B.md`, has SHA-256 `fc2d1c258074f1a06c51ad30c2b72b84f2577a5f77c4d5aceb31443687657415`. That hash was posted in the text of pull request #3488 before the images of R9616 were opened, and was checked again at the start. One run, no value changed.

## Result
| no. | criterion | threshold | R9616 | |
|---|---|---|---|---|
| 1 | table B against the repository table, and against 1,000 tables with its values exchanged between look-alike signs | higher score; at most 10 as good | -2.096 against -2.211; **0 of 1,000** (best -2.189) | pass |
| 2 | exchanges of single values, forms met 5 times or more | at most 1 contradicted | **0 of 14** | pass |
| 3 | sure words with table B, names included | at least 80 % | **1,903 of 2,118, 89.8 %** (without names 90.0 %) | pass |
| 4 | words where a reader had to change a letter | at most 5 % | **11 of 2,118, 0.5 %**, either reader | pass |

All four pass, so by the rule fixed beforehand **table B holds**. The five lines whose opening Tomokiyo printed are left out of these figures.

The open points, decided by masked places (two judges, blind to the sign and to each other; 71 of the 72 decoys they judged alike agree with table B):

| sign | places | judged alike | result |
|---|---|---|---|
| isolated looped g (`gq`) = q | 13 | 11, all q | **confirmed** |
| crossed looped x (`xc`) = x | 12 | 10, all x | **confirmed** |

In the n-gram exchange both come out against (-0.0037 and -0.0118). The protocol had set that measure aside for these two signs before the test: it cannot decide q, and the modern-spelling comparison text hardly has x.

## Check on the second copy, R9617
R9617 (ff. 241r-245r) is the same letter enciphered again. It was opened only after the result above, with its comparison rule written and hashed first (`CONTROLE-R9617.md`).

Where the two copies face each other, table B gives the same letter at 2,804 places and another at 8 (99.7 %). At **354 of the 2,804 the two copies use two different signs** for that letter: `Zt`/`n` 53, `Y0`/`qq` 46, `&`/`t4` 44, `ai`/`m0` 33, `20`/`qp` 28, `dd`/`hk` 26, and others. The 8 disagreements are 8 different pairs, once each; no value is called into question. The alignment uses table B itself, which favours agreement, so this is a consistency check, not a second test.

## The letter
| table | sure cipher words, whole letter | without names |
|---|---|---|
| repository table | 1,456 of 2,167, 67.2 % | 1,428 of 2,107, 67.8 % |
| table B (proposal) | 1,950 of 2,167, 90.0 % | 1,899 of 2,107, 90.1 % |

R9616 is entered as **decoded, not read**, and is not in `fraction_read`. Its share is above the 60 % bar and two readers follow the sense, but the other letters also had a measure of the repository's key on the whole letter. The protocol allowed one measure here, so that one was not run. The state is for the reviewer. 103 words stand on code groups without a value.

R9617 gives the order of the text: 226r-227v, 224r-225v, 228r. The leaves of R9616 are bound out of order. Both joins read on (*han me | dicho que han dado a Montmorenci*; *la capitulacion que | tienen con el*).

Files: `R9616_signs.txt`, `R9616_decode_A.txt`, `R9616_decode_B.txt`, `R9616_reading.txt`, `R9616_reading_forms.txt`, `R9616_text_es.md`, `R9616_en.md`, `R9617_signs.txt`. R9617 was copied, not read.

## Copies
| record | lines | tokens alike in the two copies | places settled | still doubtful |
|---|---|---|---|---|
| R9616 | 245 | 5,074 of 5,114, 99.2 % | 58 | 25 |
| R9617 | 239 | 5,007 of 5,091, 98.3 % | 91 | 16 |

Of the R9617 differences, 52 are names only: one copyist wrote `dd` for the ampersand and `e9` for the looped d in the second half. The third agent settled them on the image.

## Departures and limits
- The counting script stopped on two words that reader 1 had split with the hyphen inside the brackets (`<sud·de->`). `compte_lot_v9.py` joins them; the readings were not touched, and both words count as holes. The execution note names version 8.
- Leaf 243v of R9617 was cut again by hand, the automatic cut having missed a line.
- The copyists read each image once, without the second pass their sheet asks for. One judge reports that parallel passages among the cards sometimes showed the masked letter in clear.
- The author looked at reduced images for layout and knew Tomokiyo's opening lines. The copyists, judges and readers did not get them.
- `e9` = c was not met in either copy and stays untested. The exchanges test only signs with a look-alike; the others are tested together, by criteria 1, 3 and 4.
- Copyists, judges and readers are models of one family. No person has read these signs. R9616 and R9617 have the same words: one test, not two.
- Our English has not been compared with the calendar.

## If the table is adopted
The counts with one value per form are already given for each letter in the four batch notes; nothing would need to be copied again. The code values proposed there are a separate question.

## Credits
Key and drawn alphabet: S. Tomokiyo (2025). Calendar: G. A. Bergenroth (1866). Code pairings first tried by minimumnz (`r9610/court.md`). Not a new cipher.

## Hashes (SHA-256)
- `protocol/table-b-2412/ARBITRE.tsv` ec05fa696f32f62dfdac2f2e1119046008bea5e8308b0ed139f728bdd9dbf79b
- `protocol/table-b-2412/ARBITRE17.tsv` 7ed9b3dd1814b27e4fdfcc78c33bb7d4d01fb0317ba4bcb6aae005cb17fbd980
- `protocol/table-b-2412/COMPTE-LETTRE.txt` 21a49d74211c9c8ea4a8099001c5f23d33bc45674f2de07cba1227e42e1f0383
- `protocol/table-b-2412/CONSIGNE-COPISTES.md` 07bc88334136fb228f83427bf4ceaf7ea98b89c753d717fd851be90c2db05b7f
- `protocol/table-b-2412/CONSIGNE-JUGE-TEST.md` 25083e72238d43e077911f443452e9e2d8c7be240f7f6deedfe7bd1ff91d0909
- `protocol/table-b-2412/CONTROLE-R9617.md` c972ec6a4c1e3576577f6c445d000091577b0cdaa4473195714c7e3b6bef7dbe
- `protocol/table-b-2412/CONTROLE-R9617.txt` 822caa4055bdce08b7ef972a8bfc679c32c52ff753902d53069ea82e71fcb969
- `protocol/table-b-2412/CRITERES-3-4.txt` 757307fb624091a9fe252e414129d91871aa17ac045dc1b4ca2112a5a90ec36f
- `protocol/table-b-2412/DEPOUILLEMENT-R9616.txt` c57a7b3311fe61e0d7fdbc140138ff5ba5765ca550a927ea49a679abb063430c
- `protocol/table-b-2412/EXECUTION-R9616.md` 4949d26e74a12dea0b53434244ac7a5e950989b83a52672412cde7ca7d672e76
- `protocol/table-b-2412/MESURE-R9616.txt` 0612d09e978f6e020430a02cd1db5c4c43d1610a2ede076ca7db10fef5a2df92
- `protocol/table-b-2412/PREREG-TABLE-B.md` fc2d1c258074f1a06c51ad30c2b72b84f2577a5f77c4d5aceb31443687657415
- `protocol/table-b-2412/R9616_corrige.tsv` 64fa4bcb41049235e9e2684045e4d43df63d5c54209ce4e73683484fccfc2958
- `protocol/table-b-2412/R9616_fiches.txt` 18029ef05e7367bc80973367beb5b5ef90bb6ccbd46711712663f9f9d185c81a
- `protocol/table-b-2412/R9616_juge1.tsv` 3f5533170e6d9920ad2e72ac03a989a63cf1655cff338722c2812b4b82deb9b4
- `protocol/table-b-2412/R9616_juge2.tsv` f11662081ece371d3043f98802f0983dc21f2dea091c96d0742218ae84485b05
- `protocol/table-b-2412/R9616a_COPIE-1.txt` fa3ebc1b82cfb34adb8155ea8a90a6031f911e47a953f526c3dd205c390155f2
- `protocol/table-b-2412/R9616a_COPIE-2.txt` c49ad558719c67df4678eb2c143a4c08571391bab02ebda577f87d0e876d8c41
- `protocol/table-b-2412/R9616b_COPIE-1.txt` 17b93d651e64c79f210e5f16f70ea6d4208d21d2068f8ebfc4141457846e5271
- `protocol/table-b-2412/R9616b_COPIE-2.txt` 49b9eb27903ddb8a34c28ba2217d39d32fa58af04135a771e12644822e4f064a
- `protocol/table-b-2412/R9617a_COPIE-1.txt` 5e24200427455d4a69b7b2c26351d7412cef3c8f6fc017cef5f69852b79bef5e
- `protocol/table-b-2412/R9617a_COPIE-2.txt` e4069089f2580bc555e3261ca2590a8b910a14330ff117870d22df46e260e5c5
- `protocol/table-b-2412/R9617b_COPIE-1.txt` 12a6664b2ec1da40db2a961ea91dc9903912b5410922ab74f76daa103ecfe588
- `protocol/table-b-2412/R9617b_COPIE-2.txt` a99689d9b8bcd0de6477b801fe71e429dca7aad9ddc189899c8e2a9d1d844786
- `protocol/table-b-2412/compare_copies.py` ddd892829542737ac4c37896fa24e584c8536e6f6335673afa2edd93fba15307
- `protocol/table-b-2412/compte_lot_v9.py` 94dceb454c7f4fae95e45d808fb9248e44551799c8097e9b4c95126fdd03ddd9
- `protocol/table-b-2412/exclure-controle.txt` b92da6f4f9cd3ceb0260989e37447debdf38b12b3eacd24cb7ead382a8d84be3
- `protocol/table-b-2412/exclure.txt` d9e93e108ecdb127a9debff4ce76be47863b4ad1e80666a95b65edc5712d62e8
- `protocol/table-b-2412/fusion_test.py` 5eb3435f810e64fbfa2a5aa13d46c3d075dc23aaa12c1af5016de82b8c0814d1
- `protocol/table-b-2412/fusion_test17.py` 34abaa9775c5da956cc949dafa60a20bdf5c7e42013d242751730be59a2f6332
- `protocol/table-b-2412/lecture_marquee_test.py` 4e882c190b388138517634f00e22a15e93c187c7ce6050d33345e83f42e6cd86
- `R9616_signs.txt` 5e27739ba90c5e483dac5168a01889643efa4ad2b897e582959d85047e67828a
- `R9617_signs.txt` bf89acac8f73051f092a06196f8be06e18daef7a1f5ca604bb9eb78ee4d951dd
