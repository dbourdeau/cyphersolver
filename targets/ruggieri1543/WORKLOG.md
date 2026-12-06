# WORKLOG: Catalogue No. 2524 (`Waller Ms it-01133`, `ruggieri1543`)

Contributor: `impossiblebearclaw` with `Google Gemini` (no human sign-by-sign manuscript re-check).

## Chronological Cryptanalytic & Verification Log

1. **Phase 0: Triage, Slug Resolution, and Sibling Check (`2026-12-05`):**
   - Verified zero collisions for catalogue `2524` (`Waller Ms it-01133`) across `1,033` `targets/` directories, `SOLVED_CATALOGUE.md`, `docs/_open_prs.json`, and GitHub Issues/PRs. Resolved canonical slug `ruggieri1543`.
   - Queried Alvin OAI-PMH (`oai:ALVIN.org:192068` and `oai:ALVIN.org:192066`) and inspected Este chancery comparanda (`ercole1547`, `ariosto1559`, `ercole1559`, `alfonso1576`, `francescoeste1546`): confirmed architectural kinship (letter-like bases + superscript vowel marks) with no shared key table.

2. **Phase 1: Master TIFF Acquisition, Clear Framing, and Pre-Slicing Quarantine (`2026-12-05`):**
   - Downloaded uncompressed master TIFFs of `Waller Ms it-01133` (`f. 1r`, `f. 1v`, `f. 2v`) and `it-01132` (`frames.tsv`).
   - Confirmed `it-01132` (18 May 1542, Bologna) is `100%` clear Italian in Alfonso Rossetto's hand discussing *li Bolognesi* and *il Rheno*.
   - Transcribed all `18` clear lines on `f. 1r` (`1543 A di xvij Febraro`, Pope Paul III, Cardinal Farnese, Monsignor Crescenzi, *questa rotta dil Rheno*, *quelle pallificate*, *trivelle*), the clear closing and signatures on `f. 1v` (*Bonifacio Ruggieri, Alfonso Rossetto*), and the address on `f. 2v` (*el Signor Duca di Ferrara*).
   - Corrected the catalogue line count from `14` to **`13` cipher lines** (`9` on `f. 1r`, `4` on `f. 1v` ending mid-line at `x = 2010` before clear `basiamo le`), and locked `QUARANTINE_SPLIT.json` prior to any cipher slicing: Training = `f1r_CL01..07` (`7` lines); Holdout = `f1r_CL08..09` + `f1v_CL01..04` (`6` lines).

3. **Phase 2 & 3: Blind Two-Pass Training Transcription, 4x Atlas, and `9.42 MB` Corpus (`2026-12-05`):**
   - Sliced `3x` strips of Training lines `1-7` only; ran two independent blind passes (`91.25%` raw DP agreement), arbitrated `28` diffs on `4x` crops, and built a `4x` glyph comparison plate.
   - Built a `9.42 MB` Cinquecento Italian diplomatic/historical corpus (`Guicciardini`, `Machiavelli`, Venetian *Relazioni*, `Caro`, `Castiglione`), `44,626`-word lexicon, and interpolated 4-gram model.
   - Structural diagnostics on Training (`IC = 0.0241` composite vs `0.0675` base shapes; `m_gr` preceded `9/9` times by `d`; `o_up` followed `3/3` times by `x`) pointed to a compositional consonant-base + superscript-vowel syllabary.

4. **Phase 4: Synthetic Control Gates, Negative Results, and Training Break (`2026-12-06`):**
   - **Negative result 1 (unregularized homophonic SA):** Initial homophonic SA on Synthetic Control A collapsed (`15.19%`) before touching real data; adding L1 unigram total-variation regularization and fixing initial SA temperature scaling raised Synthetic Control A to **`97.20%`** and Control B to **`90.29%`**.
   - **Negative result 2 (pure 1-letter homophonic model M1 on Training):** Stalled at `-2.298` nats/char without coherent clauses, ruling out pure monoalphabetic/homophonic substitution.
   - **Breakthrough (compositional syllabary M2) & Negative result 3 (unconstrained `CV` stage04b):** Compositional `base + mark` SA reached `-2.042` nats/char on Training and recovered `_bar=a, _gr=e, _ac=i, _up=o, _arch=u` plus `questi Signor[i]`, `quelle pallificate`, and `Sua Santita`. Allowing bare signs to take free `2`-letter `CV` values (`stage04b`) overfit word coverage into word salad (`[ARTIFACT AUDIT FAIL]`) and was rejected, while confirming bare `p = o`.
   - **Strict Este Chancery Law (`stage04c` & `stage04d`):** Enforcing `bare <= 1` letter + `5`-vowel bijection (`100.00%` recovery on cold-blind Synthetic Control) and separating 1-stroke `v` (`qu`) from minim+dot `r` (`f`) on `4x` Training crops locked continuous prose across all `7` Training lines (`321` tokens).

5. **Phase 5: Pre-Holdout FreeTSA Stamp, Blind Holdout Transcription, and One-Shot Measurement (`2026-12-06`):**
   - Stamped `PRE_HOLDOUT_SHA256SUMS.txt.tsr` via FreeTSA RFC 3161 (`2026-12-06T06:29:55Z`) **before** slicing or viewing Holdout lines `8-13`.
   - Sliced `3x` Holdout strips and ran two independent key-blind passes (`207 / 236 = 87.71%` raw agreement; `29` diffs arbitrated on `4x` crops without viewing `key.tsv`).
   - Froze `verification/MANIFEST_v1.sha256` + FreeTSA `.tsr` (`2026-12-06T06:58:30Z`), committed, and ran one-shot `tools/holdout/measure.py` (`9,999` shuffled controls): **`score = 0.5211`**, `best_ctrl = 0.1580`, `mean = 0.0345`, **`z = 21.37`**, **`0 / 9,999` controls (`p_empirical = 0.0001`)**, **`VALIDATED`** (`tools/holdout/check.py` -> `result: valid`).

6. **Phase 6: Adversarial Self-Audit & Upgrade Loop (`2026-12-06`):**
   - Verified all `17` low-frequency (`<=2x`) symbols in `key.tsv` (every single one structurally determined by the compositional `base + vowel` grid; `6` unseen Training symbols confirmed directly on Holdout).
   - Re-inspected all `16` residual hole spans at `4x` native TIFF resolution (`v1_to_v2_diff.tsv`): identified monogrammatic `{Vostra Eccellentia}` (`g + z_bar` under single overbar, `2x`), polyphonic `F = ma/mi` (`fulmanrci`, `camano`), and `1` Pass-1 sign error (`f1v_CL03` seq 22 `q -> p`, `suspitirne -> suspitione` in `v2`).
   - Validated `validation.tsv` via official `docs/_validate.py` (`it-cinquecento` order 4: `-1.990`, `z = 10.8` random keys, `z = 28.2` shuffled refits, `verdict: pass`; `--control` -> `underdetermined`) and built zero-dependency `verify_2524.py` (`153/184 = 0.832` sure words across `557/557` tokens).
