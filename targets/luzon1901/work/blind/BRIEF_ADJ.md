# Adjudication brief: settle two blind transcriptions on the image (no deciphering)

Two people copied the same notebook page (word list in a stroke script) sign by sign, blind. You settle where they differ,
from the image only. Do NOT try to decipher, guess a language or make words; the sense must not decide any sign. Do not
read, list or search other files in `output/screen_rebels_2026-12-25/` except: `blind/BRIEF.md` (the notation),
`blind/regions.tsv`, `blind/crop.py`, `blind/ADJ/` (your folder), and image files in `blind/T1/crops/`, `blind/T2/crops/`.
Frames: `sources/raw/screen_rebels_2026-12-25/m254/M254-006-1054.tif` and `-1052.tif`.

`blind/ADJ/compare.tsv` lists every line: status SAME (identical), ALT (compatible), DIFF, MISSING, with both readings.

**Common codes** (use these in your output): the notation of BRIEF.md, plus:
`D3` three dots in a vertical column (T1 wrote Z1, T2 Z2); `D4` four dots in a column (T1 Z3, T2 Z7); `SEV` a 7-shaped
sign, top bar and slanting stem (T1 Z4, T2 Z5); `CROSS` letter-like diagonal cross (T1 {x}, T2 Z12); `V` v-like sign
(T1 {v}, T2 {V}); `PDESC` stroke descending below the line with a bowl or arch on its right (T1 Z11, T2 Z6).
Other T1/T2 Z codes: see `blind/T1/signs.md` and `blind/T2/signs.md` for their descriptions and example crops.

**Step 1: decide the sign classes first, from many examples, before any single line.** For each pair below, collect at
least 8 clear examples across the page and decide whether the writer has two distinct signs or one sign drawn two
ways; write the rule you will apply and the evidence (crop paths):
1. `{c}` against `{e}` (c-like vs c with an eye); 2. `{u}` against `II`; 3. `Ibb` against `{F}`; 4. `{T}` against `SEV`;
5. `:` against `D3`; 6. `I` against `{l}` (tall or curved stroke); 7. `Ib` against T2's `Z3` (long stroke below the line
with a bar on its right); 8. `.I` against `:I` and against `{j}`; 9. `{q}` against `{g}`; 10. `{c}` vs `{C}` and
`{z}` vs `{Z}` (case: is the larger form a different sign or only the line-opening form?).
**Step 2:** for every DIFF, ALT and MISSING line, look at the line at native resolution (scale 3-6) and write the settled
signs. Keep a `[x|y]` only where the image truly does not decide, likelier first. For SAME lines, copy them as they are
but convert to common codes, and apply your Step 1 class rules (e.g. if `{e}` and `{c}` are one sign, write one code).

**Deliver in `blind/ADJ/`:** `classes.md` (Step 1 decisions with evidence), `settled.tsv` (columns region, line, signs,
basis: `same` / `T1` / `T2` / `new` / `undecided`, note), and a report under 150 words (counts by basis, remaining
undecided signs).
