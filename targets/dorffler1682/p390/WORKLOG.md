# WORKLOG — dorffler1682/p390 (25 June 1683, R0003594_00390 right)

- 2026-12-15: Selected `19/100` (`R0003594`) image `00390` right from `research/dudout_dorffler1773/german2026/transcription/pages.txt` as a self-contained June 1683 despatch (catalogue 1772).
- 2026-12-15: Downloaded full-resolution Riksarkivet IIIF scans `R0003594_00390` and `00391`; confirmed date `Wars. d. 25. Junij 1683.` and signature `S. Dörffler` on `00391` left, and verified no cipher continues on `00390L` or `00391L`.
- 2026-12-15: Transcribed all 9 physical cipher lines (`R01`–`R09`, 121 code groups across two passages) blindly in a clean-context subagent before decoding, with 3× zooms verifying all doubtful digits: 121 of 121 groups (35 of 35 cipher words) decode literally with zero digit slips and zero unknown codes.
- 2026-12-15: Compared post-hoc against `p5_lines.jsonl` (correcting `231`→`261` on `R02` and `23`→`123` on `R06`); ran web prior-print check (no published edition found).
- 2026-12-15: Generated `decryption_1683-06-25.txt` deterministically via `p390/decode.py`, updated `targets/dorffler1682/NOTES.md` and `targets/dorffler1682/profile.json`, and verified with `docs/_check_profile.py dorffler1682`.
