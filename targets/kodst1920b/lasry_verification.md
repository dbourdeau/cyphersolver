# Verification of George Lasry's readings: kodst1920b (30 December 2026)

Message: catalogue 6735, Warsaw to Vienna, 8 January 1920, No. 434/II (ww1ciphers m/2145).

Checked with: our transcription `texts/6735_sheet.txt` (his 83 groups agree with ours group for group), the sheet
digit map `1386954072` (`sheet_keys.tsv`), `key.tsv` (identical to `targets/kodst1920/key.tsv`) and, for new values,
every other place of the same frame unit in the 212 telegrams of `targets/kodst1920` and the 113 of this target.
`research/kodst1920_key_proposals_2026-12/new_key_rows.tsv` holds none of these units.

| | units | words (replay.py count) |
|---|---|---|
| ours before | 54 code groups with values | 17 / 51 (0.333) |
| his claim | 72 of 82 code groups | - |
| verified | 20 of his 23 further units: 5 key (grade-C values in key.tsv), 15 consistency | 29 / 45 (0.644) |
| plausible, not counted | 3 (4280 publik, 6586 polow, 2017 świat: one occurrence each) | |
| rejected | 0 | |

Word count fell from 51 to 45 because joined units now make whole words (e.g. `[...] [...] [...]nic[...]` became
`[...]go wydawnictwa`). The verified values are applied to 6735 only, through the overlay in `replay.py`;
`docs/_replay.py kodst1920b --check` reproduces with every difference marked. fraction_read 0.533 -> 0.535.
