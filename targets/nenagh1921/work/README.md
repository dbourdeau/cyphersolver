# work/: the frozen test, the solve and the controls (14 Dec 2026)

- `PLAN.md`, `transcription.txt`, `solver.py`, `plants.py`, `plants.txt` were hashed in `FREEZE.sha256` at 05:48:18 UTC on 14 Dec 2026, before any decoding of the target; the hash file has an RFC 3161 timestamp from DigiCert (`FREEZE.tsq`, `FREEZE_digicert.tsr`, granted 05:48:18 GMT). Check (OpenSSL 3; the macOS LibreSSL build lacks the chain): `openssl ts -verify -data FREEZE.sha256 -in FREEZE_digicert.tsr -CAfile <DigiCert roots>`.
- `quadgrams.json` (English 4-gram log probabilities, 115,626 entries, 3.2 MB) is hashed in `FREEZE.sha256` but not committed for size; any English 4-gram table of that kind gives the same key (the plants show the solver at this length).
- Tool qualification before the freeze: `plants.py` (`run_plants.txt`) recovered 10 of 10 planted messages (96-105 letters) in each mode at 90% or more of the letters.
- `run_H1.txt`: the first planned test, reciprocal alphabet, 40 restarts; top key -4.417 per letter.
- `controls.py` / `run_controls.txt`: 40 of 40 restarts reach the same key; 20 shuffles of the same 102 letters, best -5.385 per letter; margin 0.968 (pass mark 0.25).
- `keyword_check.py` / `run_keyword.txt`: the key is the period layout of PASTURE; in /usr/share/dict/words only PASTURE and PASTURER give it.
- `blind_transcription_T2.txt`, `independent_reading.txt`: the second (blind) transcription and the independent reading check.
