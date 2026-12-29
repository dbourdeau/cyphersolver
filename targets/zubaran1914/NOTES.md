# Rafael Zubarán, Washington, to Venustiano Carranza, 1 and 2 November 1914 (`zubaran1914`)

Status: in progress

Two part-cipher telegrams. The key is complete. The typed telegram is read in part, 64 of 76 cipher words (84.2%). The sixteen handwritten sheets are decoded, not read: 152 of 287 words (53.0%, under 60%) come from the table without a changed letter.

- **Catalogue:** 13000 (the sheets). The typed telegram was not in the catalogue.
- **Archive:** AHSEDENA, Fondo Operaciones Militares, exp. XI/481.5/96, tomo V: typed telegram no. 35, PDF pp. [162](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_96_5.pdf#page=162)-163 (stamped 1153, 1154); sheets, PDF pp. [164](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_96_5.pdf#page=164)-179. Scans on Memórica México; no image is copied here.
- **From, to:** Rafael Zubarán Capmany, Washington, to Venustiano Carranza, Puebla. The typed telegram left on 2 November and has the Puebla stamp of 3 November 1914.
- **Cipher:** letters exchanged in pairs, one table for each day of the week. The first word of the telegram names the day: *Domingo* (1 November 1914 was a Sunday) and *Lunes* (2 November). Prabal Gupta had seen the same use of the first word in the telegrams of 1915 (`carranza1915`). The tables of 1915 are different.

| Table | Pairs |
|---|---|
| Domingo | at bl cu dk ey fj gh iv mz nr oq ps wx |
| Lunes | aq bp cm dk er fj gh iy lx nt ou sv wz |

In the typed telegram one run of cipher (YP ATKQP CIVKQP, "estados unidos") is in the Domingo table.

## Files

[transcription.txt](transcription.txt) · [key.tsv](key.tsv) · [reading.md](reading.md) · [translation.md](translation.md) · [decryption.txt](decryption.txt) · `decode.py` (key output, check of the reading, word count; `decode.py control`) · `replay.py`

## What it says

The sheets pass on a memorandum against José Manuel Cardoso de Oliveira, the Brazilian minister, who looked after American interests in Mexico: a friend of Huerta, close to Carden, and without recognised standing, so that Carranza's government could send him away. The typed telegram sums up the American press: a new crisis over Veracruz, and Villa's army moving on Mexico City. These are claims of the senders; nobody has checked them.

## How it was solved and checked

- Tarruck Wheeler with Claude (issue #4752, 28 December 2026): "utnkq pq" on sheet 2 and "utnkq pqgt sido el defensor" on sheet 5 gave "Cardoso" and "Cardoso ha sido". With "gobierno del señor Carranza" on sheet 1 the other pairs followed. A solver that did not use the reading gave the same pairs.
- Review (AI agent, 28 December 2026): `decode.py control` finds all 13 pairs of both tables again from random pairs. Against 2,000 random pair tables the sheets score z = 7.1 and the typed telegram z = 8.1; no random table comes near.
- `decode.py` also checks that every difference between key output and reading is in brackets. It is.
- Scan: the review compared the typed telegram (both pages) and sheets 2, 3, 7, 8, 13 and 14. Changes: MQVI for MCVI in the telegram (*Zacatecas* is then right), "aavkon" and "vsor" on sheet 13, "alenoct" on sheet 14. With "alenoct" the guess *recuerda* has no support from the table. Sheets 1, 4-6, 9-12, 15 and 16 were not compared.

## Transcription doubts

- g and q (all sheets): alike in the clerk's hand; the copy writes q. In 11 places the reading has H where the copy has q; a g there would give the H.
- "bqpy" (sheet 7): the second letter may be y.
- "sbqkel" (sheet 13): the fourth letter is written over.

## Remaining gaps

- the sheets, 135 of 287 cipher words with a changed, supplied or missing letter - blocker: workable. The letters were copied once, and ten sheets have not been compared with the scan by a second reader. Most slips are single letters, by the telegraph clerk or the copy.
- "yscor eq" (6), "jukrs" (8), "alenoct" (14) and the first "Carden" (14) - blocker: workable. Not read, or guessed from the sense.
- the typed telegram, 12 of 76 words with a slip - blocker: open-codes. Both pages agree with the scan; the slips are in the received telegram.

## Escalation

- [x] Siblings: the tables of `carranza1915` do not fit (sweep of 27 December 2026).
- [x] Key rebuild: from the text, twice.
- [ ] A second, independent copy of sheets 1, 4-6, 9-12, 15 and 16 from the scans.
- [ ] The sent copy of the telegrams or Zubarán's papers.

## Prior art

No reading was found: the vetting of catalogue 13000 (27 December 2026: DECODE, Cryptiana, Lasry's list, the WWI Cipher Repository) and the contributor's two web searches. Printed editions were not searched. Roberto Narváez's article on Constitutionalist ciphers of 1914-1915 (*Historia Mexicana*, 2025) could not be opened.

## Credit

Tarruck Wheeler with Claude (Anthropic): copy, both tables, reading, translation, and the find of the typed telegram (issue #4752, CC BY 4.0). Daniel Bourdeau: catalogue entry 13000. No person has checked the letters or the reading.
