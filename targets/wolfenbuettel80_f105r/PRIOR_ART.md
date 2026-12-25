# Prior Art — Wolfenbüttel Cod. Guelf. 80.4 Aug. 8°, f. 105r (Cat. #3897)

- **Manuscript**: Herzog August Bibliothek Wolfenbüttel, Cod. Guelf. 80.4 Aug. 8°, 15th-century alchemical miscellany, f. 105r (HAB digital image `00221.jpg`).
- **Existing repository target (`targets/wolfenbuettel80/`)**: Covers the 4-line German note on f. 103v (`key.tsv`, 16 supported signs). Its `NOTES.md` already gives preliminary readings of seven of the f. 105r cipher words (`mercuricm`, `sulphurem`, `salem`, `fiat` [suggested], `solum`, `arso`, `sulpur`), while leaving f. 105r outside that record as Catalogue `#3897`.
- **What is new here**: Complete diplomatic transcription of all 9 cipher groups (48 signs) on f. 105r, resolving `L05c` as `soluit[ur]` (`y V 6 K T D` + medieval `-ur` overbar, previously `s?lui?t`), re-examining the ambiguous 4th sign of `L04b` (`4` = `e` `solem` vs `K` = `u` `solum`, noting both paleography and Latin grammar), and adding mechanical replay (`replay.py`) and a 5,000-trial Latin lexicon control (`control.py`, `lang/lexicons/la.json.gz`).
- **PR anti-collision check**: Checked `dbourdeau/cyphersolver` open PRs for `#3897` and `wolfenbuettel` (0 open PRs).
