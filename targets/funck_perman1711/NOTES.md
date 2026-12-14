# funck_perman1711 — Notes

## Transcription doubts

- **Human check status:** Both independent blind transcriptions of the held-out dispatch `40006065 0070L–0070R` (`blind_reader_A_0070.txt`, `blind_reader_B_0070.txt`), the 4× zoom adjudication, and the 12 training transcriptions across `40006064/65/68/70` were performed by AI vision sessions (`Gemini / Antigravity`). **No person has yet compared individual cipher numbers directly against the Riksarkivet images.**
- **Raw dual-reader agreement on `0070L–0070R`:** `301 / 305` (`98.69%`) exact token match. The 4 discrepancies resolved visually at 4× zoom were:
  1. **RUN_02 token 13:** `44` (Reader A) vs `4?` (Reader B) — adjudicated `44`.
  2. **RUN_07 token 27:** `211` (Reader A) vs `811` (Reader B, near binding gutter) — adjudicated `211`.
  3. **RUN_12 token 5:** `107` (Reader A) vs `101` (Reader B) — adjudicated `107` *(note: contemporary gloss reads `Achmet Aga`, suggesting `101 = me` may be the actual ink value on the scan — flagged for human check)*.
  4. **RUN_16 token 5:** `89` (Reader A) vs `84` (Reader B, tight gutter) — adjudicated `84`.
- **Discrepancy to check on `RUN_09` (`0070L` L13b):** Frozen key decodes `45 61 26 88 61 34 80 61` mechanically as `de swenske`, whereas the interlinear gloss was read by AI as `de Provinser`. This is flagged as a **discrepancy to check** directly against the Riksarkivet scan (`40006065_0070`), not claimed as a proven chancery slip until a human inspects the image.
- **RFC 3161 scope:** `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T18:58:41Z`) proves that the frozen files existed unchanged prior to `measure.py`; it does not prove human visual verification of the images.

## Remaining gaps

- **26 unseen vocabulary/name codes in held-out `0070` (30 tokens of 305) — blocker: `workable`.** Token coverage is `275 / 305` (`90.16%`), while strict word-level sense reading (words decoded cleanly with no unknown codes or single-letter key errors) is **65 / 104 cipher words (`62.5%`)**, and the pre-registered holdout scored `char = 0.6845` vs bar `0.75` (`NOT VALIDATED`, preserved unmodified).
- **15 code divergences flagged in cross-comparison with Brice Dudout's 1769 Funck table (`I/6/13`) — blocker: `workable`.** Specifically: `13`, `23`, `28` (1-witness training items here), `37` (our `n` vs Dudout's `k`, which fixes `öfwerenskommelsen` in RUN_05), `47`, `91` (our `ya` vs Dudout's `y`, which fixes `synes`/`fyllest` in RUN_01/04/11), `95`, `127`, `175` (our `ffa` vs Dudout's `to`, which fixes `ottomanniska` in RUN_10), `201`, `209`, `254`, `531`, `565`, `761` (our 8-witness `som` confirms Dudout's view 259).
- **Independent human sign check — blocker: `workable`.** No person has compared cipher digits or the `RUN_09` (`de swenske` / `de Provinser`) gloss against the Riksarkivet scans.

## Escalation

1. **Merge keys and run a fresh pre-registered holdout on an untouched volume:** Combine our 242-entry 1711 table (adding ~90 codes > 262) with Brice Dudout's `I/6/13` table, adjudicate the 15 discrepant codes against original glosses, and freeze a clean merged table for a new RFC 3161 holdout on a completely untouched glossed volume (e.g., `SE/RA/2119/2119.1/I/6/14` or further untouched leaves of `40006064/65/70`).
2. **Human image check:** Have a human verify the 4 Reader A/B diffs and the `RUN_09` (`de swenske` / `de Provinser`) gloss on `40006065_0070`.
