# servin1923/diaz_letters_1921_1922: eleven papers in "Clave E" (CEHM-Carso DCXXI) (addition to servin1923)

Status: read in part. 199 of 203 cipher words are clean. Four papers meet "read", seven "read in part".

CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz). Mostly clear text, with names and some phrases in cipher.

**Most of these words were already deciphered at the time**, on the page itself (see [glosses.tsv](glosses.tsv)). This folder adds a copy of the cipher runs, a decoding with the key the project holds, and a measured check of that key on these pages.

[Transcription](transcription.txt) · [key](key.tsv) · [readings](readings.tsv) · [notes of the time](glosses.tsv) · [protocol](verification/PROTOCOL.md) · readings and English in [texts/](texts/)

| Document | Date | From, to | Clean cipher words | State |
|---|---|---|---|---|
| [DCXXI.7.667.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/667/1/DCXXI.7.667.1.0001.jpg) | 16 November [year not on the page] | a sheet headed "COPIA", unsigned on page 1 | 85 of 86 | read in part |
| [DCXXI.2.132.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/2/132/2/DCXXI.2.132.2.0001.jpg) | 21 July, Mexico [year not on the page] | "E." -> a friend | 21 of 21 | read |
| [DCXXI.3.245.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/245/2/DCXXI.3.245.2.0001.jpg) | 10 October [year not on the page; stamped "OCT 18 REC'D"] | unsigned on page 1 -> "J." | 9 of 9 | read in part |
| [DCXXI.3.246.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/246/1/DCXXI.3.246.1.0001.jpg) | 11 October [year not on the page; stamped "OCT 18 REC'D"] | signed with initials -> "Sr y distinguido amigo" | 3 of 3 | read |
| [DCXXI.6.597.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/6/597/1/DCXXI.6.597.1.0001.jpg) | 10 September [year not on the page] | "E." -> "W." | 27 of 28 | read in part |
| [DCXXI.6.605.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/6/605/1/DCXXI.6.605.1.0001.jpg) | 20 September, Mexico [year not on the page] | unsigned on page 1 -> "muy querido y fino amigo" | 5 of 5 | read in part |
| [DCXXI.6.609.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/6/609/1/DCXXI.6.609.1.0001.jpg) | 23 September [year not on the page] | "E." -> "81" (the Chief) | 12 of 13 | read in part |
| [DCXXI.7.669.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/669/1/DCXXI.7.669.1.0001.jpg) | 18 November [year not on the page] | "E." -> "W" | 2 of 2 | read |
| [DCXXI.7.697.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/697/1/DCXXI.7.697.1.0001.jpg) | 15 December [1922] | unsigned on page 1 -> "81" (the Chief) | 5 of 5 | read in part |
| [DCXXI.7.698.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/698/1/DCXXI.7.698.1.0001.jpg) | 17 December [year not on the page] | "E." -> "W." | 21 of 21 | read |
| [DCXXI.7.720.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/720/2/DCXXI.7.720.2.0001.jpg) | [undated; it speaks of April 1921 as past] | "Chema" -> "Chema" | 9 of 10 | read in part |

"Read" needs 0.95 clean words, a passed test (own page or all pages together) and the whole letter seen; "read in part" 0.80. A word is clean when the key gives it letter for letter; every slip is a hole. 6.597.1 and 6.609.1 failed their own test and are not put above "read in part".

## Key
"Clave E", the key of [servin1923](../NOTES.md), as copied on 27 Dec 2026. Nothing was changed. Code 84 has no value.

## Test
Not blind: the copyist had seen the clear around the cipher, the notes of the time and the typed clear of 7.667.1, and the fit of this key to two other letters. The criterion (letters only, words as boundaries; 200 controls shuffling letters and 200 shuffling all values, words included) was written and hashed before the key was applied to these pages. All pages together: 0.523 against 0.096 and 0.057, passed; without 7.667.1 (not in the protocol) 0.515 against 0.104 and 0.059. Passed alone: 2.132.2, 3.245.2, 7.667.1, 7.720.2. Failed alone: 6.597.1 (0.372) and 6.609.1 (0.412), mostly short names. The pages under 40 groups cannot pass alone. Typed clear of 7.667.1: 320 of 329 groups agree (0.973). Scripts and results: [verification](verification/). Run `python3 verification/test.py verification/transcription.tsv verification/key_clave_e.tsv ../../ballesteros1908/verification/lexicon_es_v1.txt`.

The hashes in [verification/MANIFEST.sha256](verification/MANIFEST.sha256) were made on our own machine, with no outside timestamp.

