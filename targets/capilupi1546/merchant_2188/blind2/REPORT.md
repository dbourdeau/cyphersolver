# Capilupi 2188, cc. 44r–46v: blind second transcription and comparison

Worked 10 Dec 2026 by Jason Alan Merchant (Houston, TX) with Claude Opus 5.5 (Anthropic). No human palaeographer has checked it.

## How it was made

- Images: Biblioteca Estense IIIF, manifest `e801746d-f7c5-47e0-aa2d-5ab1c0ac30df` (image service IDs in `image_ids.txt`), viewed in a browser. The digits were read from crops at 0.68x to 0.8x of full size, and the doubtful spots were read again at 1x to 2.2x.
- Blind: the transcription (`transcription_blind2.txt`, written page by page) was written in full before any earlier transcription, decode or KEY-1555 was opened. The decoder was never run on it.
- 45r and 45v hold no digits. 47r is not part of the request.
- Only after that were the two existing transcriptions opened (Pass 1 = Gemini's first, Pass 2 = after Gemini's post-decode re-check) and compared cell by cell with difflib (`compare_vs_pass1.txt`, `compare_vs_pass2.txt`). The disputed cells were then looked at again on the image. That second look was **not** blind, and it is reported separately below.

## Agreement (blind copy, as first written)

| | cells | same | agreement |
|---|---|---|---|
| vs Pass 1 | 1394 | 1382 | 99.1% |
| vs Pass 2 | 1394 | 1378 | 98.9% |

Per page against Pass 2: 44r 275/279, 44v 756/766, **46r 199/199, 46v 148/149**. The vertical separator strokes fall in the same places on all 33 lines. The two lines where a stroke is off by one are off only because of a disputed cell next to it.

**The held-out pages (46r–46v) match.** 46r is identical digit for digit. 46v differs in one cell: a re-inked glyph in 46v_01 that both readers flag as doubtful (blind 3?, Pass 2 7?). So the frozen M = 0.821 on 46r+46v does not depend on anything this check disputes.

## The 15 disputed spots against Pass 2, after a second (non-blind) look at the image

**Blind copy wrong, Pass 2 right (3):**
1. 44r_02 `195[1]48176`: the blind copy had 2. The glyph is a minim, so 1.
2. 44r_06 `6292[5]8156`: the blind copy had an extra 5. There is one 5.
3. 44r_07 `|79218[5]130`: the blind copy had an extra 5. There is one S-shaped glyph and then one 5.

**Blind copy and Pass 1 right, Pass 2 wrong (4).** All four are among the changes Gemini made after decoding:
4. 44v_07 `0798[1]2793`: a thin minim with a dot, not 0.
5. 44v_13 `29|[1]6617`: a 1 in dark ink just after the light-brown separator. Pass 2 leaves it out.
6. 44v_14 `9398[1]4`: a minim, not 0.
7. 44v_15 `69018[1]1763`: a minim, not 0.

**Not settled by a second look (8):**
8. 44r_07 `58[11]6|` vs Pass 2 `5`: two short minims. Pass 1 also read 11?.
9. 44v_02 line end `508[1]2` vs Pass 2 `0?`.
10. 44v_04 `036[?]6163`: an overwritten glyph that looks like 6 and 9 together. The blind copy counted it as one cell, and Pass 2 as two (`69`).
11. 44v_06 `1741[7/9]8514`: a flat-topped stroke with a long tail.
12. 44v_14 `814[1?]56`: a heavy stroke with a dot or flag (Pass 1 8?, Pass 2 8?).
13. 44v_15 `516[3/7]939`: re-inked.
14. 44v_17 `250|[3/8][1]792`: after the separator comes a B-like glyph and then a dotted minim. Pass 2 has `8?|792` with no 1.
15. 46v_01 `4694[3/7]9839`: re-inked. Both readers flag it.

## What this means for the filing

- Three of Gemini's four after-the-decode digit changes are not supported by the image. Those are 44v_07, 44v_14 and 44v_15. The fourth, 44r_07, is unsettled, and the blind reading agrees with Pass 1 there. The maintainers already counted all four as holes, so this check backs that choice.
- The digits on 46r–46v, the only test of KEY-1555, are confirmed by an independent reading with one doubtful cell.

## Files for a re-run

- `transcription_blind2.txt` is the working copy, with notes in `{...}` next to their cells. **Don't feed it to `measure_1555.py`.** That parser turns `{...}` into a run break and reads one digit per whitespace token. On this file it gets 80 digits in 21 pieces. On the concatenated Pass 1/2 files it fails the same way.
- `transcription_blind2_clean.txt` has the same digits with no notes inside runs. Each note is on a `# note` line under its line, and those lines are skipped as comments.
- `transcription_blind2_tokens.txt` is the measure-ready form: one digit per token (`3?` stays one token), `|` kept, and `{...}` only where clear text breaks the run. Checked with the upstream `digits()` function: 1,393 digits in 10 runs, with 46r = 199 digits and 46v = 149 digits as separate runs. The digit stream is identical to the working copy.
