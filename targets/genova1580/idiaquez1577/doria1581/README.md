# doria1581: Juan Andrea Doria to Juan de Zúñiga, 1 August 1581, a cipher letter and its decipherment of the time

Part of `targets/genova1580`, the entry for the cipher Cp.30 (moved there from `targets/idiaquez1577/doria1581` on 31 December 2026; one path in `compare.py` was changed for it). This folder is not a new key: it checks the published table on a pair and adds code words.

Status: already read at the time (the decipherment is in the same legajo). Key state: known (Cp.30).
Both tests fixed in advance were **missed**: on the last 12 lines of this letter, agreement 0.834 for a threshold of 0.85 (best of 200 shuffled tables: 0.303);
on a second letter, of 5 August 1581, 0.749 (0.315).

## The documents

Archivo General de Simancas, Estado, legajo 1415:

| No. | What | PARES |
|---|---|---|
| 43 | the letter: two lines in clear, then 38 lines of cipher (763 signs); on the back, a note that it was deciphered. One of the 30 letters of catalogue 745 | [6688267](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/6688267) |
| 38 | "Descifrada de copia de carta de Juan Andrea Doria al Comendador mayor de Castilla, a primero de Agosto 1581" | [3644268](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3644268), item "38-39" |
| 39 | a second exemplar of the cipher, in the same PARES item | same |

| 44 | the second letter: Doria to Philip II, Torriglia, 5 August 1581, duplicate; clear lines, then cipher. Used here: the first 40 cipher lines (876 signs) | [6688306](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/6688306) |
| 41 | its decipherment of the time; used here: pages 1-5 (no. 42, in the same item, is another exemplar of the cipher and was not used) | [3644279](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3644279) |

Seen: the 4 images of no. 43 and 7 of the 8 images of nos. 38-39. The missing one is the sixth, the second page of no. 39. No image is republished here.
Origen de los datos: Ministerio de Cultura.

## What the letter says

Doria has two letters of the King. He asks for news of Luchali (Uluj Ali) and of where he went after he was seen from Malta. The season is late, so the 20 galleys
that the King wants with the tercio of Don Hernando de Toledo could come at once, for the Empress's voyage; more than 20 would be better.
The King wants the Turk to believe that the truce made by Juan Marliani in Constantinople will be kept. Doria will be back in Genoa in 10 or 12 days.

## Prior work

The cipher is Philip II's Cp.30, known from J. P. Devos and S. Tomokiyo (Cryptiana). In this repository: `perez1578`, `idiaquez1577` and `genova1580`
(Brice Dudout), `idiaquez1577/sfondrato1581` and issue #5492 (Carlos Ortega, coforfe), `idiaquez1577/doria1577` (Brice Dudout, with WAINUT's work on 1410,115),
`genova1580/mendoza1581` (Andrew Aymeloglu), `farnese1580`. We found no transcription or reading of nos. 38, 39, 41, 42, 43 or 44 in the repository.
We did not search printed editions for these letters.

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
lines (`compare.py`). With the tables as they stood after the merge of 31 December 2026, which have more word signs, the same script gives 0.874 (23 signs without value) and 0.879. Known limit of these figures: the decipherment leaves out a passage that is in the cipher (below).

## The second letter

`AMENDMENT-1.md`, hashed before any image of it was opened, fixed the use of a second pair: the table of the first letter, unchanged, on the first 40 cipher lines of no. 44.
Copies as for the first letter: two blind copies (805 signs the same, 74 places to settle, doubts included), a blind arbiter, two copies of the decipherment. One run (`MEASURE2.txt`):

| | |
|---|---|
| signs | 876, of which 795 with a value |
| agreement in characters | **0.7486** (criterion: 0.85) |
| best of 200 shuffled tables | 0.3148 (margin 0.434) |
| strict / wide count | 0.7445 / 0.7522 |

Missed again. The output is running Spanish that follows the decipherment, but 81 signs have no value, because 26 lines of one letter do not show them: `145*` *Vuestra Magestad* alone
13 times, the base `29` (*z*) 8 times, and about thirty word signs. A table drawn from one short letter does not hold enough of this cipher. As a description, after the test, the **published** tables give 0.916 on the
same lines, with 19 signs without value (`compare2.py`); with the tables after the merge 0.924, with 18.

