# Verification files

- `test/freeze/`: the frozen test, unchanged since it was stamped (DigiCert RFC 3161, 11 Dec 2026 23:37:44 GMT): `PROTOCOL.md`, `key5_settled.tsv` (= `../../key.tsv`), `decode.py`, `measure.py`, `calibrate.py`, `calibration.txt`, `lex_italian.txt`, `MANIFEST.txt`, `MANIFEST.tsq`, `MANIFEST_digicert.tsr`.
  - Check the hashes: `cd test/freeze && shasum -a 256 -c MANIFEST.txt`; its relative paths resolve inside this folder (`../GLYPHS5.md`, `../key/KEY5_A.tsv`, `../texts/R3764_S.txt` = the settled transcription as measured, `../settle/SETTLEMENT.txt`, `../../blind_fib/*`, `../../blind_fib_C/*`).
  - Check the stamp: `openssl ts -reply -in MANIFEST_digicert.tsr -text` (time and imprint = SHA-256 of `MANIFEST.txt`); `openssl ts -verify -in MANIFEST_digicert.tsr -data MANIFEST.txt -CAfile <system roots>`.
- `test/result/RESULT.txt`: the one run, with its UTC time. Rerun from this folder: `python test/freeze/measure.py test/freeze/key5_settled.tsv test/freeze/lex_italian.txt 1000 test/texts/R3764_S.txt` (without `-I`, which would hide `decode.py` in the same folder from the import).
- `blind_fib/` (reader B: key and letter) and `blind_fib_C/` (reader C: letter): two fresh AI agents (Claude Opus 5.5), each opening only the images, the glyph list and a crop tool, neither seeing the other's file. Their working crops stay local.
- `test/key/KEY5_A.tsv`: reader A's key (the main agent). `test/settle/SETTLEMENT.txt`: the differences between B and C and how they were settled.
