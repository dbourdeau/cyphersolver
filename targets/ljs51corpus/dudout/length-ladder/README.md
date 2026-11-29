# Penn LJS 51 — length ladder for the frozen word-level blind solver (dudout)

**Prior work.** Keys and plaintexts: D. Bourdeau, `targets/ljs51corpus/keys_eye/` and `chains_all.json` (keys from the compiler's plaintext, not independently confirmed). Blind runs: `dudout/blind-confirmation` (#1055, character-level) and `dudout/hard-strings` (word-level, 8/10 fresh chains at 89-130 signs). Nothing here re-presents that work as new; only the chain list and the PREREG are new.

**Question.** Ibn ʿAdlān puts the minimum for a break at about 90 letters. How does the success of the same frozen solver fall with length on real chains?

**Protocol** (`freeze/PREREG.md`, in French). 21 divided chains never measured by us, 40-85 signs, 7 per bin drawn with seed 2812 (`scripts/selection3.py`; 12-gram leak ≤ 5 %; exclusions in `transcriptions/EXCLUES-*`). Input = sign sequences only. Solver, lexicon, 4-gram model and settings reused unchanged from `dudout/hard-strings` (same SHA-256). 200 shuffled-ciphertext controls per chain and solver. Rule per chain: character agreement ≥ 0.85 and ≥ best control + 0.30. Freeze manifest `4def7f9767545fc2989df6ebc3d783335013e4480367605507524df6883cb72d` posted on #1023 (issuecomment-7247524671) before the run. One run.

**Path redaction (read before checking the freeze).** In `scripts/mesure3.py`, `scripts/pool.py` and `scripts/selection3.py`, our local working-directory prefix was replaced by the literal `<WORKDIR>/` after the run. No other byte was changed. These three files therefore no longer match `freeze/MANIFEST.sha256`; the frozen originals have the hashes listed there (mesure3 `2516d4e2…80af`, selection3 `0fda0e54…b4ae`, pool `cd1e5422…cd92`). The originals are available privately on request, so the freeze can be checked byte for byte. Manifest paths are those of our working folder: `gel/PREREG.md` is `freeze/PREREG.md` here, the 25 `transcriptions/` files are as here, and these 26 files match their manifest hashes byte for byte. The eight solver and model files (`../ljs51-aveugle/…`, `../ljs51-22r1-61r3/…`) are those of `dudout/blind-confirmation` (#1055) and `dudout/hard-strings` (#1060), with the same SHA-256.

**Result** (`results/COURBE.md`, `results/RESULTATS.tsv`).

| length bin | word-level solver (decisive) | character-level solver (reported) |
|---|---|---|
| 40-55 signs | 0/7 | 0/7 |
| 56-70 | 1/7 (88r.12, 0.89) | 1/7 |
| 71-85 | 4/7 (29v.2 0.86, 80v.9 0.92, 97r.1 0.99, 25v.4 0.88) | 3/7 |
| 89-130 (earlier hard-strings run, not re-measured) | 8/10 | 6/10 |

Pre-registered verdict: **rule supported** (overall 5/21 < 50 % and rate(40-55) ≤ rate(71-85)). Best controls 0.32-0.45. Seven further chains rank 1st of 201 without reaching 0.85. Logistic fit (not decisive): 50 % near 75 signs.

**Deviations and limits.** Sign classes made knowing the plaintext; ρ, λ tuned on longer chains; 86-100 bin empty; freeze by posted hash, not `tools/holdout/freeze.py`. Attempt 1 hung with no output (host disk full) and was stopped; attempt 2 complete, freeze re-checked, nothing changed; attempt-1 start stamp kept in `results/attempt1_hung/`. Frozen scripts are copied as hashed and keep their original absolute paths; the solver binaries and models live in the hard-strings and blind-confirmation folders (hashes in the manifest).

Images: none used. University of Pennsylvania, LJS 51, OPenn (public domain) is the source of the underlying transcriptions.
