# WORKLOG — dorffler1682/p328 (9 July 1688, R0003596_00328 right)

- 2026-12-15: Selected `19/102` (`R0003596`) image `00328` right from `research/dudout_dorffler1773/german2026/transcription/pages.txt` as a self-contained, unread right-hand-page cipher passage (catalogue 1773).
- 2026-12-15: Downloaded full-resolution Riksarkivet IIIF scans `R0003596_00328` (3976×2692) and `R0003596_00329` (3986×2656); confirmed date `Warschau d 9 Julij 1688` and signature `S. Dörffler` on `00329` right.
- 2026-12-15: Transcribed all 10 physical cipher lines (`R01`–`R10`, 156 groups) blindly from a 1.5× zoomed crop before running `decode.py`.
- 2026-12-15: Decoded with `targets/dorffler1682/key.tsv` + `key_corrections.tsv`: 156 of 156 groups (51 of 51 cipher words) decoded literally on the first pass with zero slips and zero holes.
- 2026-12-15: Compared post-hoc against `p5_lines.jsonl` (correcting 12 one-pass errors); ran web prior-print check (no published edition found).
- 2026-12-15: Generated `decryption_1688-07-09.txt` deterministically via `p328/decode.py`, updated `targets/dorffler1682/NOTES.md` and `targets/dorffler1682/profile.json`, and verified with `docs/_check_profile.py dorffler1682`.
