# Registered held-out test, 3 Dec 2026 (failed)

- `PROTOCOL.md`: the plan, written before any page after copy p. 307 was transcribed.
- `MANIFEST.sha256`: SHA-256 of the files frozen with it. The paths are those of the working folder at the time:
  `W_1757_attestations.tsv` is byte-identical to `../../../key/W_1757_attestations.tsv`; `measure_w.py` is the copy
  here (identical to `../scripts/measure_w.py`); `../calib/p307_result.json` is `calib/p307_result.json` here.
- `MANIFEST.tsq`, `MANIFEST.tsr`: the RFC 3161 request and FreeTSA's reply, 06:29:02 UTC on 3 Dec 2026. Verify with
  `openssl ts -verify -in MANIFEST.tsr -queryfile MANIFEST.tsq -CAfile cacert.pem -untrusted tsa.crt`.
- `SHA256SUMS_inputs.txt`: the inputs hashed just before the one run. `transcriptions/figures_settled.tsv`,
  `transcriptions/gloss_A_frozen.tsv`, `helper_A/figures_A.tsv` and `helper_B/figures_B.tsv` there are
  `../transcriptions/figures_settled.tsv`, `gloss_A_frozen.tsv`, `figures_reader_A.tsv` and `figures_reader_B.tsv`.
- `RESULT_heldout.json`: the one run (score 0.2997 against a pass mark of 0.55; failed). The date line after the JSON
  was appended when it was written. `../run_all.py` recomputes it and checks that it is unchanged.
