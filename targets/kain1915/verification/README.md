# Verification record: Kain 1915

## Order of events (UTC, 12 Dec 2026)
1. 04:12:56: first plan (`earlier_plan/PLAN_kain1915.md`, two-figure substitution read from the first or second figure)
   hashed and time-stamped by DigiCert (`earlier_plan/PLAN_kain1915.tsr`).
2. That solver failed its planted control: best 98 of 170 letters on a planted German text under a 32-cell homophonic
   key, and the true plaintext scored below the solver's wrong text (`earlier_plan/kain_plant_result.txt`). Under its
   own rule it was never run on the target. **This registered test is a miss of the tool, not of the target.**
3. Structure study (no letters assigned): figures at alternate places are 1-3; one figure breaks the parity at figures
   49-51; the first group does not fit. Pairs read row-first: 23 distinct cells, index of coincidence 0.068.
4. Development check of solver settings on two dev plants (`code/dev_test.py`), both solved.
5. 04:47:09: second plan `PLAN_kain1915_v2.md`, with the scripts, the ciphertext copy and both language models, hashed
   in `MANIFEST_v2.sha256` and time-stamped by DigiCert (`MANIFEST_v2.tsr`). The plan text says "about 05:30 UTC"
   for its writing time; that was a slip: the stamp shows 04:47:09.
6. Qualification (`code/run_plants.py`, seed 2026): 12 plants of 167 letters (6 telegram-style texts written by the
   agent, 6 passages of Sven Hedin, *Ein Volk in Waffen*, 1915, Gutenberg 53662, held out of the language model), each
   under its own random 3 x 9 grid, half written column-first, with an indicator group and one inserted figure.
   Result: **12 of 12 plants recovered with 98.8-100% of letters right** (pass mark 10 of 12 at 90%).
   `results/plants_result.json`.
7. 04:49: the one target run (`code/run_target.py`, H1 German): 6 candidate parses solved; best score -725.7 against
   20 pair-order shuffles of the parsed ciphertext (mean -934.1, sd 16.1, max -903.1): 11.0 sd above the best shuffle
   (pass mark 3). `results/target_H1_de.json`. H2 (French) was not run, as the plan required, because H1 passed.
8. Reading by two AI readers (`../reading.md`); two cells changed by reading (see `../key.tsv`, `../NOTES.md`).

## Re-running
- Language models: `code/build_lm.py <raw_root> <out_dir>` from Project Gutenberg plain texts 29336, 34811, 36693,
  53628, 68402, 68403, 71601, 75277, 76382, 2229, 22367, 6498 (German) and 17489 (French), downloaded 12 Dec 2026.
  The scripts expect the models in `../work/lm/` and `kain.txt` in `../work/` relative to the code folder, as in the
  stamped manifest; the files here are byte-identical to the stamped ones (check with `shasum -a 256`).
- The two frozen plans name the working folders of the session where the files were made (`output/...`, `work/...`,
  `sources/raw/...`); they are kept unchanged because their hashes are stamped. The files they name are in `code/` and
  `earlier_plan/` here, and the Gutenberg texts are public.
- `python3 -E run_plants.py <pg53662.txt> out.json` and `python3 -E run_target.py ../work/kain.txt de out.json`
  (numpy needed; seeded, so reruns reproduce).
