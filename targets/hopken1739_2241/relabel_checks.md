# Relabel & Paleographic Audit — #2241 (`hopken1739_2241`)

## System 2 (`R0003592_00265`, 17/28 Feb 1739 postscript, 121 three-digit groups)
Two independent blind readers (`blind_pass1_img265_reader_a.txt` and `blind_pass1_img265_reader_b.txt`) transcribed all 121 three-digit groups across 8 runs with zero cipher key:
- **Exact base-code agreement:** **121 / 121 (`100.0%`)**, **0 relabeled numbers**.
- **Diacritic notation:** Both readers agreed on all 3 overbars (`108¯`, `100¯` ×2, `115¯` — 4/4 = 100%) and both rings (`154°` ×2 — 2/2 = 100%), differing only in whether the single vs. double stroke on two umlaut/y marks (`181"` vs `181'` in R3, `154'` vs `154"` in R7) was rendered with `'` or `"`, both of which denote the identical umlaut/y diacritic class (`y`, `ä`, `ö`).
- **Scribal slip preserved verbatim (`R8`, Line 20):** Both blind readers independently read `100 123 121 181 115¯ 135 123 108 135` (`triupperne`), verified on a high-resolution crop (`zoom_265_L20.jpg`). The clerk wrote `121` (`i`) instead of `119` (`o`) for *troupperne*; `121` is preserved unaltered in `transcription_img265.txt`.

## System 1 (`R0003592_00037`, bare 4-digit spread, 308 four-digit groups)
Two independent blind readers (`blind_pass1_img037_reader_a.txt` and `blind_pass1_img037_reader_b.txt`) transcribed all 34 lines (308 four-digit groups across 16 spans) with zero cipher key:
- **Exact blind agreement:** **305 / 308 (`99.0%`)**.
- **3 single-digit discrepancies:**
  1. `037L_09` pos 4: `1581` (Reader A) vs. `1561` (Reader B) — both sit inside `re[1581=ll]tuera` / `restituera`.
  2. `037R_09` pos 2: `1325` (Reader A, matching `1375 1325 = ni-ng` directly above on `037R_08`) vs. `1525` (Reader B, heavy ink blot over `3`).
  3. `037R_09` pos 10: `1175` (Reader A) vs. `1115` (Reader B, `ta` in `we-ta`).
- Reader A's raw untouched Pass 1 was frozen verbatim into `verification/holdout_037.txt` prior to running `H1` (zero post-hoc editing).