## Our table against the published ones

`comparison.tsv`: 45 base signs (one of them the syllable group `{yim}`), 5 vowel marks, 7 marks above and 41 word signs from the training lines.

- **Same**: every vowel mark, every mark above, and every base but one. That one, `5`, is a doubt of shape: the copyists wrote 5 for a long s (*se*, *sol*) and for an l (*lu*).
- **Word signs not found in the published tables**, training lines: `46` allí, `90` cargo, `46*` quanto, `139*` vitualla, `150+*` ilustrísima, `{col}` emperatriz, `{da}` comodidad,
  `{fol}` España, `{tim}` número, `{zal}` inconveniente; `65+` avisa- is a form of the published `65` aviso. `45` allá is not in a table, but `doria1577/key.tsv` cites it in its notes.
- `127*` turco and `{ja}` (there `{Ja}`) Constantinopla stood already in `genova1580/mendoza1581/key-additions.tsv` (Andrew Aymeloglu, 31 December 2026), merged after this comparison was first made. The two letters here confirm them.
- **Reserved lines, set down after the test** (`after_test.tsv`, one place each, not tested): `127*` turco, `85*` seguridad, `68_` reynos (published: `68*` reyno), `{ja}` Constantinopla, `{rol}` Génova.
- **Published with two values**: `{ja}`, *Constantinopla* in `mendoza1581` and *duque* in two other tables; but `Ta` *duque* is also published, and capital J and T are close in these hands. Open.
- **Open**: `1@`, once, where the decipherment has *ti* (*entienda*).

**From the second letter**, set down after the second test, not tested (`after_test_44.tsv`, `comparison_44.tsv`): 21 of its word signs have the published value. `{jom}` merced (twice) is probably the `som` *merced* of `farnese1580`: j and long s are close. Not found published: `{pim}` muestra,
`{rum}` necessario, `{lal}` fauor; and again `127*` turco and `{ja}` Constantinopla (both in `mendoza1581`), which now stand in both letters. `{tim}` número, copied so in the first letter, was copied `{cim}` here: c and t are close.
`45` *allá* and `46` *allí* return here, *allí* twice where the decipherment has it; at 44p1-L03 the sign is `45`, where the decipherment has *aquí*. Different from the published value: `{cul}`, here *empressa*
(published: *ysla*, for the hand of 1577; `mendoza1582/key-additions.tsv` has *empresa* too, from Mendoza's no. 18, which spells the word), and `73*`, here *Berberia* (published: *Roma*); one place each, open. `24*` is open.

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
- Second letter: the copyists were told at the start how to write 6/b and `+`/`|`, which the first two had not been. The agent who ran the test had seen the three cipher pages, for their layout, before the copies.
  The end of the reference was chosen by best agreement, in the same way for the table and for each control, as the amendment says.
- The two copies of each decipherment differ at 23 places (first letter) and 12 (second), mostly in how an abbreviation or an accent is written. Real doubts: *certa/cerca*, *Emperatriz/Imperatriz*, *V.S.I./V.S.*, *Borja/Borsa*, *empleadas/empleada*.

## Files

`transcription.txt` (no. 43, settled), `doubts.tsv`, `copies/` (blind copies, arbiter), `SIGNES.md` (notation), `reference.txt` (decipherment, abbreviations written out),
`pairs_train.txt`, `build_table.py`, `key_whole.tsv`, `key_parts.tsv`, `keylib.py`, `measure.py`, `MEASURE.txt`, `compare.py`, `comparison.tsv`, `after_test.tsv`.
Second letter: `transcription_44.txt`, `doubts_44.tsv`, `reference_41.txt`, `measure2.py`, `MEASURE2.txt`, `compare2.py`, `comparison_44.tsv`, `after_test_44.tsv`.
`python build_table.py` rebuilds the table (it rewrites the two key files with the same content); `python compare.py ../.. .` repeats the comparison; `measure.py` and `measure2.py` stop if their result file exists.

Prepared with Claude agents, for Brice Dudout.
