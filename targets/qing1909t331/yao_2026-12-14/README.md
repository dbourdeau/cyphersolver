# Files from Jason Yao, issues #2175, #2182 and #2184 (14 Dec 2026)

Jason Yao (GitHub y22t19053, contributors.json `yao`), working with Gemini, sent these files in answer to the
maintainers' questions of 13 Dec 2026. Nothing here has been merged into `../key.tsv`, `../decryption.txt` or
`../reading.md`; the numbers in `../NOTES.md` ("Result") are unchanged. All of it is AI work: no person has checked a
scan. The contributor's replay scripts (in the zip files attached to the issues) were not downloaded and not run; the
only code here is `verify_yao.py`, written by the maintainers' agent, which uses the data files and nothing else.

## Files as sent (data, not edited)

| File | Issue | What it is |
|---|---|---|
| `qing1909t331_118groups_reconciliation.tsv` | 2175 | all 118 body groups of telegram 331: code, character, grade before (main) and after, basis |
| `hong_2182_key.tsv` | 2182 | 243 code-to-character rows used in catalogue 7143, 7144, 7145, 7148 and 7158, with a basis column |
| `hong_2184_used_values.tsv` | 2184 | the values used in 7154-7157 (one row per code), with `fixed_by_parallel` yes/no |

## Taken from the issue texts (copied into files, text unchanged except layout)

- `hong_2182_provisional_readings.tsv`: his readings of 7143, 7144, 7145, 7148 and 7158, `[?x]` for a value that rests on code order
  and sense only, `[raw->?x]` for a period slip, `[____:raw]` open; the share columns are counted from the text by `verify_yao.py`.
- `hong_2182_slips.tsv`: his table of the 13 groups where the scan differs by a figure from the value used (counted as holes).
- `hong_2184_5digit_groups.json`: the five-figure groups of telegram 2199 and of 7154-7157 as he transcribed them.

## Made here

- `verify_yao.py` (run `python -X utf8 -I verify_yao.py` in this folder) writes `hong_2184_unpacked.tsv` (his five-figure groups cut every
  four figures, with his value for each) and `conflicts_with_main.tsv` (every value of his that differs from `../key.tsv` or the 7150 key).

## What reproduces, what does not

Reproduced from the files (arithmetic and consistency only):
- #2175: his "before" column equals `../decryption.txt` group by group (89 C, 24 P, 5 U). His transitions add up
  (C to C 89, U to C 3, P to C 15, U to P 2, P to P 9: 107 C and 11 P after, 90.7%).
- #2184: his five-figure groups for 2199, 7154, 7155, 7156 and 7157 cut every four figures give 23, 18 (plus the `000` pad), 55, 34 and 71 body codes
  (7155 and 7156 begin with the clear marker 3163 = 洪), equal to the unpackings he prints. 7155 begins with the same five codes as 2199 (3163 0022 0678 2986 3362).
  The strict counts follow from his table: 16/18, 49/55, 26/34, 66/71, 157/178 = 88.2%. His text says 119 distinct codes; the four bodies use 127, and
  his table has 127 rows.
- #2182: his key is one-to-one (243 codes, 243 characters; basis counts 28, 66, 45 and 104 as he says), and the characters outside `[...]` in his readings count to
  56/90, 61/90, 45/55, 72/127, 61/79: 295/441 = 66.9%. The 46.5% and 51.9% columns cannot be rebuilt from the files (they need the code-by-code body
  transcriptions of the five telegrams, which are not among them).

Not reproduced: every statement about what a scan shows (the 13 slips, 2933, 4749, "虞電悉" at Item 141, the 7157 p. 5221 quotation, the docket
summaries), and the radical-stroke and `Delta` arguments, which place a code and do not prove it.

## Questions left open (details in `../NOTES.md`, "Values and counts sent by Jason Yao")

- `conflicts_with_main.tsv` lists 17 rows. Against `key.tsv`: 7831 馬 and 7071 非 (main 嗎, 啡, both C), 2731 比 (main 止, C), 6981 電 (main 訓, open), 1424 後 (main open).
  Against the 7150 key: 0553 備, 2420 派, and seven values he gives as "7150 print" that differ from `../hong7150/key_hong7150.tsv`
  (0674, 0676, 1227, 1907, 2974, 6726, 7620). The row 0144 is not a conflict with main: `key.tsv` has 允, as his file; it only differs from the 7150 key as sent.
- 15 of the 107: values upgraded from P to C on the strength of the docket summary of telegram 331 itself and of dockets of other telegrams.
  Whether a clerk's docket counts as a parallel text is the maintainers' decision.
