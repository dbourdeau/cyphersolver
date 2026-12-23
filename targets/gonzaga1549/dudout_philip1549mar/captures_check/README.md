# 18 Mar 1549, c. 15r: sign-by-sign check on screenshots taken by hand (22 Dec 2026)

Brice Dudout opened the letter in the library's public viewer (Lodovico) and took three screenshots by hand: c. 15r, cc. 15v-16r, cc. 16v-17r. This check uses those three files and nothing else. They are not in the repository.

| screenshot | size | SHA-256 |
|---|---|---|
| c. 15r | 942 x 943 | 6ef52c594f68cad3ef8f61e1a0a0fc9238898cc22e85611150fd7858ad65f37e |
| cc. 15v-16r | 1794 x 943 | c38264e58f9f86a67109722fa228defbd2a199de8360a8d842e1697bdad78fab |
| cc. 16v-17r | 1794 x 943 | ff8de168ef36f7c9f95e0e376410da78498ef633574315bd2c51cd15c4099f15 |

## What was done
1. An AI agent (Claude Opus 5.6) wrote down the 12 cipher lines by shape, with its own names and no values, before opening our sign file, the reading or the key (`blind_shapes.txt`, header in French; hash and time in `FREEZE.txt`, our own record).
2. `compare.py` then aligned it with `../A_signs_reader1.txt` (`compare_output.txt`).
3. The places where the two differ were looked at again at 12x, this time with the first reading in view.
4. The slip c. 17r was compared with `../A_clear_c17r.txt`, also not blind.

## Result
- Same length on every line: 241 signs and 2 sentence strokes. The "243 signs" given before counted the strokes. 74 sign types, 69 with a row in the key and 5 without (before: "70 types", which counted the stroke).
- No sign added, missing or replaced. No sign is illegible on the screenshot.
- The blind reader gave one name to three pairs of look-alikes, at 8 places: `os` taken as `as` (A04.15, A05.11, A07.17, A08.12), `gp` as `8p` (A05.13, A12.5), `6+` as `b+` (A08.4, A11.19). At 12x each differs as the first reader has it: closed round letter against open a; wide open lower loop against a small closed one; curved top against a straight stem. That second look was not blind.
- It also wrote `n-o` as two signs (A05.8, A06.1); a matter of division.
- Three doubts of the blind reader: A04.13 (`v`, with an extra hook at the start), A04.18 (`c`, blot at the end of the stroke), and A02.7 (`o^`, a square filled with ink, unlike the open rings at A05.20 and A10.11). The first reading fits the slip at all three.

## Corrections to the first description
- A04.12 `J:` has **one** dot on c. 15r, not two. The name is WAINUT's and the value tra fits (*contra*), so the sign file is unchanged; in the key's own notation the name would be `J^`. If the sign is given no value, the score is 0.921 instead of 0.928.
- A08.10 `pl+` is a round letter with a back-leaning stem and a bar across it, like a barred delta. It is not p-like, and no correction by the clerk shows at this size.
- A12.11 is clearly `n`: *co-a-pañia* is the clerk's slip, not a misreading.
- c. 15v dates the letter "De Serprug án Alemania à xviij de Março M.D.xl.ix". The date is confirmed. Serprug is probably Saarbrücken (our suggestion).
- c. 17r: no difference found.

## Limits
- Both transcriptions are by the same AI model. They are not a human check.
- The blind pass names shapes only; it is not a second blind reading of the words. The status stays "decoded, not read".
- The letters of 6 Oct 1552 and 14 Mar 1553 were checked the same way later that day: `../../dudout_philip1552_1553/oct1552/captures_check/` and `mar1553/captures_check/`.
