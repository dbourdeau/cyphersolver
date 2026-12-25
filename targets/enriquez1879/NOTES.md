# enriquez1879: General J. Enríquez, Puebla, to the Minister of War, 22 and 23 April 1879

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9925 (catalogue 11487). The scans are linked, not copied.

**Read** (short-text floor). 28 of 31 cipher words are sure (90 %). Each document has fewer than 40 cipher words and at most 2 holes (holes: t1 2 of 10, t2 1 of 21), so each counts as read under README Conventions of 19 November 2026. The holes stay as listed below; no word is newly read.

[22 April, PDF p. 24 (held out)](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf#page=24)) · [23 April, PDF p. 25 (used to build the key)](texts/t2_reading.md) ([English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf#page=25))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| 22 April, PDF p. 24 (held out) | 52 | 10 | 8 | 1 | 1 |
| 23 April, PDF p. 25 (used to build the key) | 103 | 21 | 20 | 1 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key
Units 2, 4, 6, 8, 1, 3, 5, 7, 9, 0 stand for a to j when the tens figure is 2, 3 or 4, for k, l, ll, m, n, ñ, o, p, q, r when it is 1, 5 or 7, and for s, t, u, v, x, y, z when it is 6, 8 or 9. Full list in [key.tsv](key.tsv).

Found by machine on the telegram of 23 April alone: annealing over a table of three alphabetical rows (order of the units, row of each tens figure), scored with Spanish five-letter sequences. The model came from the 1908 key of Zenón Noriega (catalogue 11493).

## Test
| Held-out passage | |
|---|---|
| Groups (in the key) | 52 (50) |
| Score with the frozen key | -2.804 |
| Best of 2000 shuffled keys | -5.417 |
| Shuffled keys at or above | 0 |
| Words read strictly | 8 of 10 (bar 60 %) |

The test passed. Details in [verification/README.md](verification/README.md).

## Context
The minister's draft answer on p. 24, in clear, orders that the force about to leave be given what it needs. It agrees with the reading.

## Limits
- No person has checked the transcription or the readings. Both readers are the same model.
- After the machine search and before the key was frozen, the telegram of 22 April was looked at with the table. The key was not changed after that.
- Two groups of the first telegram are single figures, 4 and 6. The word is left as a hole.
- The initial of the sender is read J. on p. 24; p. 25 is less clear.

## Transcription doubts
- `4`, `6` (t1) - read: single figures; checked: image, decode
- the words in braces in the readings: *lista*, *verificado* - read: as on the form; checked: image, decode

## Remaining gaps
- lista (t1), verificado (t2) - blocker: no-key-material; the figures on the form do not give the letter; the sender's draft is not in the file
- one word of t1, groups 37 42 4 6 31 - blocker: no-key-material; two groups are single figures on the form

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican folders named under Prior work; none is the same
- [x] clear-pages - the minister's draft answer on p. 24 agrees with the reading
- [x] known-keys - same comparison; no key fits
- [x] print - see Prior work
- [x] key-rebuild - the table is regular and complete
- [x] retry - a second blind transcription by the same model

## Prior work
None found on 22 Dec 2026: catalogue 11487 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.
