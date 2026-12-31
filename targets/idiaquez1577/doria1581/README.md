# doria1581: Juan Andrea Doria to Juan de Zúñiga, 1 August 1581, a cipher letter and its decipherment of the time

Part of `targets/idiaquez1577` (same cipher, Cp.30). This folder is not a new key: it checks the published table on a pair and adds code words.

Status: already read at the time (the decipherment is in the same legajo). Key state: known (Cp.30).
The test fixed in advance was **missed**: agreement 0.834, for a threshold of 0.85 (best of 200 shuffled tables: 0.303).

## The documents

Archivo General de Simancas, Estado, legajo 1415:

| No. | What | PARES |
|---|---|---|
| 43 | the letter: two lines in clear, then 38 lines of cipher (763 signs); on the back, a note that it was deciphered. One of the 30 letters of catalogue 745 | [6688267](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/6688267) |
| 38 | "Descifrada de copia de carta de Juan Andrea Doria al Comendador mayor de Castilla, a primero de Agosto 1581" | [3644268](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3644268), item "38-39" |
| 39 | a second exemplar of the cipher, in the same PARES item | same |

Seen: the 4 images of no. 43 and 7 of the 8 images of nos. 38-39. The missing one is the sixth, the second page of no. 39. No image is republished here.
Origen de los datos: Ministerio de Cultura.

## What the letter says

Doria has two letters of the King. He asks for news of Luchali (Uluj Ali) and of where he went after he was seen from Malta. The season is late, so the 20 galleys
that the King wants with the tercio of Don Hernando de Toledo could come at once, for the Empress's voyage; more than 20 would be better.
The King wants the Turk to believe that the truce made by Juan Marliani in Constantinople will be kept. Doria will be back in Genoa in 10 or 12 days.

## Prior work

The cipher is Philip II's Cp.30, known from J. P. Devos and S. Tomokiyo (Cryptiana). In this repository: `perez1578`, `idiaquez1577` and `genova1580`
(Brice Dudout), `idiaquez1577/sfondrato1581` and issue #5492 (Carlos Ortega, coforfe), `idiaquez1577/doria1577` (Brice Dudout, with WAINUT's work on 1410,115),
`genova1580/mendoza1581` (Andrew Aymeloglu), `farnese1580`. We found no transcription or reading of nos. 38, 39 or 43 in the repository.
We did not search printed editions for this letter.

## Method

1. Two blind copies of no. 43, a blind arbiter for the 105 places where they differ or doubt, and one blind copy of the first page of no. 39. Two copies of the
   decipherment. All by Claude models. **No person has compared the copies with the images.**
2. Table built from the first 26 lines only (`pairs_train.txt`), with nothing added from the published tables. The last 12 lines were set aside.
3. One test on the 12 lines, with rules, scripts and copies hashed before (`PROTOCOL.md`, `HASHES.txt`).

## Result

| | |
|---|---|
| signs in the test | 236, of which 221 with a value |
| agreement in characters | **0.8339** (criterion: 0.85) |
| best of 200 shuffled tables | 0.3028 (criterion: margin of 0.30; margin found 0.531) |
| strict / wide count | 0.8339 / 0.8331 |

The first half of the criterion is missed, the second is met. We did not run it again. The 15 signs without a value are nearly all signs that the first 26 lines do not
have: mostly signs for whole words (*seguridad*, *Constantinopla*, *Genova*...), each of which costs many letters. The full output is in `MEASURE.txt`.

After the test, and only as a description: the **published** tables, unchanged, give 0.865 on all 38 lines (24 signs without value) and 0.851 on the 12
lines (`compare.py`). Known limit of these figures: the decipherment leaves out a passage that is in the cipher (below).

## Our table against the published ones

`comparison.tsv`: 45 base signs (one of them the syllable group `{yim}`), 5 vowel marks, 7 marks above and 41 word signs from the training lines.

- **Same**: every vowel mark, every mark above, and every base but one. That one, `5`, is a doubt of shape: the copyists wrote 5 for a long s (*se*, *sol*) and for an l (*lu*).
- **Word signs not found in the published tables**, training lines: `46` allí, `90` cargo, `46*` quanto, `139*` vitualla, `150+*` ilustrísima, `{col}` emperatriz, `{da}` comodidad,
  `{fol}` España, `{tim}` número, `{zal}` inconveniente; `65+` avisa- is a form of the published `65` aviso. `45` allá is not in a table, but `doria1577/key.tsv` cites it in its notes.
- **Reserved lines, set down after the test** (`after_test.tsv`, one place each, not tested): `127*` turco, `85*` seguridad, `68_` reynos (published: `68*` reyno), `{ja}` Constantinopla, `{rol}` Génova.
- **Different**: `{ja}`. The published value is *duque*, but `Ta` *duque* is also published, and capital J and T are close in these hands. Open.
- **Open**: `1@`, once, where the decipherment has *ti* (*entienda*).

Several of the added words fit the alphabetical order of the code (`{rol}` between *gente* and *genovés*, `{ja}` between *consideración* and *cosa*, `{zum}` *para que* next to
`{zom}` *para*). We looked at the order after finding the words: support, not proof. Most of these values rest on one place.

## Where the decipherment of the time leaves the cipher

- **A passage left out.** After *a V. S. Ill.ma* the cipher goes on *y todavia pues su Magestad manda que diga a V. S. Ill.ma lo que se me offresce* (43r L06-L07). The decipherment has only
  *a V. S. lo que se me offresce*: the eye went from one *V. S. Ill.ma* to the next. No. 39 has the passage too. The reading of it here is ours, from the table.
- **"falta", not "diligencia".** 43v L18: the decipherment has *no puedo hazer ninguna diligencia*; the sign is `{jol}`, *falta* in the published table, while *diligencia* is `{ra}`.
  *Ninguna falta* also suits the sentence better: he is so near that his absence does no harm. This is an analysis from one sign.
- *cerca* (cipher `7.v 7+`, *cer-ca*) where one copyist of the decipherment read *certa*, the other *cerca*. The reference kept *certa*, since it was fixed without using the cipher.
- `10` *a* stands before *Luchali* (twice; once it is `9` *a*), so the cipher has *Aluchali*.

## Departures and limits

- The alignment was not blind: the agent who made the pairs had seen all the images, the reserved lines included, and knew the published table (said in `PROTOCOL.md` before the work).
- Item `8. 15e:` is entered as *be-llo*; the decipherment has *saberlo* (in the same way *emplea-llas*, *emplearlas*).
- In this hand 6 and b have one shape. `6` is written everywhere.
- The arbiter checked the difference between `+` and `|` only at the listed places.
- `AMENDMENT-1.md` fixes the use of a second pair, EST,LEG,1415,44 with 41-42 (5 August 1581), before any image of it was opened. That pair has not been used or opened here;
  the frozen table waits for it.

## Files

`transcription.txt` (no. 43, settled), `doubts.tsv`, `copies/` (blind copies, arbiter), `SIGNES.md` (notation), `reference.txt` (decipherment, abbreviations written out),
`pairs_train.txt`, `build_table.py`, `key_whole.tsv`, `key_parts.tsv`, `keylib.py`, `measure.py`, `MEASURE.txt`, `compare.py`, `comparison.tsv`, `after_test.tsv`.
`python build_table.py` rebuilds the table (it rewrites the two key files with the same content); `python compare.py ../.. .` repeats the comparison; `measure.py` stops if `MEASURE.txt` exists.

Prepared with Claude agents, for Brice Dudout.
