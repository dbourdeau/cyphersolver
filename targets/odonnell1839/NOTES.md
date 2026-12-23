# odonnell1839: Leopoldo O'Donnell to Baldomero Espartero, three cipher letters, 21-22 October 1839

AHN, DIVERSOS-COLECCIONES,195,N.51, PARES 4180419 (catalogue 5350, 5351, 5352). Origen de los datos: Ministerio de Cultura. The scans are [linked](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/4180419), not copied.

Status: read in part. 61 of 78 cipher words are sure (78 %), 16 carry a corrected or supplied sign, 1 is not read. By letter: 5350 48 of 53, 5351 2 of 4 (read under the floor for short texts, 2 holes), 5352 11 of 21. Mark Vladimir Prizmic worked on these letters before us: see [Prior work](#prior-work).

| Letter | Images | Groups | Cipher words | Sure | Restored | Not read | |
|---|---|---|---|---|---|---|---|
| 5350, Camarillas, 21 October | 8-9 | 291 | 53 | 48 | 4 | 1 | [reading](texts/5350_reading.md), [English](texts/5350_translation.md) |
| 5351, on the road, 21 October | 12-13 | 32 | 4 | 2 | 2 | 0 | [reading](texts/5351_reading.md), [English](texts/5351_translation.md) |
| 5352, Camarillas, 22 October | 14-15 | 123 | 21 | 11 | 10 | 0 | [reading](texts/5352_reading.md), [English](texts/5352_translation.md) |

A word is *sure* when every letter comes from the key and from a first-choice reading of the numbers.

## Key
Each number is one letter. The alphabet has 24 signs: a b c d e f g h i j l ll m n o p q r s t u x y z (u also stands for v).

| Numbers | Order |
|---|---|
| 1-24 | backwards, 1 = z to 24 = a |
| 25-48, 49-72, 73-96, 97-120, from 121 | forwards, starting again at a |

51 values were read on the first strip of 5350, from words the clear text suggests (*reconocimiento*, *fortificarle*, *mantener*, *punto*). All 51 fit this rule; the rule then gave the others. [key.tsv](key.tsv) marks which are which. The other two letters confirm *ll* (*Camarillas*, *llevar*, *Villafranca*). No word confirms *x*. The highest number used is 141.

## Tests
The key was frozen on the first strip of 5350 and never changed. One run on each of the other parts.

| Held out | Groups (in the key) | Score | Best of 200 shuffled keys |
|---|---|---|---|
| 5350, second strip | 135 (135) | -2.443 | -6.393 |
| 5351 | 32 (32) | -2.287 | -5.392 |
| 5352 | 122 (122) | -3.523 | -6.046 |

All three passed. Details, and one flaw in the first test, in [verification/README.md](verification/README.md).

## Prior work
Mark Vladimir Prizmic, "Three diplomatic ciphers partly read", Zenodo, 13 December 2026, [doi 10.5281/zenodo.25132015](https://doi.org/10.5281/zenodo.25132015), with a data file.

What he had:
- the system: a homophonic substitution of single letters;
- three words: *reconocimiento* (5350), *reconoceré* (5351), *Fortanete* (5352);
- 19 number values for 10 letters. 15 agree with our key. Four differ: 13 (f, ours ll), 23 (e, ours b), 29 (o, ours e), 33 (o, ours i);
- a provisional transcription of all three letters. He names the small images as what blocked the rest.

What this folder adds: the rule of the key, so all its values; the other words; second transcriptions; the tests.

What we took from him, after our own readings: the numbers that the watermark hides on our image of 5350 (52 is followed by 63 61 21 62 97 110, *dominan* with 21 for an i), and the clear words *Sin duda* in the same place.

When we saw it: the Zenodo page after the key was frozen and the second strip measured, but before 5351 and 5352 were transcribed; the paper and data file after all three tests. The transcribers and the second readers never saw it.

Nothing else found on 22 December 2026 in the catalogue, targets/, issues and pull requests, or one web search. Not checked: DECODE, Cryptiana and HCPortal live.

## Remaining gaps

- 16 words with a corrected or supplied number, and one run not read (97 13 65 97 in 5350) - blocker: illegible; most hang on 3 or 9 in images of about 1050 x 185 pixels.

## Escalation

- [ ] siblings: other O'Donnell or Espartero letters of October 1839 in the same collection were not looked for.
- [x] clear-pages: the clear text of the three letters read; no decipherment on them.
- [x] known-keys: Prizmic's 19 values compared (above).
- [ ] print: DECODE, Cryptiana and HCPortal not checked live; no edition of the two generals' letters searched.
- [x] key-rebuild: the rule gives every number.
- [x] retry: a blind second transcription and a second reading of each letter.

## Limits
- Restored words in 5350: *reconocimiento* (last number 29, e, for o), *propósito* (37 for 39, 65 for 63), *Alfambra* (29, perhaps 23), *dominan*. Not read: 97 13 65 97 before *recibir*, where the sense wants *hasta*.
- Restored words in 5351 and 5352: 14 numbers need a correction. Five are the second choice of one of the transcribers (3 or 9, mostly); nine rest on the sense alone. *Camarillas* also stands in clear in both letters. *Fortanete* and *Villafranca* rest on the remaining letters and the region.
- The images are about 1050 x 185 pixels. A larger scan would settle most of the doubtful numbers.
- No person has checked the transcriptions or the readings. All readers are the same model.
- One clear word of 5352, *el Sit.º*, is uncertain.
