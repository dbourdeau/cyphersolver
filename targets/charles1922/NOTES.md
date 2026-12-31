# charles1922: Four letters of "Charles", one of E. Torres and one from León to Félix Díaz and his cover address, December 1921 and January 1922 (CEHM-Carso DCXXI, box 3): one number per letter

Status: read in part, open avenues. 321 of 341 cipher words are clean over six letters (94.1%). 3.304.1, 3.315.1 and 3.324.2 are read; 3.305.1, 3.311.1 and 3.320.1 are read in part.

30 December 2026: the review read the three added letters as sentences (grade A). 3.315.1 (62 of 63) set to read, 3.305.1 (40 of 43) and 3.311.1 (89 of 96) to read in part, and 3.324.2 (25 of 27) to read by the short-text floor (2 holes under 40 words).

CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz). Typed in clear, with names and some words in cipher.

[Transcription](transcription.txt) · [key](key.tsv) · [readings](readings.tsv) · [notes of the time](glosses.tsv) · [checks](verification/README.md) · readings and English in [texts/](texts/)

| Document | Date | From, to | Clean cipher words | State |
|---|---|---|---|---|
| [DCXXI.3.304.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/304/1/DCXXI.3.304.1.0001.jpg) | 11 December 1921 | E. Torres (signed in cipher), León -> The Gonzalez Mercantile Co., New Orleans | 15 of 15 | read |
| [DCXXI.3.320.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/320/1/DCXXI.3.320.1.0001.jpg) | 10 January [1922, by its place in the box; stamped "JAN 23 ANS'D"] | "Charles" -> "Querido Jefe" (Félix Díaz) | 90 of 97 | read in part |
| [DCXXI.3.324.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/324/2/DCXXI.3.324.2.0001.jpg) | 13 January [1922, by its place in the box; stamped "JAN 23 ANS'D"] | "Charles" -> "Estimado Caudillo" (Félix Díaz) | 25 of 27 | read (2 holes, short text) |
| [DCXXI.3.305.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/305/1/DCXXI.3.305.1.0001.jpg) | 1 December 1921 | León (no signature on page 1) -> The Gonzalez Mercantile Co., New Orleans | 40 of 43 | read in part; outside the measure |
| [DCXXI.3.311.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/311/1/DCXXI.3.311.1.0001.jpg) | 4 January [1922, inferred: no year on the page; place in the box, stamp "JAN 23 ANS'D"] | "Charles" -> "Muy querido amigo" | 89 of 96 | read in part |
| [DCXXI.3.315.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/315/1/DCXXI.3.315.1.0001.jpg) | 6 January [1922, inferred: no year on the page; place in the box, stamp "JAN 23 ANS'D"] | "Charles" -> "Muy estimado y querido amigo" | 62 of 63 | read |

"Read" needs 0.95 clean words and a passed test, "read in part" 0.80. A word is clean when the key gives it letter for letter; every slip of the typist is a hole.

The last three letters were added on 30 December 2026. We listed them as "decoded, not read", the most cautious state, because nobody had yet reviewed their text as sentences; the review has now done so (see the line of 30 December 2026 at the top). By the README rule the clean words are 40 of 43 (3.305.1, outside the measure), 89 of 96 (3.311.1) and 62 of 63 (3.315.1, which reaches the 0.95 bar). At first they were not counted in the class or the fraction of this folder (130 of 139). For information only, the script counts 321 of 340 over all six letters. The class and state are our proposal, for the maintainers to set. Only 3.305.1 names a place (León) and a year. 3.311.1 and 3.315.1 name no place and no year; 3.315.1 cites "mi anterior de fecha 4 de los corrientes", which fits 3.311.1.

## Key
The key is the one the project already holds: `research/hunt_2026-12-23/mexico5/held.json` takes it from DCXXI.3.240.1 (Berber, 22 September 1921), deciphered between the lines at the time. We did not know this when we worked: we rebuilt a table of 26 values from DCXXI.3.320.1 alone, and found the held key afterwards. The 24 values both have are the same. Two are added here: 39 = Ñ (*montañas*, *campaña*) and 58 = X (*Mexico*, in both letters of Charles). 49 = Z and 29 = CH come from the held key.

The key is unchanged for the three letters of 30 December 2026.

**Two origins are given for the held key.** `held.json` (line 6; the same text in `items.py`, line 5) says that 3.240.1 is deciphered between the lines throughout "and gives the key", and that 3.305.1 "begins with it". The comment on line 30 of `felicista_keys.py`, in the same folder, says "from DCXXI.3.305.1, 3.237.2 and 3.292.2 with their slips"; `targets/amaya1922/verification/PROTOCOL.md` repeats that. The 26 values are the same in both files, and both files came in with one commit, so the history does not settle it. The key had in any case been used on 3.305.1. That letter is therefore left out of the measure below. No file names 3.311.1 or 3.315.1 as a source of the key.

