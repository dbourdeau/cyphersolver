# WORKLOG - `borch1778b` (Catalogue #4555)

- **Stage 01:** Audited Catalogue `#4555` (0 competing GitHub hits), verified `C:\cyphersolver` read-only baseline, extracted August 1778 historical context from Kurkowski (2021), AGAD t. 24, and Noyes (2021).
- **Stage 02:** Rendered `pp. 633-634` at 300 DPI (`frames.tsv`), verified page boundaries (`p. 632` / `p. 635`), sliced 12 high-zoom 4x bands, ran dual zero-context passes (`687/695 = 98.85%` agreement), reconciled all discrepancies at 6x zoom, locked `transcription_v1.txt`.
- **Stage 03:** Proved 7-prefix null family (72 tokens across 32 distinct codes, 0 in `borch1778`), scanned `pp. 518-519` crib (`314=Monsieur`, `662=gi`, `526=h`), corrected 4 sibling values (`668=bo`, `631=hu`, `516=he`, `526=h`), anchored `n>=2` extensions (`677/695 = 97.41%` decoded).
- **Stage 04-05:** Ran `docs/_validate.py` (`fr-modern`, full + `--control` + sibling-only), 9,999-control 7-prefix null permutation test, `docs/_check_reading.py`, and `docs/_replay.py --check` (`0` unmarked diffs).
- **Stage 06:** Generated `reports/VISUAL_PROOF_SHEET.png` outside bundle, assembled clean bundle + `verify_4555.py` + `SHA256SUMS.txt` + `submission/borch1778b_impossiblebearclaw.zip`, and passed all 6 final gates.
