# work/: the frozen test, the run and the controls (14 Dec 2026)

- `PLAN.md`, `transcription.txt` (holds this message as S1 and a second message, M1, from p. 94), `wsolve.py` and `run_s.py` were hashed in `FREEZE.sha256` at 06:43:45 UTC on 14 Dec 2026, before any decoding; the hash file has an RFC 3161 timestamp from DigiCert (`FREEZE.tsq`, `FREEZE_digicert.tsr`; verify with OpenSSL 3).
- `quadgrams.json` (English 4-gram log probabilities, 3.2 MB) is hashed in `FREEZE.sha256` but not committed for size; `wsolve.py` needs it to run.
- The plan gives the S1 body as "letters 4-60 (57)": a miscount by the lead agent. The message has 68 letters and the code takes letters 4-65 (62); nothing else depends on it.
- `run_plants.txt`: (`run_s.py plants` reads its plaintexts from `../nenagh1921/plants.txt`; that file is copied here as `plants.txt`, place it there to rerun) the dictionary search found the exact plaintext in 5 of 5 plants at 57 letters and 5 of 5 at 28.
- `run_target.txt`: T1 (six known keywords) missed; T2, every word of /usr/share/dict/words in both set-ups, gives MICHAEL (the two set-ups give the same alphabet for this word), -4.448 per scored quadgram; T3 (reciprocal annealing, 40 restarts) reaches the same decode in 39 of 40 restarts, except that it swaps the values of cipher Z (m) and Q (f), two occurrences each.
- `run_controls_S1_T2.txt`: 20 shuffles of the 62 letters through T2: best -5.601; margin 1.153 (pass mark 0.25).
- M1 (Mitchelstown, 28 letters) missed T1 and T2; it is not part of this target.
- `blind_transcription_T2.txt`, `independent_reading.txt`: the second (blind) transcription and the independent reading check.
