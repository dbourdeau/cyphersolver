# Worklog — Catalogue #5300 (`targets/amade136`)

## 2026-12-22 — Session 1 (kubafracek with Gemini Neon High; no human palaeographer check)

1. **Catalogue & repository check:**
   - Verified `catalogue.json` entry `5300` (SNA Bratislava, Amade-Üchtritz family archive, box 136, unique ciphertext-only letter, HistoCrypt 2023 fig. 7, headed `Monsieur`, opening `4545925325`).
   - Verified no existing folder in `upstream/main:targets` covers `#5300`; reviewed sibling targets `uchtritz1805` (SNA box 150), `esterhazy631` (SNA box 631), `esterhazy1744` (SNA box 636), `flemming1716`, and `wackerbarth1717`.
2. **Source acquisition & image extraction (outside git):**
   - Downloaded HistoCrypt 2023 PDF (`histocrypt2023.pdf`, SHA-256 `5ff4e099e901681686e71ac20ff9b60c6677b015d15326d1d5e7d4a1a782f91a`) and TMMP 2022 PDF (`tmmp2022.pdf`, SHA-256 `0f6a04876aec353346466fbba5f4c5b78b4707465e4a10faac0c036ec0f586e1`).
   - Extracted native embedded JPEGs: HistoCrypt 2023 fig. 7 (`1662 × 1484` px, SHA-256 `e5e75e73e70249f5e6e1b6f4a47a6c8de4ff92f6bfbdea737cdab58906af3b63`) and TMMP 2022 fig. 8 (`997 × 628` px, SHA-256 `e602b162fd6694b693038a069859f577a316004a1cfc9d17e542d9612d07547c`), plus comparison figures (HistoCrypt figs. 8, 9, 10, 11).
3. **Transcription & visual verification:**
   - Transcribed all 5 lines of HistoCrypt 2023 fig. 7 (`52, 54, 56, 53, 54` = `269` digits) and verified every digit and contemporary under-baseline pencil tick on 2.2x zoomed overlapping-third contact sheets (`L1-A..L5-C`).
   - Confirmed the scribe's two allographs of `5` (flat-topped `5` vs rapid hookless S-curve `5`, matching box 139 fig. 8) and the Line 2 recto underline spanning `412377` (`412 377`).
   - Discovered the exact prefix-free 1/2/3/4-digit codebook grammar (`9` standalone 1-digit; `1x, 2x, 5x–8x` 2-digit; `3xx, 4xx` excluding `35x, 45x` 3-digit; `35xx, 45xx` 4-digit) that reproduces all 101 tick-segmented tokens (`66` distinct, IC `0.01109`) across all 5 lines with zero cross-line carry-over (`1/100,000` in per-line digit shuffles; `0/100,000` with zero internal `9`; exact binomial $p = 6.74 \times 10^{-13}$ for zero `9`s inside 266 non-standalone digits).
4. **Box-136 sibling & archival comparison:**
   - Transcribed all 6 lines of TMMP 2022 fig. 8 (`347` digits, `155` groups, `78` distinct) with its aligned German plaintext and recovered partial key entries (`558 25 = die`, `582 = si`, `583 = ch/sch`, `776 = zu`, `999 = mehr`, `16 87 = und`).
   - Ruled out TMMP 2022 fig. 8 as the same key (`29/347 = 8.4%` digit `9`, 2-digit `3x`, 3-digit `2xx/5xx–9xx`, 0/13 diagnostic 3-digit matches) and ruled out Amade-Üchtritz boxes 138, 139, 141, and 150 (`uchtritz1805`).
5. **Controlled cryptanalysis & stability checks:**
   - Initial single-seed frequency-regularised French SA (`seed=100`) produced an outlier score (`-2.0083`, `z=+4.11`), which was immediately checked via 10-seed stability and no-self-adjacency shuffles: 10 independent seeds on `#5300` averaged `-2.1471 ± 0.0462` versus `-2.1424 ± 0.0222` on no-self-adjacency shuffles (`z = -0.21`), proving the single-seed hit was singleton overfitting (`47` singletons in `101` tokens).
   - Ran `reproduce_controls.py` (`131.44s`, exit 0):
     - Power ctrl (98-ch FR bijective monoalphabetic): `-2.7830` vs `-3.0952 ± 0.1007` (`z = +3.10`, `beats 20/20`).
     - Power ctrl (98-ch FR homophonic `V=55`): `-2.2271` vs `-2.2217 ± 0.0446` (`z = -0.12`, `beats 10/20`).
     - `#5300` prefix-free no-`9` (10-seed vs 20 no-adj shuffles): FR `-2.1511` vs `-2.1462 ± 0.0350` (`z = -0.14`, `11/20`); DE `-2.1471` vs `-2.1532 ± 0.0431` (`z = +0.14`, `12/20`).
     - `#5300` prefix-free monotonic (len-preserv shuffles): FR `-3.1312` vs `-3.0980 ± 0.1223` (`z = -0.27`, `7/20`); DE `-3.2181` vs `-3.3945 ± 0.1630` (`z = +1.08`, `18/20`).
     - `#5300` fixed-width 2-digit off=0 (5-seed): FR `-2.2974` vs `-2.2993 ± 0.0454` (`z = +0.04`, `12/20`); DE `-2.3482` vs `-2.3899 ± 0.0440` (`z = +0.95`, `16/20`).
     - `#5300` 2-digit subset only (bijective): FR `-3.2393` vs `-3.0644 ± 0.1039` (`z = -1.68`, `1/20`); DE `-2.9580` vs `-2.8678 ± 0.0938` (`z = -0.96`, `4/20`).
   - Closed honestly as `not read` / `not solved` and validated with all repository checkers (`_check_profile.py`, `_check_reading.py`, `_check_terms.py`, `_texts.reading_problems`).
