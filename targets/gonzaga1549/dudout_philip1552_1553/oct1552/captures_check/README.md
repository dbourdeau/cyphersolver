# 6 Oct 1552, cc. 32r, 32v and 34r: sign-by-sign check on screenshots taken by hand (22 Dec 2026)

Brice Dudout opened the letter in the library's public viewer (Lodovico) and took these screenshots by hand. The check uses them and nothing else. They are not in the repository.

| screenshot (1794 x 943) | SHA-256 |
|---|---|
| c. 32r, upper part | 7456755b195f18374a1125112dc6f0682405825fab5cfe5929ebbc43e4a544c6 |
| c. 32r, lower part | 5cff6e5190dfbde191f98b0f90aff6c2473825c09d0f5cc266e35bee5929c285 |
| c. 32v, upper part | 311438a8dec6fb16025d8d40a8c0bb455d5aa5ed490e421820ac7fcc4f1f3bb4 |
| c. 32v, middle | ca3c9ae9bb8ac097e036437c6d8df3eb22eedac5dafcef6fee959b60e245834b |
| c. 32v, lower part | 1c50c996453acb879c692438d4cbf0634a9dd81c67b75151581d037f3944700e |
| c. 34r | 68c40dad7638f15fad28847c67c81ea9539ada4c31d2518a3ed9769a814ebdf2 |
| c. 32r, whole page (line count only) | 68ca6777fbbdf7b84aa2a2c54c382f4a78f60b34e6d06ae545afaf4d815fa793 |
| c. 32v, whole page (line count only) | 9e2bb26ae1468cf49d888f133f49837d59b515366ef8b6630e5832ab3cb78add |
| c. 34r, whole page (line count only) | f08c6a6dd0cd1f290a0a8f37d199ac7e841da1f710ff8b379160e0a0f9a337de |
| c. 34v, whole page (not in cipher) | 1a0555c615c66576dbd1f4d26f40d47a5af9bfbe2f29934c6d3444dd315cca4c |

## Coverage
All 36 cipher lines are on the enlarged screenshots: 9 on c. 32r, 16 on c. 32v, 11 on c. 34r. The screenshots of c. 32r do not overlap, nor do the upper and middle ones of c. 32v; counted on the whole pages, the lines between them (2 on c. 32r, 3 on c. 32v) are in clear. Folio numbers: "32" and "34" in pencil on cc. 32r and 34r; c. 32v is the back of 32r by the show-through. The clear sheet c. 33r-v was not checked: it is quoted from Andrew Beling's transcription.

## What was done
A fresh AI agent (Claude Opus 5.6) wrote down the 36 lines by shape from the images alone, without our sign file, reading or key (`blind_shapes.txt`, notes in French; hash and time in `FREEZE.txt`, our own record). `compare.py` aligned it with `../signs_reader1.txt` (`compare_output.txt`). The places that differ were looked at again at 6x, not blind.

## Result
- Same signs in the same order on all 36 lines, apart from two places (`corrections.tsv`). A02.2, first named `th`, is the key's own `o+` (ge). At F36.4 there is one omega half filled with ink, not a cancelled one and a good one.
- Counts, before and after: 768 signs, 15 cancelled, 5 sentence strokes; now 768 signs, 14 cancelled, 5 strokes.
- `../signs_reader1.txt` is left as frozen, and the score of record (0.898) was measured on it. On the corrected file `../signs_checked.txt` it does not change (run A alone goes from 0.816 to 0.810, because *ge* now counts and the clerk left out *nte*).

## Notes on shapes
- `v` (do) and `oo` (go) are close. The blind reader wrote `oo` with a doubt at A01.22, C14.23, F28.25 and F35.6. In three of them the second loop is deeper and pointed, as in `v`; C14.23 is not clear by shape, and do is taken from the sense (*entendido*).
- C11.21 (`-o`) has a curved bar, close to `v^` without its dot. The value fits (*castillo*).
- C16.7 (`l^`) has one clear dot; a second mark beside it is much paler.
- D19.2 has one dot below, not two. It is taken as cancelled, by the sense; that passage is not on the clear sheet.
- E20.6 (`4x`) looks like a figure 4.

## Limits
- All transcriptions are by the same AI model. They are not a human check.
- The blind passes name shapes only; they are not a second blind reading of the words. The status stays "decoded, not read".
- The second look and the corrections were made with the first reading in view.
