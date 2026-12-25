# MARTA Radiogram 765 (Chicherin to Litvinov, 29 May 1920) — Cryptanalysis Notes

Status: read in part

## Summary

First ciphertext-only break of Soviet NKID `MARTA` radiogram no. 765 (Catalogue #12105), sent 29 May 1920 from People's Commissar Georgy Chicherin (`tcherin`, outgoing no. `1590`) via Petrograd relay (`ptg`) to Maxim Litvinov in Copenhagen (`Litvinoff russian representative copenhagen`), intercepted by Polish Radio Station No. 10 (`1. Sekcja 1. Pluton Kompanji Radjotelegr. 1. c.c.k.`, operator Kosowski, L.dz. 780/IV, 30 May 1920) in CAW-WBH I.301.8.660 part 2, PDF pp. 34–35.

- **Indicator**: `marta deviad tchetyre vosmshest vosem` = `94868` (repeated in figures at close: `94868`).
- **Cipher structure**: Exact rectangular single columnar transposition of width **28** over **868** Latin-transliterated Russian letters (`868 = 28 × 31`, zero padding/raggedness).
- **Key recovery**: Ciphertext-only 4-gram Russian Latin-transliteration simulated annealing across widths `14..32` produced an unmistakable isolated spike at `W = 28` (`score = 0.50419` vs. `0.09–0.19` at all other widths).
- **Non-circular control (`control.py`)**: 5,000 random 28-column permutations scored with general Russian Latin-transliteration bigrams (no target-specific terms): observed `0.53818` vs. null mean `0.33954 ± 0.01698`, **`z = +11.70`**, `0/5000` null permutations reaching the observed score.

## Key (`key.json`)

- **Width**: 28 (`31` rows × `28` columns = `868` letters)
- **Zero-based readout order**: `[6, 25, 4, 12, 22, 2, 24, 9, 14, 8, 19, 21, 27, 13, 20, 26, 5, 1, 3, 7, 23, 0, 10, 15, 16, 11, 18, 17]`

## Transcription doubts

- The intercept is handwritten in neat 7-column ruled grids on PDF pp. 34–35 (125 five-letter groups on p. 34 with one blank cell `-` at row 11 col. 7, plus 48 five-letter groups and final 3-letter group `nte` on p. 35 = `868` letters exact).
- Polish/German cursive `ū` (with macron) vs. bare `n` was audited directly against the scan macrons.
- Roughly ~30–35 single-letter Morse/copyist garbles remain in the primary reception (e.g. `somsue` for `konsul`, `akxoedititooannyh` for `akkreditovannyh`, `sohvanil` for `sohranil`, `funkrii` for `funkcii`, `seveva` for `severa`, `prepvzvvjdemo` for `preprovojden v`, `shvevskii byvsbii` for `shvedskii byvshii`, `bitvinor dosihpot nesoobsoil ehtooy` for `litvinov do sih por ne soobscil chtoby`, `tiaguehc` for `tiaguche`, `qaiavlcnizm` for `zaiavleniem`, `dolgib hlopoe udalos pvluchit` for `dolgih hlopot udalos poluchit`, `prodoejx sledust` for `prodoljenie sleduet`). All garbles are preserved verbatim in `ciphertext.txt` without silent plaintext-driven alteration.
- Two short clauses around rows 16–17 (`buvzoby`, likely `nujno chtoby` or `byvshii ... chtoby`) and row 19 (`nejdutcmlitvinov`, likely `ne jdut li` or `ne jdut emu`) contain clustered Morse garbles; their exact wording is marked `[?...]` in `reading.md` and `translation.md`.

## Remaining gaps

- No second independent intercept witness of radiogram 765 has been located yet to resolve the ~30 single-letter Morse garbles and the two short garbled phrases in rows 16–17 and 19.
- The continuation dispatch (`prodoljenie sleduet`) is not on pp. 34–35.

## Escalation

- [ ] No further escalation required for this dispatch; if a second station's copy of `MARTA 765` (`94868`) or another `MARTA` key-`94` telegram surfaces in CAW-WBH I.301.8.660, the exact 28-column order in `key.json` can be cross-checked directly.
