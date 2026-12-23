# limantour1900: three numerical keys from the Limantour papers, 1900

**Two telegrams, 15106 and 15125, are decoded, not read: the test set for them failed.** Almost everything else here was deciphered at the time, on the sheets or on slips filed next to them. What the folder adds is the three keys.

CEHM-Carso, Mexico City, Fondo CDLIV (Colección José Y. Limantour), second series.

[Transcription](transcription.txt) · [period decipherments](period_clear.txt) · keys: [Zúñiga](key_zuniga.tsv), [Pineda](key_pineda.tsv), [García](key_garcia.tsv) · raw output and readings in [texts/](texts/) · [checks](verification/README.md)

| Key | Telegrams | Design | Frozen entries |
|---|---|---|---|
| Zúñiga | Y. G. Zúñiga, Chilapa (Guerrero), to Vicente Luengas at the Finance Ministry, 1900.2.15105-15127, and to Limantour, 1900.10.18087; January to July 1900 | syllables in alphabetical order, about 7 to 345; words 353 to 654 | 269, of which 85 seen once |
| Pineda | Limantour and General Luis E. Torres, Torín (Sonora), 1900.4.15984-15995; October to December 1900. The sheet 15984 names it "Clave Pineda" | syllables in alphabetical order; a few words from 405 | 70 |
| García | Genaro G. García, Zacatecas, and Limantour, 1900.4.15709 and 1900.8.17420; 25 and 28 July 1900 | one letter per two-figure number, several numbers per letter | 38 |

Zúñiga and Pineda have the same design and 35 numbers in common. None of the 35 has the same value: they are two tables.

## What is new
- The three keys. We found none of them in this repository or elsewhere.
- **15106** (12 March 1900): Zúñiga has caught the threads of the Oxtutla crime, against the State Government's account. No period clear on file.
- **15125** (25 June 1900): the Governor of Guerrero tries to stop his festivities for the re-election of Porfirio Díaz and takes the band. No period clear on file.
- **15127**, page 2: one sentence that the typed decipherment 15128 leaves out.

15106 is underlined and crossed in pencil group by group, and pencil strokes on 15125 cut 21.81.20 again as 218-120. Somebody worked on both at the time. We have not found that decipherment.

`python3 scripts/count_words.py` counts the words of these three passages: 119 clean, 21 not sure, 7 not read, of 147 (0.810). By passage: 39 of 53, 64 of 76, 16 of 18. Clean means that the frozen key gives the word as it stands.

## Tests
See [verification/README.md](verification/README.md). In short:
- García key, made from 17420, on 15709: 56 of 57 covered groups right (0.982); best of 2,000 shuffled keys 0.474. **Pass.**
- Zúñiga and Pineda keys, one telegram left out at a time: 2,040 of 2,209 (0.923) and 88 of 95 (0.926); best shuffled 0.021 and 0.105.
- Letter-triple score on telegrams held out, to beat all 2,000 shuffled keys: 15989 **pass**; 15106 (3 above), 15125 (1 above) and 15993 (178 above) **fail**. Not repeated.
- 15989 and 15993 do have a period clear (15990 and 15994). We opened them after the test. All the groups that the frozen key covers agree with them.

## Values added after the test
`key_*.tsv` marks them; the frozen keys are in `verification/frozen/final/`. Pineda: 17 values from 15990 and 15994. Zúñiga: 7 from the context (273 tre, 329 ando, 231 pla, 63 cha, 218 or, 94 ep, 278 ua). They are not counted as clean.

## Limits
- The keys were aligned by script and then corrected by hand (`FIX` and `DROP` in `verification/frozen/outils/cles.py`). The scores with one telegram left out were made after that, so they are not blind.
- Numbers such as 9, 14 or 16 also stand for themselves in the telegrams. In 15125 the key gives *ac* for 9 and *ag* for 14; the sense wants the figures.
- The senders make slips: *verga* for *venga*, *batallor* for *batallón*, *arreguéme* for *arrégleme*. They are left in the transcription and marked { } in the readings.
- 15106: a word after "Al" is under the CEHM watermark. The end, *se li fo · me*, is not read.
- 15115, 15119, 15123 and 15126-15127: some groups have no value. `scripts/decode.py` prints them as [n].
- 1910.23.306, a draft to "Pineda" in New York, uses five-figure groups. The Pineda key does not apply.
- No person has checked the transcription or the readings. All readers are the same model.

## Prior work
Checked on 23 December 2026.
- This repository: 15119 and 15123 are catalogue entry 1458, listed there with their pencil glosses and no key table. The other telegrams are not in `targets/` or in the catalogue. Pull requests and issues: nothing on Luengas, the Clave Pineda, Torres or García.
- DECODE, public search: no record for Limantour, Luengas, Chilapa, Zacatecas or the shelfmarks. Narváez 2015: nothing.
- Web searches with the rare names (Oxtutla, Copalillo, Courmont, Dupin): inconclusive. Works on Guerrero under Porfirio Díaz exist that we could not read.
- **Not checked:** Narváez's book of 2019, Historia Mexicana 75/2, HCPortal, Cryptiana page by page.

No claim of priority. The CEHM records of the glossed telegrams give the period clear as "posible significado".

## Images
CEHM's public viewer, no login. The scans are linked in `profile.json`, not copied.
