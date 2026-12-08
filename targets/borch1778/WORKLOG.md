# WORKLOG - `borch1778` (Catalogue #4554)

- **Stage 01:** Catalogue `#4554` audit (`0` GitHub collisions), Kurkowski (2021) + AGAD + Noyes prior-art check, `rkps 90` sweep (`pp. 1-16`, `560-615`, `860-869`), 300-DPI extraction of `pp. 585-590`, immediate quarantine of `p. 588`, blind human crop exported.
- **Stage 02:** Sliced 50 Training cipher lines (`pp. 585-587`), ran dual zero-context passes (`671/672 = 99.85%`), adjudicated 1 overwrite at 6x zoom, locked `transcription_v1.txt`.
- **Stage 03:** Aligned `p. 589` wrapper, verified same-codex `pp. 518-519` crib, proved alphabetical syllabary monotonicity (`680..910`, `rho=0.9467`, `p=0.0001`), decoded unread `p. 585 L01-L13`, locked `key_v1.tsv`.
- **Stage 04:** DigiCert RFC 3161 pre-holdout freeze before opening `p. 588`; dual-transcribed `p. 588` (`100.00%`); ran `tools/holdout/measure.py` H1 (`9,999` controls, `lex=0.6522`, `z=8.46`, `0/9,999`, `NOT VALIDATED`, `check.py valid`).
- **Stage 05:** Ran `docs/_validate.py` (`fr-modern`) on full 4 pages and unread remainder alone (`pass`) and `docs/_check_reading.py` (`readable`).
- **Stage 06-07:** Re-checked `pp. 518-519` (`233=Turin`), built `v2` codebook (`155` codes, `875/886 = 98.76%`), eliminated all silent emendations in `reading.md` (`11 == 11` holes), ran DigiCert RFC 3161 pre-sibling freeze + H2 holdout on untouched `#4555` (`pp. 633-634`, `695` groups, `lex=0.5410`, `z=10.79`, `0/9,999`, `NOT VALIDATED`, `check.py` `2 result(s) checked: valid`), rebuilt 6-gate bundle and clean-room zip, and verified all official validators.