## Test
Not blind. The copyist had recognised words while copying, before any table was opened. Criterion 1 was hashed before a key was applied. (a) Our table, built from 3.320.1 alone, on 3.324.2: score 0.554 against 0.126 for the best of 200 shuffled copies: pass, but 3.324.2 had been seen. (b) The held key, unchanged, afterwards: 3.304.1 0.703 against 0.266, 3.320.1 0.619 against 0.144, 3.324.2 0.541 against 0.129: all pass. See [verification](verification/README.md).

**The three letters of 30 December 2026.** Not blind: the author of the criterion had seen the pages and the key before writing it. We had not applied the key to these letters by script before the criterion was hashed; the hunt had read fragments of 3.305.1 with it. Two agents copied the numbers without the key; the two copies agree on 1040 of 1041 numbers. One run of the measure, on 3.311.1 and 3.315.1 together (816 numbers): 0.9635 of the decoded letters fall in Spanish words, against 0.3837 for the best of 200 shuffled keys (threshold: 0.85, and 0.30 above the best shuffled key). It passes. 3.305.1 is outside the measure; its score, 0.9378, is only descriptive. The score counts Spanish words; it does not show that each word is right.

## What the cipher words say
- **DCXXI.3.304.1** (read). León. The writer is wholly surrounded by railways, so a rising there alone would fail; Jalisco and Michoacán should start first. The whole of the governor's guard would come over with him, although two of its leaders were made prisoners eight days before. All he needs is ammunition.
- **DCXXI.3.320.1** (read in part). "Charles" sets out his plan from Guerrero: his sector is strategic not only for taking the capital but for cutting the government's retreat along the Acapulco road, which a good source says the enemy means to use. With arms his group could shut the enemy up in the mountains of Guerrero. If this "master stroke" is too much, there remains a march on the capital with twenty or thirty thousand men, once the support "of the colossus" comes. Of the other contingents, Ismael's group is the most interesting and that of the South is far off. Berber, a supporter of Félix Díaz, is disliked by the "abogado".
- **DCXXI.3.324.2** (read). "Charles" reports that Joaquín Méndez, a leader from Guadalajara and the youngest nephew of "His Grace Mora y del Río", has come over after a long talk, and brings the state of Jalisco: ten to fifteen thousand men to gather in Michoacán. The promises of "Cantú and partners" are called childish tricks. Guerrero, Guanajuato and the State of Mexico will give thousands more, five states in all, and over 4,000 men will secure the landing. Berber brought Méndez in.
- **DCXXI.3.305.1** (decoded, not read). León. The writer, who calls himself the agent in this state, says that opinion there and in the whole republic is on their side and only waits for some movement to lend its help. He encloses two letters from friends. He has been to Celaya, and that district is under control with "very good elements". A Gral. Miguel García López came to him, showed letters of 1916, and put himself under his orders; the writer asks whether he did right to accept him.
- **DCXXI.3.311.1** (decoded, not read). "Charles" answers a letter of the 18th of the month before. Michoacán and Guanajuato alone would give five thousand men at once; with Colima, Jalisco, Guerrero and Mexico he counts on more than twenty thousand, and thinks thirty thousand can be gathered if "útiles" (supplies) are sent. He calls this force the army of the centre. He asks for hand bombs, dynamite, carbines and machetes for five thousand horsemen, artillery and some aeroplanes. The port he has already named can take ships of deep draught, and two thousand men would wait there for the shipment. He will be at his post after the twentieth.
- **DCXXI.3.315.1** (decoded, not read). "Charles" refers to his letter of the 4th of the same month. He promises no fewer than twenty thousand "partners" from the five states, asks that each rifle come with its bayonet and each man have a knapsack, and wants no outrages. His nucleus reaches the edge of the Federal District and should be the first in the capital. He asks Díaz to arm three nuclei: north, centre (his own) and south.

These are short accounts of the cipher words and the clear next to them. The people named were not looked up.

