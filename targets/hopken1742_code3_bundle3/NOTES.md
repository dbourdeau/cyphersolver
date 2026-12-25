# Notes — `hopken1742_code3_bundle3` (Catalogue #2244, R0003637: 00231, 00236, 00240, 00244)

Status: read in part — four completely bare (unglossed) Code 3 spreads (`R0003637_00231`, `00236`, `00240`, `00244`) from Edvard Carlson's Constantinople Despatch no. 9 (`Doublette`, `10/21 May 1742`) decoded with the unchanged, byte-identical 665-group frozen key (`targets/hopken1740_code3/key.tsv`): **768/784 groups mapped (97.96%)**, **340/364 cipher words exact (93.4%)** in `docs/_replay.py --check` (`24` marked, `0.0%` unmarked, `768/768` mapped units exact = `100.0%`, `reproduces`), and 5,000-trial non-circular full-key Swedish bigram+trigram control using repository `lang/lexicons/sv.json.gz` (20,156 entries, `seed=17420521`): **`z = +4.018`**, **`0/5,000` exceedances**, `p = 0.0002`.

## Summary by Spread
- **`R0003637_00231`** (Despatch no. 9 spread 1, 10/21 May 1742): 181/183 groups mapped (98.91%).
- **`R0003637_00236`** (Despatch no. 9 sheet 4, 10/21 May 1742): 220/224 groups mapped (98.21%).
- **`R0003637_00240`** (Despatch no. 9 sheet 6, 10/21 May 1742): 283/292 groups mapped (96.92%).
- **`R0003637_00244`** (Despatch no. 9 sheet 8, 10/21 May 1742): 84/85 groups mapped (98.82%).
- **Clear-only lines**: Pure clear-Swedish lines (`231L17–19`, `231R01–16`, `236L14–19`, `236R01–03`, `236R07–12`, `236R17–18`, `240L01–02`, `240L04`, `240L08–09`, `240R01`, `240R11–13`, `244L09–19`, `244R01–18`) are omitted from `transcription_*.txt` and included in angle brackets `⟨...⟩` in `reading.md` for continuity.

## Transcription doubts
- All 784 four-digit groups were transcribed blindly from 3000 px Riksarkivet IIIF scans prior to key application, with zero post-hoc key-assisted digit alterations.
- Minor literal key-output discrepancies from scribal or homophone-choice idiosyncrasies (e.g., `236L02` `roklser` for *rörelser*, `236R05` `detigt` for *flitigt*, `240L15` `inkallpt` for *inkalladt*, `240L19` `gtlaper` for *tala om*, `240R04` `bevaga` for *betyga*, `240R14` `sadt` for *sändt*, `244L06` `oralig` for *orolig*) are preserved verbatim in `transcription_*.txt` and explicitly bracket-marked `[key_output->reading]` in `reading.md`.
- Because exact word reproduction is `340/364` (`93.4%`, below the 95% threshold for `read`), the outcome is honestly classified as `read in part`.

## Remaining gaps
- 16 unmapped group occurrences across 13 distinct Code 3 groups (`1287` ×3, `2900` ×2, `1397`, `2357`, `1857`, `1048`, `2703`, `1096`, `1281`, `1023`, `1751`, `2874`, `1164`) are absent from curated `key.tsv` and left bracketed in `reading.md` (with conjectural translations explicitly marked `[?...]` in `translation.md`).

## Escalation
- [x] siblings: checked `origin/main:targets/hopken1740_code3/` and all open PRs (`#3802`, `#3807`, `#3808`, `#3896`, `#3911`) — zero overlap.
- [x] clear-pages: checked entire Despatch no. 9 (`00230–00249`) and adjacent despatches (`00225–00229`, `00250–00254`) — no contemporary gloss on any spread of Despatch no. 9 (stamped `Doublette`).
- [x] known-keys: applied unchanged, byte-identical `targets/hopken1740_code3/key.tsv` (768/784 = 97.96% mapped).
- [x] key-rebuild: verified `docs/_replay.py --check` (`340/364 = 93.4%` exact, `0.0%` unmarked, `768/768` mapped units exact) and 5,000-trial non-circular repository `lang/lexicons/sv.json.gz` control (`z = +4.018`, `0/5,000`).