## What the pages say
- **DCXXI.7.667.1** (read in part). The sheet reports a misfortune to "our good friend De la Hoz" and the manly stance he took, says his defenders will save him, and asks that the Chief send him a letter dated the previous September thanking him for money given to Mario and Cástulo when they were in the field, and authorising him to collect funds among friendly capitalists for the new movement. Mario has been asked to send the letter; Maytorena should write too. The letters must be back-dated, signed, and addressed to Lic. Manuel de la Hoz.
- **DCXXI.2.132.2** (read). General Antonino Montero called and asked that the Chief be told that all his people are ready in the Mixteca of Oaxaca, that is, all those who went with General Dávila. Martínez Herrera is here waiting for his orders. A letter from Mario says he will begin work as soon as there are means.
- **DCXXI.3.245.2** (read in part). Don J.'s letter for Escasán cannot be delivered for a week. Colonel Céspedes read what concerns him and has sent a reply for the Chief. The writer then says that Mr Pearson will hardly recover his interests from the state government unless he has George or Hughes behind him, and that Obregón, Hill and company kept the pious funds of Puebla.
- **DCXXI.3.246.1** (read). The writer could not yet hand the letter to Escasán, who left for the coast; Colonel Céspedes called, was shown what concerns him, and will reply through the writer.
- **DCXXI.6.597.1** (read in part). The writer praises Víctor; hears that Mario is with Pineda and at work; learnt from Hevia that Mario will stand by the Chief; says Herrero is with Almazán and has promised that all can be done once the Chief enters the country; will write to Laureano; and asks that letters be left with care at the station past that town.
- **DCXXI.6.605.1** (read in part). Two satraps who deceived the writer hate Mr "Bodi", whom they wished to keep out of W.'s way, and believed that England, given the harm done to it, would favour the Chief.
- **DCXXI.6.609.1** (read in part). The writer has sent someone to Mario, to stay with Pineda; speaks of "our" problem, in which "you" will lead; also sends the note for Laureano; and reports that Herrero is at odds with Tejeda and well disposed.
- **DCXXI.7.669.1** (read). Mario and Cástulo are at their post, though they struggle for lack of means.
- **DCXXI.7.697.1** (read in part). The Juchitán movement is well disposed, and the writer will try to find the small sum it asks; he will keep the friends committed until the Chief comes in.
- **DCXXI.7.698.1** (read). The Chief still meets obstacles in bringing moneyed men to act. Is there an understanding between others and the Chief, and has Peláez come back from Washington to see the Chief? The writer has told José of the difficulties of the Juchitán movement and suggests a letter to Don Pánfilo for money; regrets the absence of Ismael; and says a letter for the Chief is on its way.
- **DCXXI.7.720.2** (read in part). A letter went through Manuelita and the Chief's opinion on it is urgent; the men of Chiapas and Tabasco hold on; in Oaxaca several bands have risen; "a Maria" (the note has "a Mario") should be sent; Don Ramón, sent early in the month, has not arrived.

These are short accounts of the cipher words and the clear next to them. The people named were not looked up.

## Limits
- 7.667.1, first run: 16 (POR) stands where 26 (S) is needed for *desgracia*; the last sign of that line is faint (35, read with doubt).
- 7.667.1: where the typed clear differs from the cipher (*proseguir* for *el nuevo*, *escribió* for *escribe*, *al* for *en el*), the reading follows the cipher.
- 6.597.1: *depositarlos* is typed partly in cipher (de po, tar lo s) around a clear *si*; it is counted as two items. One name is hidden under the note "Matus".
- 7.720.2: the cipher has *a Maria* where the note of the time has *a Mario*; counted as a hole.
- 7.697.1: the salutation "81" at the head of the page was left out of the copy and is not counted.
- One reader and one model; no person has checked the copy or the reading.

## Remaining gaps
- Later pages of 3.245.2, 6.605.1, 7.667.1 and probably 7.697.1 - blocker: workable; only page 1 was copied
- 84 (6.609.1) - blocker: no-key-material; *enviado* by the clear of the time on two pages of letters_1924-1927, not in this key
- the other holes - blocker: no-key-material; slips of the typist, and one name hidden under a note

## Prior work
Notes of the time on the page give the clear of many or all cipher words (not seen on 7.669.1). Searched by shelfmark on 27 Dec 2026 in this repository (origin/main 55ad7a9c7ca, whole tree) and in the diffs of the open PRs #3826 and #4427: no hit. DECODE, the web, Narváez's book of 2019 and HCPortal were not checked in this pass.

## Images
CEHM's public viewer. The page says "Todos los derechos reservados". The scans are linked, not copied.

## Date corrected (2 January 2027)

DCXXI.7.697.1 is dated 15 December [1922], not "16 December [year not on the page]": the letter is headed "Diciembre 15." (George Lasry, R0494; not compared with the scan here).
