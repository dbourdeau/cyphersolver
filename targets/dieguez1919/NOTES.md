# dieguez1919 (Catalogue #13011)

Status: read. 32 of 39 cipher words (82.1%) in two telegrams: 11 of 11 in no. 1350 of 16 August 1919, and 21 of 28 in no. 4290 of 10 April 1917, added on 2 January 2027.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4652, an AI agent, 28 December 2026). All 56 letters on PDF p. 219 were compared: no difference.

## Identification
- **Catalogue ID:** 13011
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/78, PDF p. 219.
- **Date:** 16 August 1919 (No. 1350)
- **Correspondents:** General Manuel M. Diéguez (Chihuahua) → Jefe de Hacienda (Torreón, Coahuila).

## Cipher System
Reciprocal monoalphabetic letter substitution (involution / pair-swap) with word boundaries preserved. All 11 pairs attested in the 56 ciphertext letters are exact involutions:
`a↔g`, `c↔d`, `e↔y`, `f↔j`, `h↔o`, `i↔m`, `k↔u`, `l↔v`, `n↔s`, `p↔t`, `r↔x`.

## Verification
- `docs/_replay.py dieguez1919 --check`: 56/56 units exact (100.0%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Added on 2 January 2027 (issue #6124)

A telegram of two years earlier in the same key, from another sender: the head of the treasury office at Guadalajara to Carranza.

| Telegram | Signs | Cipher words | Sure | Open | Texts |
|---|---|---|---|---|---|
| 10 April 1917, no. 4290, C. Carranza, Jefe de Hacienda, Guadalajara, to Venustiano Carranza, XI/481.5/153, part 1, PDF p. 40 | 178 | 28 | 21 | 7 | [signs](transcription_153_1-p040.txt), [reading](reading_153_1-p040.md), [English](translation_153_1-p040.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_153_1.pdf#page=40) |

**153_1-p040.** 10 April 1917, no. 4290, C. Carranza, Jefe de Hacienda, Guadalajara, to Venustiano Carranza; XI/481.5/153, part 1, PDF p. 40. The director of the Military Workshops has thrown the treasury’s inspectors into the street; he asks that the authorities support his office. The same sheet has a “Traducción” in clear. Open: opuesto, vergonzosamente, apoyen, procedimientos, que, disposiciones, hacendarias.

**Two more letters.** The key of no. 1350 has 22 letters. With those alone the telegram gives 18 of 28 words. w = b is sure from *establecimiento*, *deber* and *burlen*, and the clear text on the sheet has these words. z = q stands once, in a spoilt word (*quv* for *que*), and follows from the pairs: it is probable. Both are in [key_added.tsv](key_added.tsv), so that the test in `control.py`, which uses key.tsv, stays as it was.

The telegram stands exactly at the bar of 75%: one more hole would make it "read in part".

The letters, the readings and the English are tox5tox5’s, made with an AI model ([issue #6124](https://github.com/dbourdeau/cyphersolver/issues/6124)). Here the key was applied again by program and every word was counted again (`verification/words_6124.tsv`). A word is *sure* only when every sign gives its letter with the key; a clear text of the time does not fill a hole here. No person has checked these texts. The sheet and its “Traducción” were not opened here.

## Transcription doubts
- none: the contributor marked no sign as doubtful. The sheet was not opened here, so no sign was checked against the image.

The slips are marked as holes in the reading:

| Telegram | Word | The key gives |
|---|---|---|
| 153_1-p040 | *opuesto* | ojuesto |
| 153_1-p040 | *vergonzosamente* | vergongosamente |
| 153_1-p040 | *apoyen* | apoyes |
| 153_1-p040 | *procedimientos* | progedimientos |
| 153_1-p040 | *que* | quv |
| 153_1-p040 | *disposiciones* | disposigiones |
| 153_1-p040 | *hacendarias* | hcaesdarsas |

## Remaining gaps
- opuesto, vergonzosamente, apoyen, procedimientos, que, disposiciones, hacendarias (153_1-p040) - blocker: no-key-material; the letters as copied do not give the word

## Escalation
- [x] siblings - the two telegrams known in this key are here; `seguin1917` is of the same kind, with other pairs
- [x] clear-pages - the “Traducción” stands on the sheet of 10 April 1917 (the contributor’s statement)
- [x] known-keys - the key is the one of this folder
- [ ] print - not searched for the telegram of 10 April 1917
- [x] key-rebuild - 24 of 26 letters in pairs, z = q probable
- [ ] retry - the seven words were not looked at again on the scan

## Credit
No. 1350: the catalogue entry and a first draft by Daniel Bourdeau; transcription, key and reading by Feng-Yi (Hamilton) Wang, with Gemini (PR #4652).

No. 4290: tox5tox5, [issue #6124](https://github.com/dbourdeau/cyphersolver/issues/6124), with Claude (Anthropic): transcription, readings and translations.
