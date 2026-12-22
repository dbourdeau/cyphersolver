# Philip to Ferrante Gonzaga, 18 March 1549, c. 15r (catalogue 1561): sign transcription and held-out test on the clear slip

Status: decoded, not read (Brice Dudout with Claude Opus 5.6, 22 Dec 2026). The text is known from the clear slip of the time, so this is a transcription and a key test, not a break.

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera F, Felipe II, sfasc. I, cc. 15-17. Cipher: 12 lines on c. 15r. Clear slip: c. 17r. Images CC BY-NC-SA; none is copied here.

## Result
- Key: `../wainut/key.tsv`, unchanged (SHA-256 1c25fd16...). This letter was not used to build it.
- One measure against c. 17r: **0.928** of 432 letters (1 - edit distance / length). Best of 2,000 keys with permuted values: 0.259, median 0.178. The bar was fixed before the transcription: at least 0.85, and 0.30 above the best control. Pass.
- 241 signs and 2 sentence strokes; 74 sign types, 69 with a row in the key and 5 without (names below). `A_result.json` counts the strokes: 243, and 70 types with a value.
- Checked sign by sign on 22 Dec 2026 on screenshots taken by hand by Brice Dudout: no sign added, missing or replaced; the blind pass did not separate three pairs of look-alikes at 8 places. See `captures_check/`.
- 101 words, 93 of them from key values alone (`18mar1549_reading.txt`); 8 are marked: they hold a sign without a row, a value against the key, or a clerk's slip. The 93 are not called sure: there is no second blind reading of the cipher. The word division was checked on the slip after the measure.

## What the slip gives for the key (proposed, `../wainut/key.tsv` not edited)
| sign | value | place | remark |
|---|---|---|---|
| `uo` (u, long dash, o) | t | A04 Dorgut | also t in the 1866 Simancas reconstruction as used in K4 |
| `qp` (barred q, p-hook) | z | A04 arraez | the barred q is z in K4 |
| `yN` (y, crossed loop below) | ñ | A03 señor, A11 españoles, A12 compañia | three places |
| `tac` | Principe | A06 | the slip has "Prin" and a flourish; K4 gives "[pri]ncipe" |
| `pl+` (like a barred delta) | ple | A08 plegue | one place |
| `bu` (b, two dots below) | cancelled here | A03 | the key has ua (Genoua); the slip has "vereys", so here the dots cancel |

At A12 the cipher has 8p n L^ (co-a-pa) for "compa-": n where a sign for n or m is expected, a slip of the clerk (the n is clear on c. 15r). The cipher writes "sobre lo de la", the slip "sobre dela".

## Limits
- One reading of the cipher, by an AI model; the later blind pass (`captures_check/`) is by the same model and names shapes only. It had seen the NOTES, which name three words of the slip (Su Magestad, Ambaxador Figueroa, Prin...); it opened c. 17r only after the hash.
- The slip was transcribed by a separate AI agent that saw only c. 17r-17v. It was compared again, not blind, with the screenshot. No person has checked either transcription.
- The first transcription was made from image tiles fetched by our agent; the check of `captures_check/` used only the screenshots.
- The hashes and times in `A_FREEZE.txt` are our own record, not an outside timestamp.
- The other letters named in `PROTOCOL.md` (6 Oct 1552, 14 Mar 1553) are not in this folder; they were transcribed later the same day, see `../dudout_philip1552_1553/`.

## Replay
    cp ../wainut/key.tsv key_wainut_frozen.tsv
    python3 -B measure.py
