# canales1879: General Servando Canales to the War Ministry, Matamoros, April and June 1879, and General Cuéllar, Tula, May 1882

Status: read. Three telegrams of Canales with 76 enciphered words, and one of General R. Cuéllar of 15 May 1882 in the same key (below). For the three: The key gives 64 of them without a correction; the decipherments of the time on pp. 5 and 35-36 settle eleven more, and one word (88 87 84) is open. The telegram of 13 June has no decipherment in the file: all 5 of its enciphered words come out of the key.
Method: key recovered based on adjacent plaintext.
Catalogue: none (found in the file of `targets/mierteran1879`).

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, exp. XI/481.4/9925, on Memórica México: [PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf), 59 pages. No reuse licence was found, so no image is here.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [check](verify.py)

| telegram | pages | to | groups | cipher words | given by the key | decipherment of the time |
|---|---|---|---|---|---|---|
| 5 April 1879, received 12 April | 33-34 | Secretary of War | 220 | 40 | 33 | pp. 35-36 |
| 9 April 1879, received 19 April | 2-4 | General Manuel González | 175 | 31 | 26 | p. 5 |
| 13 June 1879 | 56 | Secretary of War | 21 | 5 | 5 | none |

## General Cuéllar, 15 May 1882, in the same key

Added on 27 December 2026 from issue #4428 (tox5tox5, with Claude Opus 5.6, CC BY 4.0). [Reading](reading_1882.md) · [English](translation_1882.md) · [numbers](transcription_1882.txt) · [word by word](words_1882.tsv) · [check](decode_1882.py)

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11689 p. 107](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11689.pdf#page=107) | Gen. R. Cuéllar | Tula, Tamaulipas, 1882-05-15 | 11689 p. 109 | 106 | 20 | 18 | 2 | 0 |

General Altamirano has ordered seventy-five horses to San Luis, and Cuéllar asks the minister to prevent it. The key, made from the telegrams of 1879, was not changed. It gives 103 of the 106 numbers. The other three stand in empty cells of the table: 26 for *s* in *dispuesto*, and 85 and 93 for *a* and *q* in *aqui*. The contributor takes 26 as a new value for *s*. In the table *s* already has 25, 45 and 55, so it may as well be a slip for 25, and key.tsv is left as it was. The ministry's clear copy gives both words.

So the key was in use three years later, by another general. The page and its copy were not compared with the scans in the review.

## What they say

Canales commands on the northern border. In April he reports unrest over the merging of battalions, asks for a steamer and money for the officers who are left over, and complains that a circular of the Ministry of Finance undoes what the Government had promised him; he has asked the President to relieve him. In June he reports that a second lieutenant of the 16th Battalion at Mier shot an old man who could not tell him where a runaway corporal was.

## Cipher and key

Single letters as two-figure groups inside clear Spanish. The first figure names one of three rows, the second the letter:

| first figure | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 3, 6 | f | h | d | i | e | a | j | g | c | b |
| 2, 4, 5 | y | ? | v | q | x | s | ? | z | u | t |
| 7, 8, 9 | ? | p | m | ? | n | ? | r | o | ll | l |

It differs from the keys of `canales1878` and `mierteran1879`. Pablo Martínez Bernal first read p. 56 from the pattern of *anciano*, then built the table from the two telegrams of April and their decipherments, without p. 56.

## Checked in the review of issue #3534 (24 Dec 2026, an AI agent)

- All 416 groups transcribed again from the scan, since the issue has no full transcription. The table gives the contributor's fit: the same nine groups differ from the decipherments.
- The nine: p. 33 87 (n), 83 and 52 (qu); p. 34 16 (r), 84 (r), 19 (t); p. 3 67 (e); p. 4 28 (s), 34 (d). Each is one figure off (87 for 84, 84 for 86, 16 for 86, 67 for 64 and so on).
- Beyond them: *fiado* lacks its f and *destruir* its first r on p. 2; p. 34 has *pags* where the copy has *paga*; p. 33 has a clear *á* inside the cipher word *ron*, left out of the reading.
- The copy on p. 5 leaves out *ayer* (15 40 14 86, p. 4), as the contributor found, and *se ve* (25 14 42 34, p. 2). The copy on p. 36 has *situármela* where the form has *avisarmela*, and 31 where the form has 33.
- The telegram of June is the test of the table: 21 groups, 5 words, none corrected.
- `docs/_validate.py` (24 Dec 2026, `mk_validation.py`, `validation.tsv`): pass. The reading scores -2.329 per letter, the best random key -5.732, the best key fitted to shuffled groups -3.379.
- `docs/_replay.py` (`replay.py`): the key reproduces the reading, and every difference is marked in it.

## Prior art

The two April telegrams were deciphered at the War Ministry. None found for that of June: `targets/mierteran1879` (literature on the file), HCPortal's register.

## Transcription doubts

- 45 after "de este me" (p. 34) - read: 45 55 64, "mes, se"; checked: image, decode
- "15" after 15 in "el dia 15" (p. 34) - read: the number 15 in clear; checked: image, decode (the group before it gives *dia*), copy (p. 35)
- "33" after "del dia" (p. 34) - read: 33 in clear, 31 in the copy; checked: image, decode (the group before it gives *dia*), copy (p. 36)

## Remaining gaps

- 88 87 84 (p. 33) - blocker: open-codes; the table gives ll, o, n; the copy has "alarmantes"

## Escalation

- [x] siblings: the contributor found no other Canales telegram in cipher in the file
- [x] clear-pages: pp. 5 and 35-36
- [x] known-keys: canales1878 and mierteran1879 do not fit
- [x] print: none found
- [x] key-rebuild: a regular table of three rows
- [x] retry: every group read again on the scan

## Credit

The telegram of 15 May 1882: tox5tox5, with Claude Opus 5.6 (issue #4428, CC BY 4.0). The rest:

Pablo Martínez Bernal, with Claude Opus 5.6: key and readings, issue #3534, CC BY 4.0. Transcription and translation: the review (AI agent). No person has compared the groups with the scan.
