# noriega1908: Zenón Noriega, La Ascensión, to General José María de la Vega, 10 July 1908

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/14710 (catalogue 11493). The scans are linked, not copied.

**Read** (short-text floor). 25 of 28 cipher words are sure (89 %). Each document has fewer than 40 cipher words and at most 2 holes (holes: no1 2 of 19, no2 1 of 9), so each counts as read under README Conventions of 19 November 2026. The holes stay as listed below; no word is newly read.

[No. 1, PDF p. 81-82 (used to build the key)](texts/no1_reading.md) ([English](texts/no1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=81)) · [No. 2, PDF p. 80 (held out)](texts/no2_reading.md) ([English](texts/no2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=80))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| No. 1, PDF p. 81-82 (used to build the key) | 121 | 19 | 17 | 2 | 0 |
| No. 2, PDF p. 80 (held out) | 46 | 9 | 8 | 1 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key
Units 1 to 0 stand for a to j when the tens figure is 7, 8 or 9; units 3 to 0 for l, ll, m, n, ñ, o, p, q when it is 4, 5 or 6; units 1 to 9 for r, rr, s, t, u, v, x, y, z when it is 1, 2 or 3. Full list in [key.tsv](key.tsv).

Entered by hand with probable words in no. 1: *Palomas* and *Boca Grande* after 'procedente' and 'pasando por' share the value 71 = a, and *hombres* after 'veinticinco' then fits. An annealing run with these values fixed gave the rest, and the values fell into a regular table.

## Test
| Held-out passage | |
|---|---|
| Groups (in the key) | 46 (45) |
| Score with the frozen key | -2.226 |
| Best of 2000 shuffled keys | -5.370 |
| Shuffled keys at or above | 0 |
| Words read strictly | 8 of 9 (bar 60 %) |

The test passed. Details in [verification/README.md](verification/README.md).

## Context
The telegrams belong to the operations that followed the raid on Palomas at the turn of June and July 1908.

## Limits
- No person has checked the transcription or the readings. Both readers are the same model.
- After the table was settled but before the key was frozen, the first word of no. 2 (*Corralitos*) was seen to fit it. The key was not changed after that.
- The rendering of *lo acompaña gente para correos rápidos* is uncertain: the telegram has no punctuation there.

## Transcription doubts
- the words in braces in the readings: *jefe*, *terreno*, *cansan* - read: as on the form; checked: image, decode

## Remaining gaps
- jefe, terreno (no. 1), cansan (no. 2) - blocker: no-key-material; the figures on the form do not give the letter; the sender's draft is not in the file

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican folders named under Prior work; none is the same
- [n/a] clear-pages - not recorded by the contributor; the three pages of the entry carry no decipherment
- [x] known-keys - same comparison; no key fits
- [x] print - see Prior work
- [x] key-rebuild - the table is regular and complete
- [x] retry - a second blind transcription by the same model

## Prior work
None found on 22 Dec 2026: catalogue 11493 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.
