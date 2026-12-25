# SALAMBO Radiogram 483 (Cat. #6905) — Notes

Status: `decoded, not read` (first-ever recovery of SALAMBO Key 44, `width=25`, `25x20 = 500` cells; non-circular 5,000-trial Russian bigram control `obs=0.53407` vs `null=0.35338 +/- 0.02203`, `z=+8.20`, `0/5000`).

## Cipher & Key Recovery

- **Indicator:** Spoken preamble `tschetyre piat nul` (omitting one `tschetyre`) and closing numeric indicator `44500` -> Key 44, declared length **500 letters**.
- **Duplicate-group cleaning:** The handwritten Toruń intercept on PDF p. 40 contains 103 groups, including three unmistakable radio-operator stutter repeats: `kxkin` (line 15, repeating line 14's closing `kxkin`) and `vaurk catca` (end of line 19 / start of line 20, repeating `vaurk catca` immediately before it). Removing those three 5-letter stutters leaves **exactly 500 letters** (`25 x 20`).
- **Width sweep:** Simulated annealing with a Russian Latin-transliteration 4-gram model across `W=15..32` produced a sharp unique peak at `W=25` (`500 = 25 x 20` exact rectangle).
- **Column alignment:** Two long column chains (`[9, 15, 11, 0, 8, 7, 14, 18, 10, 1, 23, 19, 20, 16, 24]` and `[2, 6, 3, 21, 17, 4]`) and the row-wrap boundary `24 -> 12 -> 13` (`germa|ni`, `skai|a`, `stop ve|ss`, `te|le`) lock independently onto Russian diplomatic vocabulary.
- **Validation:** `control.py` evaluates 5,000 random 25-column permutations with a general, non-target-specific Russian Latin-transliteration bigram table: `obs=0.53407`, `null=0.35338 +/- 0.02203`, `z=+8.20`, `0/5000` ties.

## Transcription doubts

- Line 12 ends with a 6-letter group `viiati` and line 13 ends with a 4-letter group `mooi` (`6 + 4 = 10` letters, preserving the exact 500-letter length and aligning all blocks before and after lines 12-13).
- Cursive `c`/`e`, `u`/`n`, `k`/`h`, and radio-operator Morse slips (`p`/`f` in `oopxv` -> `[f]rancuzskai`, `o`/`a` in `komportii`, `g m` for `n` in `otnositel[n]o`) introduce ~10-15% local letter noise typical of Toruń WBH intercepts.

## Remaining gaps

- While width `W=25` and the two long column chains are overwhelmingly established (`z=+8.20`, `0/5,000`), four single-column seams (`blocks 5, 12, 13, 22`) remain provisional and prevent a continuous 95%+ Russian reading from this single witness alone.
- Cross-validating Key 44 against a second Key 44 dispatch (such as indicator `44228` in `I.301.8.660/5` p. 128) will freeze all 25 column positions and unlock a full reading.

## Escalation

- [ ] Cross-validate SALAMBO Key 44 (`W=25`) on a second Key 44 intercept (e.g. `44228`) to freeze the provisional seams around wire blocks `5, 12, 13, 22` and promote from `decoded, not read` to `read in part` / `read`.
