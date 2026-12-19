# Medici 2324: a second reading with key 24

ASFi, Mediceo avanti il Principato LXXII doc. 216, read with Gabbrielli key 24 (Yale frame 58-28, doi:10.60600/YU/XKVOWE/LGEOEA, CC0).

| File | What it is |
|---|---|
| `key24.tsv` | The key. `source` says whether a value is on the sheet (`sheet_58_28`) or not (`context_inferred`). |
| `signs_recto.txt`, `signs_verso.txt` | My sign-by-sign reading. `?` marks a doubtful sign. |
| `decode.py`, `decoded.txt` | Turns signs into values. Run `python3 decode.py > decoded.txt`. |
| `reading.md` | Words, line by line, with a short summary (updated with the five corrections in `corrections.tsv` to match `decoded_corrected.txt`). |
| `comparison.md`, `compare.py` | Comparison with the first-pass key-guided reading (`../key_guided_decipherment.txt`), made after this reading was frozen. |
| `corrections.tsv` | Five corrections from that comparison (`V16`, `V17`, `V19`, `V21`, `V25`). The sign files (`signs_recto.txt`, `signs_verso.txt`) and `decoded.txt` are left as first recorded; `decoded_corrected.txt` and `reading.md` apply these five corrections. |
| `decoded_corrected.txt` | The decode with those corrections. Run `python3 decode.py --corrected > decoded_corrected.txt`. |
| `crop_check.tsv` | Results for seven doubtful spots checked on image crops. |

## Counts

- Initial decode (`decoded.txt`): 1,814 signs — 1,471 read without doubt and present in the key, 324 doubtful, 19 clear with no known value. Lines V06 and V09 are in clear.
- Corrected decode (`decoded_corrected.txt`): 1,817 signs — 1,472 read without doubt and present in the key, 326 doubtful, 19 clear with no known value.
- Key table (`key24.tsv`): 118 entries from Yale frame 58-28 (with plain `6 = dr` as on the sheet), one context-inferred syllable (`X2 = fi*` on R05 `dif-fi*-culta`), and nine unexpanded unknown signs (`X1`, `NU`, `BOXE`, `LOOP`, `LOOP2`, `K`, `H~`, `M~`, `L~`).

## Limits

- Made by Claude Opus 5.5 by eye from the 1272 x 1795 scan. `fauxnatty` personally checked seven specific doubtful spots on image crops (`crop_check.tsv`); `<X1>` in R02, `<NU>` in R07, and the rest of the 52-line reading have not been checked by a person.
- It is not a blind reading. It uses the same key sheet and the same line positions as the first pass, and the model had seen a few values and phrases from the first pass beforehand ("T = co", "facto si pigli", "Papa non"). It did not open the first pass's files in `../` before this reading was frozen.
- Sense helped choose between look-alike signs, so the good Italian is partly a product of the reading.
- No archive images are stored here.

## Credit

Malcolm McBratney's notes of 2 December 2026 name Gabbrielli key 24 as the probable key for MAP XLIII docs 10 and 12.
