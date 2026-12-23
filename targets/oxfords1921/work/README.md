# work/: the frozen Playfair test (14 Dec 2026)

- `PLAN.md`, `transcription.txt` (all four military messages: O1, O2, O4 and the Waterford W2), `pf.py` (as frozen), `pfsa.c`, `run_pf.py` and the quadgram file were hashed in `FREEZE.sha256` at 07:22:24 UTC on 14 Dec 2026, before any decoding; DigiCert RFC 3161 timestamp in `FREEZE.tsq` / `FREEZE_digicert.tsr` (verify with OpenSSL 3).
- Not committed for size: `quadgrams.json` (3.2 MB English 4-grams; hashed) and the binary table `quad.bin` that `pfsa.c` reads (built from it by the one-liner in the lead agent's folder). `run_pf.py plants` reads `../nenagh1921/plants.txt`, copied here as `plants.txt`.
- `pf_fixed.py` is `pf.py` with the one post-freeze fix (cipher J read as I) recorded in `PLAN_ADDENDUM.md`; copy it over `pf.py` to rerun message (4). It does not affect O1 or O2.
- `run_plants.txt`: keyword search hits at 80 and 54 letters; annealing 3/3 at 80+44, 0/2 at 80, 0/2 at 54, 0/1 at 82.
- `run_keyword.txt`: K results per message variant (stops at O4, see the fix). `run_anneal.txt`: S results.
- `run_kcontrols_O1O2.txt` (and `run_kcontrols_O4.txt` for message 4): 20 shuffles each through the keyword test (`kcontrols.py`, written after the freeze to run the controls the plan states).
- `run_sacontrols_O1O2.txt`: the plan's annealing controls, 5 shuffles (best -5.434; S on the messages -5.226, margin 0.208). `run_keyword_O4.txt`: the keyword test on message (4) with the fixed pf. `build_quadbin.py` builds quad.bin for pfsa.c from quadgrams.json.
- `blind_transcription_T2.txt`, `independent_reading.txt`: the second (blind) transcription and the reading check.
