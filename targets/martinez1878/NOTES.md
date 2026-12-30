# martinez1878: General Servando Canales, Matamoros, to the Minister of War, 13 August 1878, in “Clave Ygº Martinez”

Status: already solved. The clear copy of the time is in the same file. This folder adds the key and the copies. Key alone: 48 of 57 cipher words; with the clear copy 56.
Found by tox5tox5 (issue #5240, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11891 pp. 222-223](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11891.pdf#page=222) | Servando Canales | Matamoros, 1878-08-13 | p. 225 | 257 | 57 | 48 | 8 | 1 |

Together: 257 numbers, 57 cipher words, 48 from the key, 8 more from the clear copies, 1 not settled.

## The key

The telegram names its key “Clave Ygº Martinez”. 43 numbers have a value; the issue first said 44 and corrected it. 6 stands once, in *una*, and is left open.

Evidence: 248 of the 257 numbers agree with the clear copy (p. 225), counted by script.

## Test

The statistical test of the repository (`docs/_validate.py`) passes: the reading scores -2.307 per letter, the best key fitted to shuffled numbers -3.303.

## Remarks

In the clear copy the sentences are the same as in the cipher. *una* (6 27 2) is not in the copy, so it stays open.

By the contributor, “25 6” in the first copy was to be read “2 56”; the scan of p. 222 has it so.

## Words with a slip

The word, and in brackets what the key gives:

- 11891 pp. 222-223: *segura* (segurm), *amigo* (amogo), *gobierno* (gobino), *saldar* (sadar), *que* (bue), *contratadas* (contratadar), *sistema* (siavtema), *de* (ce). Not settled: *una* (6 27 2 = ?na)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: 11891 pp. 222-223 (first sheet (p. 222) and the clear copy (p. 225)). They agree.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- none marked by the contributor.

## Remaining gaps

- 11891 pp. 222-223: 1 of 57 words not settled - blocker: no-key-material; the clear copy of the time has a blank here or does not settle them.

## Escalation

- [x] siblings: the contributor went through the files; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: By the contributor the numbers were run through 1,070 key tables of the project; none gives the text.
- [x] print: a short web search only.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5240): the telegrams, the copies, the key and the readings. Counts and checks: the review (AI agent).
