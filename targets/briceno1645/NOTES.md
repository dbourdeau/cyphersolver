# briceno1645: Philip IV to Antonio Briceño Ronquillo in Rome, Madrid, 31 December 1645

Status: already solved. The decipherment of the time is in the same unit; new here is the key.
Found by Carlos Ortega (coforfe), with Claude (issue #4892, 29 December 2026), CC BY 4.0. Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [decipherment of the time](period_text.txt) · [Spanish](reading.md) · [English](translation.md)

## The letter

Toledo, Archivo Histórico de la Nobleza, OSUNA,CT.7,D.17(1-3), [PARES 3939447](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939447), 21 images. View 2: the letter, 17 lines of cipher with a clear address. View 3: the decipherment, in another hand. Views 4-21: the French paper that went with it, in clear, not transcribed.

The king sends his man in Rome a paper found on a French minister captured in Flanders. He is to show the Pope that the French refuse peace. The minister has not been identified.

## The key

76 signs. The contributor's table was made by hand from the whole letter and its decipherment.

- Written syllables: the vowel stays and the consonant changes: *vo* = co, *xo* = lo, *ya* = ma, *me* = de, *lo* = do; *s* stays.
- A vowel with l is that vowel with n (*al* = an, *el* = en); with t it is r and the vowel (*at* = ra).
- Numbers in rows of five for a, e, i, o, u: 30-34 b, 35-39 f, 40-44 g, 45-49 n, 50-54 p, 55-59 t.
- Low numbers and single letters for letters: 2 a, 8 s, 11 e, 18 n, 22 r, 26 i, *a* f, *g* d, *h* l, *m* o.
- 60 *que*, *mul* ministro, *mat* cho, crossed f *hecho*. The crossed o and the loose hook mean nothing.

### Correction made in the review

The contributor writes that the secretary skips syllables (*sa-ca* for *sacado*). He does not. The two blind copies wrote the long looped l differently, and the consensus copy left out 27 places for that reason. In reader A's full copy the missing syllables are there: *sa ca* **lo** = sacado, *pa re ci* **lo** = parecido, *co no ci* **lo** = conocido, *en te n* **le** *r* = entender, **li** *ve* = dice. So *lo* = do, *le* = de, *li* = di, in the same row as the contributor's *la* = da. This folder uses reader A's copy.

Four words do not come out exactly: *desconfianza* (47 where 37 is wanted), *remitiros* (*y* where mi is wanted, perhaps *yi*), *intencion* (last sign read *el* by one reader and *al* by the other; *ol* is wanted) and the last word, where the signs give *dicen* and the decipherment has *dijeren*.

## Is the key new?

Compared by script with the key files of the Rome embassy and of other correspondents of Philip IV in this repository. None gives more than 0.24 of the lettering; shuffled values give up to 0.28.

- K1, the royal cipher of 1644-45 (`albornoz1648/key_K1.tsv`, `albornoz1646`, `ronquillo1645`, `ronquillo1646`): 0.17 to 0.19. This is a surprise, because Ronquillo used K1 in Rome in the same weeks.
- K2, the embassy cipher of 1648-50 (`albornoz1648`; table A of `cardenas1650`): 0.07 and 0.21. Table B of `cardenas1650`: 0.14.

The method of the table is that of K2 and of Cárdenas's tables; the values are different.

## Tests

By the contributor, with the prediction saved first: a table drawn by program from the first half gives 0.545 of the lettering of the second half (threshold 0.465, shuffled at most 0.365). It passes narrowly. The full table was made afterwards from the whole letter and has no held-out test.

Review, with its own script: the contributor's figure for the full table, 0.941, comes out the same; with shuffled values at most 0.28. With reader A's copy and the corrections above it is 0.972 (`python decode.py --check`). That is a description, not a test.

## What was checked

- The first three lines of the cipher, against the crop that the contributor published. They agree with reader A, except one sign: 20, not *ro*.
- PARES answered 403 to the review's script, so nothing else was compared with the scan.
- One reader (a model) copied the decipherment. No person has checked the signs, the text or the translation.

## Prior work

The contributor found no earlier edition or key. The review searched this repository only. The unit was a lead in issue #4743 and a known hit of `research/pares_ags`.

## Remaining gaps

- *desconfianza*, *remitiros*, *intencion* and the last word: one sign each - blocker: workable (look at lines 5, 9, 12 and 17 on the scan)

## Escalation

- [x] siblings: K1 and K2 of the Rome embassy and Cárdenas's tables compared
- [x] clear-pages: the decipherment of the time
- [x] known-keys: none fits
- [ ] print: the correspondence of the embassy not searched
- [x] key-rebuild: the table, with the corrections above
- [ ] retry: the four signs on the scan
