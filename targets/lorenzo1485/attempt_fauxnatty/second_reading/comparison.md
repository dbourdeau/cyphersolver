# Comparison with Codex's key 24 reading

Compared on 19 December 2026, after this second reading was frozen. The other reading is the first-pass Codex `../key_guided_decipherment.txt`. The first-version sign and decode files here (`signs_recto.txt`, `signs_verso.txt`, `decoded.txt`) have not been changed. Corrections found here are in `corrections.tsv` and applied in `decoded_corrected.txt` and `reading.md`.

## Agreement

Run `python3 compare.py ../key_guided_decipherment.txt`. It covers the 49 lines with cipher text in both files.

| Codex's letters | Also in mine, same place | If lines are paired wrongly (200 trials) |
|---|---|---|
| 561 it calls settled | 94% | average 31%, highest 41% |
| all 2,516 | 68% | average 27%, highest 33% |

This is agreement between two AI readings of the same scan with the same key sheet. It is not a blind test and not a human check. My doubtful letters count as matches here.

## Key table

118 sheet entries in `key24.tsv`, 120 in `../key_gabbrielli24.tsv`. Both have `co` (the old "T" sign) on the sheet, so it is not an inferred value. The real difference is plain `6`: the sheet gives `dr`, whereas `../key_gabbrielli24.tsv` has `de` (affecting 19 tokens across 14 lines of `../key_guided_decipherment.txt` as well as `../frozen_shape_map.tsv`). Codex's frozen files are left untouched to preserve their SHA-256 checksums and deterministic replay. The remaining count difference is how shared signs (u/v, z/za, the two `ca` signs) are counted.

## Where the readings differ, checked on the image

| Line | Mine | Codex | Result |
|---|---|---|---|
| R06, V12 to V13, V22 | di Serzana | ci e r zi na, or parts of it | Mine. The sign is 12 with a hook (`se`), then r, then `za`, `na`. |
| V13 | loro alla scoperta | deroale ascoperta | Mine. |
| V15 | et alle conditio[n]i | e tale e con | Mine. |
| R08 | hauuto (havuto) | ha i i | Mine. |
| V16 | altri non | altri non in | Codex. I missed two signs. |
| V19 | questo a mi o | questo anno | Codex. |
| V21 | si fa a i | si facci | Codex. |
| V25 | che [?] | che ci sono | Codex, probably. |
| V23, start | [?] o che ca ti | de che io | Open. |
| V02 | unknown square sign | Signoria Vostra, doubtful | Open. |
| R07, V04, V19 | unknown joined N and U | gr, doubtful | Open. It does not match the sheet's M. |

## What the two together add

- V16 to V17: "è perche altri non in[te?]nda questa pratica". Codex supplied "in". The first sign of V17 may be `te`, which would make "intenda", but it is too faint to settle.
- V21 to V22: "che si **facci**, non si facen[do] mentione di Serzana".

## Crop check

Seven doubtful spots were checked on image crops on 19 December 2026. `fauxnatty` personally checked those seven crops and confirmed the outcomes recorded in `crop_check.tsv`. In short: `X1` (R03, R08, R11, V20) and `NU` (V04 twice, V19) are each one repeated sign, the square E of V02 is not Re Ferrando, "Serzana" (`12` with raised hook = `se`) holds in R06 and V22, V17's initial sign remains too faint to settle (`in[te?]nda`), and the V02 and V10 loops are two different signs. `<X1>` in R02 and `<NU>` in R07 were not on the crop sheet and rest on the model reading alone; the rest of the 52-line reading has not been checked by a person.

R06 "[?]iga" stays unread. "Fatiga" would need `fa`, a 9 with a long tail and nothing above it, and then `ti` or `t`, which have a tall or long curling stroke. The page has a blot with a round mark above it and no tail, then a small zigzag.

## Still open

- The unknown word sign in R02, R03, R08, R11 and V20. The sheet does not have it. "Pace", "lega" and "tregua" fit the sense, but none is adopted.
- The worn lines R13 to R15, R22 to R26 and V23 to V26.
- Who wrote the letter, who the Duke is, and the date.
- No full check of either reading by a person.

## Credit

Malcolm McBratney's notes of 2 December 2026 name Gabbrielli key 24 as the probable key for MAP XLIII docs 10 and 12.
