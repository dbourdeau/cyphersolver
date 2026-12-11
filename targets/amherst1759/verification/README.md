# Frozen tests of 3 Dec 2026 (our own kit, not the tools/holdout format)

Registered result first: **test 1 passed (0.891, bar 0.85, best of 1,000 shuffled controls 0.164); test 2 passed (0.814, bar 0.75, best of 200 shuffled controls 0.271).** One run, `RESULT.txt`.

- `PROTOCOL.md` states the rule, both tests and the pass marks. It was written, with every file it names, before pages 410, 457 and 458 were decoded.
- `MANIFEST.sha256` lists the SHA-256 of each frozen file. Its own SHA-256, 375f5d34fffdf022f2a82d04110bce12b71d5891f98a4b6d33805461e08d8235, was stamped by FreeTSA (RFC 3161) at 07:10:49 UTC on 3 Dec 2026: `MANIFEST.tsq`, `MANIFEST.tsr`; certificates `freetsa_cacert.pem`, `freetsa_tsa.crt`. Only the hash was sent. The order of freeze and run rests on that token and on our record; the freeze was not posted to the registry (issue #1023).
- `RESULT.txt` is the output of the one run, `python3 -I run_tests.py` in this folder, about 40 s later than the stamp.
- The rule had been seen to decode passage 1 (page 409, the training passage) before the freeze; pages 410, 457 and 458 had not been decoded.
- `consensus_<page>.txt` are the two blind transcriptions merged by `make_consensus.py`, every disagreement left as `?`. The script was run in our work folder, where the blind files sat in `blind_A/` and `blind_B/` (here `../transcriptions/blind_A/`, `../transcriptions/blind_B/`) and its output went to `freeze/` (here this folder); the script is kept as it was frozen. Its p0458 output puts the last sign `f` on a line of its own (it does not change the sign sequence; see `../transcriptions/apply_settled.py`).
- `wordlist.txt`: every word of three letters or more seen three or more times in Kimball, Correspondence of William Pitt (1906) vols 1-2, and Doughty and Parmelee, The Siege of Quebec vol. 6 (1901), Internet Archive text (j to i, v to u).

Check:

    shasum -a 256 -c MANIFEST.sha256
    openssl ts -verify -in MANIFEST.tsr -queryfile MANIFEST.tsq -CAfile freetsa_cacert.pem -untrusted freetsa_tsa.crt
    python3 -I run_tests.py     # about 40 s; reproduces RESULT.txt (fixed random seed)
