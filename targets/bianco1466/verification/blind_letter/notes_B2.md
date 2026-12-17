# Blind transcription B2: notes (12 Dec 2026)

Method: each strip was viewed as three overlapping crops enlarged 4x (made with macOS `sips`; PIL is not available to `python3 -I`), and any doubtful sign was cropped again at 6x to 10x. Helper scripts: `crop.sh` and `halves.sh` in this folder. I deleted the enlarged images afterwards. Nothing outside this folder was opened. I did not try to decipher anything.

Total: 874 cipher tokens on 57 strips, not counting text inside `<clear>`. A token with an alternative (`x?|y`) counts as one.

## Descriptions and conventions I used

- `{div}`: tail with one dot above and one dot below, as NOTATION.md defines it. I write it as a separate token after the letter it hangs from, for example `e {div}`.
- `{dot-dash}`: tail with a single dot above, as NOTATION.md defines it. It is a separate token, for example `n {dot-dash}` or `m {dot-dash}`. I checked every apparent colon after a tail at high zoom.
- `{dot-below-dash}` (new): a tail running from a letter, with a single dot **below** it and none above. It is common (25 times), mostly after `a` and `x`. When there is also a dot directly above the letter's body, I write `a' {dot-below-dash}` or `x' {dot-below-dash}`. In these cases the upper dot sits over the body and the lower dot sits under the tail, so they are not aligned like a `{div}`. They could be a carelessly placed `{div}`.
- `{eq}` (new): two short horizontal strokes written just after a letter at the right of its body, like an equals sign; the upper stroke is often wavy. Seen after `x` and once after `t`. These strokes are not above the letter, so I did not write `=`.
- `{bar-stem}` (new): a short horizontal bar running into the left side of a short vertical stroke, like ⊣. It stands alone.
- `4`: a small closed loop (triangle) with a thin diagonal stroke descending through it to the lower left. The diagonal is often dashed and sometimes ends in a dot, which I ignored. It is always joined to a preceding body, which I write as a separate token: `r 4`, `c 4`, `e 4`, `m 4`, `p 4`, `x' 4`.
- `#`: a horizontal bar crossed by two slanted parallel strokes. Its bar always grows from a preceding letter body, which I write separately: `c #` (most often), `p #`, `t?|c #`, `c?|r #`.
- `+`: a crossing stroke on the tail after a letter (`a+`, `x+`, `n+`, `e+`, `c+`). The crossing is usually a long diagonal reaching below the line. After `c`/`t` bodies and in `e'+ {div}` / `e+ {div}` it is shorter and upright. `a'+`, `x'+`, `t'+` and `c"+` mean there are one or two dots above the joint or the tail as well.
- `p+`: a p (descender, small bowl or r-like head) whose head runs on into a long horizontal tail. `p_` means one long curved stroke crossing the descender, and `p__` means two crossing strokes.
- `{double-slash}` (new): two long parallel slanted strokes, like "ff" without crossbars (R12_3, V01_1).
- `{slash}` (new): a short slanted stroke standing just right of an `o` and not crossing it (R06_2, V05_1).
- `{t-with-small-a-above}` (new, V04_2): a t with a small "a"/caret-like sign written above it.
- `phi`: a horizontal double loop crossed by a long stroke (R01_2, V06_3). Both times it sits next to clear text, so it may be a clear-script abbreviation.
- `n'` includes n's whose dot is joined to a short stalk rising from the stem. These look a little like "h" (R03_1, R05_1, R05_2, R06_3). In R07_1 the stalk is hooked (`n~?|n'`).
- `n,,` means two separate dots below. I checked these at 10x.
- `m` versus `n i`: m is written for three joined minims. In R08_1 the third minim is clearly detached, so I wrote `n', i`.
- `c'` and `c',`: c with a long top arm. The "dot below" in `c',` often sits at the baseline under the arm rather than clearly below the line (R09_1, V03_2, V06_1).
- A heavy, ink-filled triangular body with a tail and `{div}` dots is written `a?|e` (R03_3, R04_3, R05_3, R12_1).

## Hard shapes and doubts

- **Lines run uphill.** Near the right end of some strips (R04_3, R11_3, V02_1, V05_1), marks above the letters may be cut off by the strip's top edge.
- **Strip boundary.** The last mark of R06_2 (`i?|r`) may be the first minim of an m that continues as the `n` at the start of R06_3.
- **Marks from neighbouring lines.** In R04_3 and V04_2 the bars above may belong to the line above; in V04_2 there are crossed strokes from a p descender in the line above. V06_1 shows the interlinear clear word "cose" (from V07_1) in its lower half; I ignored it.
- **Stamp.** R12_2 is crossed by a stamp: `e' {div}?|{dot-dash}`, because the lower dot may be stamp ink.
- **Blurred sign.** R12_1's first sign, `x+?`, is blurred by a crease.
- **End of R12_3.** It closes with `{double-slash}`, a small m-like squiggle (`m?|[illegible]`) and a long flourish, which I did not transcribe.
- **Other single doubts:**
  - R02_3: `p?|r 4` and `j?|i`, a raised stroke.
  - R04_2 `x~?|x"` and R12_2 `x^?|x"`: the mark above is two blobs joined by a stroke.
  - R09_1 `-?|.`: an oblong dot at the level of the c's arm.
  - R09_3 `4,?|4`: a large ink dot under the 4.
  - V02_1 `.?`: a dot between two `e=`.
  - V01_2 `n,?|n,,`.
  - V02_3: a faint smudge above the final `a`, probably show-through, so not written.
- **Clear text.**
  - R01_1 and R01_2 begin in clear script. The stroked p in "pte" is written plainly as "p".
  - V01_1 starts with clear "ad" (cut at the left edge).
  - V06_3 ends in clear text "Le quale".
  - V07_1-3 are entirely clear text.

## Token count per strip

R01_1 0, R01_2 3, R01_3 9, R02_1 21, R02_2 19, R02_3 16, R03_1 22, R03_2 20, R03_3 16, R04_1 21, R04_2 17, R04_3 14, R05_1 19, R05_2 19, R05_3 16, R06_1 18, R06_2 26, R06_3 14, R07_1 21, R07_2 17, R07_3 15, R08_1 18, R08_2 18, R08_3 11, R09_1 20, R09_2 22, R09_3 16, R10_1 22, R10_2 16, R10_3 15, R11_1 18, R11_2 17, R11_3 16, R12_1 17, R12_2 19, R12_3 10, V01_1 20, V01_2 21, V01_3 5, V02_1 23, V02_2 24, V02_3 7, V03_1 17, V03_2 21, V03_3 8, V04_1 20, V04_2 19, V04_3 9, V05_1 21, V05_2 18, V05_3 8, V06_1 17, V06_2 16, V06_3 2, V07_1 0, V07_2 0, V07_3 0. Total 874.

The commonest tokens are `{div}` 45, `a` 44, `n'` 40, `i` 34, `a^` 29, `n` 28, `{dot-dash}` 28, `{dot-below-dash}` 25 and `x+` 24.
