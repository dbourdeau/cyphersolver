# barragan1920: General Juan Barragán, Mexico City, to General Fortunato Maycotte, 15 April 1920, "clave uno veinte"

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, movimiento revolucionario de 1920, fols. 15-17 (UNM fapecft item 5841) (catalogue 11825). The scans are linked, not copied.

**Read in part.** 58 of 72 cipher words are sure (81 %).

30 December 2026: `t2`, the third form, set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words). 7 of 8 words. The first two forms (51 of 64) stay read in part.

[First two forms, PDF p. 15-16](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/5841/download#page=15)) · [Third form, PDF p. 17 (held out)](texts/t2_reading.md) ([English](texts/t2_translation.md), [scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/5841/download#page=17))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| First two forms, PDF p. 15-16 | 334 | 64 | 51 | 13 | 0 |
| Third form, PDF p. 17 (held out) | 38 | 8 | 7 | 1 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key
Four bands of 26 numbers (1-26, 27-52, 53-78, 79-99), each the alphabet a to z in order, starting at 1 = m, 27 = c, 53 = i, 79 = e. Full list in [key.tsv](key.tsv).

Found by machine on the first two forms: search over the starting letter of each band, for several alphabets and band lengths, scored with Spanish five-letter sequences. The heading *clave uno veinte* may name the key (20 = f, no simple link was found).

## Test
| Held-out passage | |
|---|---|
| Groups (in the key) | 38 (38) |
| Score with the frozen key | -1.967 |
| Best of 2000 shuffled keys | -4.955 |
| Shuffled keys at or above | 0 |
| Words read strictly | 7 of 8 (bar 60 %) |

The test passed. Details in [verification/README.md](verification/README.md).

## Context
Obregón had fled Mexico City a few days before and reached Guerrero. Maycotte, to whom this warning is addressed, went over to him.

## Independent solution
Vincent Johansson solved the same telegram independently and posted transcription, key and reading in issue #3179 (22 Dec 2026, 19:42 UTC), about two and a half hours before this folder was submitted (PR #3209, 22:09 UTC). The two transcriptions agree in all 372 groups, and the keys agree in all 54 numbers used in the text.

## Limits
- No person has checked the transcription or the readings. Both readers are the same model.
- A word seems to be missing near the start (*informes ... tomada por Obregón*). *Route* in the translation is a guess.
- *estos* runs across the second and third forms and is counted once, in the first.
- The two readers differ on 3 of 372 groups. A third look at the scan, with the text known, took the figures of the second reader: 51, 02 and 28 (first reading 59, 03 and 38). The key and the held-out form are not affected.

## Transcription doubts
- `51`, `02`, `28` (forms 1-2) - read: 51, 02, 28 (first reading 59, 03, 38); checked: image, decode, the independent transcription of issue #3179

## Remaining gaps
- the 14 words in braces in the readings - blocker: no-key-material; the figures on the form do not give the letter; the sender's draft is not in the file

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican folders named under Prior work; none is the same
- [n/a] clear-pages - not recorded by the contributor
- [x] known-keys - same comparison; no key fits
- [x] print - see Prior work
- [x] key-rebuild - the table is regular and complete
- [x] retry - a second blind transcription by the same model

## Prior work
None found on 22 Dec 2026: catalogue 11825 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Mexico City to Ciudad Bravos, Guerrero, 15 April 1920](https://www.ww1ciphers.com/m/3933). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 80% letter for letter. State kept: no higher state by our count.
