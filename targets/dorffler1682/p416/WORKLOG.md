# WORKLOG — dorffler1682/p416 (7 January 1689, R0003596_00416 right)

- 2026-12-15: Selected `19/102` (`R0003596`) image `00416` right from `research/dudout_dorffler1773/german2026/transcription/pages.txt` as a self-contained, unread right-hand-page cipher passage (catalogue 1773).
- 2026-12-15: Downloaded full-resolution Riksarkivet IIIF scans `R0003596_00416` (3870×2672) and `R0003596_00417` (3918×2786); confirmed date `Warschau d 7 Jan: 1689` and signature `S. Dörffler` on `00417` left.
- 2026-12-15: Transcribed all 14 physical cipher lines (`R01`–`R14`, 224 groups) blindly from two cropped strips before running `decode.py`.
- 2026-12-15: Decoded with `targets/dorffler1682/key.tsv` + `key_corrections.tsv`; generated 3× zoomed crops confirming `295` (*E. K. Mt.*), `224` (one-digit slip for `124` in *anhero*), and the struck clear `sprochen` between `209` and `18` on `R05` (*ver[sprochen]e*, 1 hole).
- 2026-12-15: Compared post-hoc against `p5_lines.jsonl` (agreeing on `224` and `R05`, correcting 6 one-pass errors); ran web prior-print check (no published edition found).
- 2026-12-15: Generated `decryption_1689-01-07.txt` deterministically via `p416/decode.py`, updated `targets/dorffler1682/NOTES.md` and `targets/dorffler1682/profile.json`, and verified with `docs/_check_profile.py dorffler1682`.
