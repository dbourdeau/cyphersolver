# WORKLOG — dorffler1682/p510 (20 May 1689, R0003596_00510 right)

- 2026-12-15: Selected `19/102` (`R0003596`) image `00510` right from `research/dudout_dorffler1773/german2026/transcription/pages.txt` as a self-contained, unread right-hand-page cipher passage (catalogue 1773).
- 2026-12-15: Downloaded full-resolution Riksarkivet IIIF scans `R0003596_00510` (4094×2892) and `R0003596_00511` (4114×2876); confirmed date `Warschau d 20. Maji 1689.` and signature `S. Dörffler` on `00511` right.
- 2026-12-15: Transcribed all 10 physical cipher lines (`R01`–`R10`, 182 groups) blindly from high-resolution crops before running `decode.py`.
- 2026-12-15: Decoded with `targets/dorffler1682/key.tsv` + `key_corrections.tsv`; generated 2× and 3× zoomed crops to verify 8 flagged groups and confirm the three genuine one-digit scribal slips in the ink (`R02` `331` for `231` in *eine*, `R06` `18` for `28` in *nothen*, `R08` `123` for `223` in *wiederumb*).
- 2026-12-15: Compared post-hoc against `p5_lines.jsonl` (agreeing on all 3 ink slips and correcting 8 one-pass OCR/transcription errors); ran web prior-print check (no published edition found).
- 2026-12-15: Generated `decryption_1689-05-20.txt` deterministically via `p510/decode.py`, updated `targets/dorffler1682/NOTES.md` and `targets/dorffler1682/profile.json`, and verified with `docs/_check_profile.py`.