## Limits
- 3.304.1: the clear of every run but the date line stands at the foot of the page in ink, so it was known then. For run 2 that note has *rodeado de fuerzas fieles*, "surrounded by loyal forces"; the cipher has *rodeado de ferrocarriles*, "surrounded by railways".
- 3.320.1 and 3.324.2 have no clear on the page. Most of the cipher runs of 3.320.1 are struck through in ink, and the figures were read under the strokes.
- 3.320.1, run 14: 48-18-38-27-28-47-13-47-89-19 gives *maredicion*. We take it as *la rendición* with two slips; *maldición* is not excluded.
- The catalogue names a Charles Moneglia among Félix Díaz's agents (entry 1445). The letters are signed only "Charles"; we do not identify him.
- 3.305.1: page 1 has no signature. Whether a page 2 exists was not checked. In run 12 the name (Miguel García López) is what the key gives, but nothing else on the page confirms it. Without those three words the count is 37 of 43.
- 3.311.1: our sheet of 30 December counted 89 of 95; the script of this folder counts *ye* for *y de* as two words, so 89 of 96 is given here.
- 3.315.1, run 5: *treinta hombres*, "thirty men". *mil* seems to be missing; nothing is added.
- 3.304.1, 3.320.1 and 3.324.2: copied once, before any key was applied; doubtful signs were looked at again enlarged. No second copy was made. 3.305.1, 3.311.1 and 3.315.1 were copied twice; word division and the count of words are by one reader. All readers are the same model; no person has checked the copy or the reading.
- Hashes were made on our own machine, with no outside timestamp.

## Transcription doubts
- 48 (3.320.1, run 14, first number) - read: 48; checked: image, decode; it stands under the pen stroke and gives m where *la* needs 43 (l). The review of PR #4427 looked at the scan again and also sees 48; left as written, and counted as a hole
- 27/37 (3.305.1, run 11, sign 14) - read: _; checked: image, decode, transcription; the first figure is struck over, both copyists marked it doubtful and differ (37?, 27?). *quedó* would need 27; the image does not settle it, so it stays a hole
- 18-27 (3.311.1, run 7), 47 (run 11), 57 (runs 14 and 22) and 88 (3.315.1, run 26) - read: as struck; checked: image, transcription; both copies agree, and the key gives *ae*, *ios*, *of* twice and *objectivo*; left as written, and counted as holes

## Remaining gaps
- Slips of the typist - blocker: no-key-material; seven words of 3.320.1, two of 3.324.2, two of 3.305.1, seven of 3.311.1 and one of 3.315.1 are not letter for letter.
- One sign struck over in 3.305.1 (run 11) - blocker: illegible; 27 or 37.
- A second page of 3.305.1 - blocker: not-attempted; page 1 has no signature, and the viewer was not searched for a page 2.
- Other letters listed with this key - blocker: workable; DCXXI.3.237.2, 3.242.2, 3.244.2, 3.258.2, 3.268.1, 3.276.2, 3.279.1, 3.292.2, 3.318.1, 3.319.2, 5.446.2 and 6.533.1, listed in `held.json`, are not worked here.

## Escalation
- [x] siblings: the hunt of 23 Dec 2026 lists the letters of this key; three long ones (3.305.1, 3.311.1, 3.315.1) were added on 30 Dec 2026; the others are named above
- [x] clear-pages: DCXXI.3.240.1, deciphered between the lines at the time, gives the key; 3.304.1 has its clear at the foot of the page
- [x] known-keys: the held key fits
- [x] print: this repository and its pull requests; the HCPortal register of the project (two entries of this fonds, 3.244.1 and 3.250.2, not these letters); Narváez 2015 does not treat them. Narváez's book of 2019 was not checked
- [x] key-rebuild: 39 = Ñ and 58 = X added
- [ ] retry: a second copy of 3.320.1 was not made

## Prior work
Searched by shelfmark on 27 Dec 2026 in this repository (origin/main 55ad7a9c7ca: targets, catalogue, docs/keys.json, research) and in the diff of the open PR #3826: no hit. DECODE: not searched again; targets/mina1922/ariza_letters/NOTES.md reports no DCXXI record in its full public list of 23 Dec 2026. By the notes of catalogue 1445, Narváez 2015 treats only DCXXI.3.244.1, 3.250.2 and 6.588.1. Narváez's book of 2019 and HCPortal were not checked.

For the three letters added on 30 Dec 2026: `held.json` (hunt of 23 Dec 2026) already gives a first partial reading of 3.305.1: "León, Dbe 1°", "Muy Sr mío y amigo", "movimiento", "ayuda", "ahora", "Celaya", "elementos muy buenos". Our reading finds all of them again; the credit for them is the hunt's. For 3.311.1 and 3.315.1 this repository (origin/main a163a25c346) has only the shelfmarks. DECODE, HCPortal and Narváez's book of 2019 were not checked for these three letters. No claim of priority.

## Images
CEHM's public viewer. The page says "Todos los derechos reservados". The scans are linked, not copied.
