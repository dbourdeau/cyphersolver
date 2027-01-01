# pena1685: Antonio de la Peña y Zúñiga, Brussels, three letters of 1685 (catalogue 2705)

Status: **read in part, open avenues** (319 of 337 cipher words, 94.7%, strict count: 22 August 96 of 101 and 5 September 135 of 141 are read; 19 September 88 of 95 is read in part)
Key state: recovered; two signs without a value

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Archivo Histórico de la Nobleza (Toledo), OSUNA,CT.80, [D.10](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920970), [D.11](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920971) and [D.12](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920972). Spanish, mostly in clear, with cipher between the sentences. The addressee is called only "Excelencia"; the archive suggests the Duke of Béjar.

Method: key recovered from ciphertext-only.

## The key

- Numbers stand in rows of five: one consonant with a, e, i, o, u. A stroke through the number (-), a stroke above (=) or a dot after it (.) changes the consonant.
- Single letters are the alphabet, moved. A circumflex (^) gives a second row. Some written syllables stand for others, such as bo for zo.
- Words: 126 correo, 165 gobernador, 170 gobierno, 172 general, 214 respuesta, 215 Rey, 216 Reina.
- 7, 8, 9, 300, 320, 360, 400, w and the flourishes have no value and stand mostly at the start or end of a passage.

key.tsv lists every sign of the letters. Values that the contributor deduced only from the order and that do not occur are not in it.

## Count

`python decode.py count` prints the count and writes words.tsv. A word with a letter that the key does not give is a hole. The code words 172, 214 and 215 stand once each and count as holes too. The contributor counts 321.

## Checked in the review (30 December 2026)

- The table was typed again from the issue and run by our own script: it gives the posted syllables.
- `docs/_replay.py`: reproduces, every difference marked.
- One web search: no print of the letters found.
- Not checked: the photographs (PARES answered 403 to one plain request, and we stopped); the contributor's tests, which we read but did not run; the persons. No person has checked the reading.

## Transcription doubts

- 11.5.7 `k` where the sentence wants y, 11.5.7 `2. 5-` in afeite, 12.1.4 `32` in último - read: as copied; checked: image (contributor, two copies), decode
- the other slips are the bracketed words of reading.md - read: as copied; checked: image (contributor, two copies), decode

## Remaining gaps

- 13 words with a slip of the writer or of the copy - blocker: workable; the places can be looked at again on the scans
- the signs 206 and x- - blocker: open-codes; each stands once
- 172 general, 215 Rey, 214 respuesta - blocker: needs-physical-access; each stands once; the key may be in the Osuna papers

## Escalation

- [x] siblings: three letters with one key. Other letters of the same writer in OSUNA,CT.80 were not searched.
- [x] clear-pages: the clear sentences around the cipher were used.
- [x] known-keys: none matched, as the contributor reports.
- [x] print: the contributor's search and one web search in the review found no print. The life of the Duke of Béjar (E. Zarza Sánchez, 2017) was not seen.
- [x] key-rebuild: the table is in key.tsv.
- [x] retry: the contributor settled the signs on which his two copies differ on the enlarged photographs; the slips and the two signs stay open. Next: the key in the Osuna papers (the postscript of 22 August says that the addressee's secretariat has it).

## Credit

Carlos Ortega (coforfe), with Claude: transcription, key, reading and translation (issue #5515, https://github.com/coforfe/cartas-pena-zuniga-1685, texts CC BY 4.0). Strict count: the review (AI agent).
