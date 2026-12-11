# Verification files

- `test/freeze/`: the frozen test, unchanged since it was stamped: `PROTOCOL.md`, `key_settled.tsv` (= `../../key.tsv` without the glosses on four punctuation rows),
  `decode.py`, `measure.py`, `calibrate.py` and its output `calibration.txt`, the word list `lex_italian.txt`,
  `MANIFEST.txt` (SHA-256 of these and of the five files below), `MANIFEST.tsq` (the RFC 3161 query) and
  `MANIFEST_digicert.tsr` (DigiCert's reply, 11 Dec 2026 19:16:00 GMT).
  - Check the hashes: `cd test/freeze && shasum -a 256 -c MANIFEST.txt` (the manifest names the reader files by the
    relative paths `../../keyA/...` and `../../blind_helper/...`, which resolve inside this folder).
  - Check the stamp: `openssl ts -reply -in MANIFEST_digicert.tsr -text` shows the time and the message imprint,
    which is the SHA-256 of `MANIFEST.txt`; `openssl ts -verify -in MANIFEST_digicert.tsr -data MANIFEST.txt -CAfile
    <system roots>` verifies it.
  - The page lines of the blind reader's letter files (`# page sources/raw/.../R8380/img38776.jpeg`) give the reader's
    local file name of the DECODE photograph: record 8380, image 38776. They are left as written because the files
    are hashed.
- `test/result/RESULT.txt`: the runs, with their UTC times: the frozen script as written, the protocol's setting
  (`measure_minlen4.py`, written after the first run showed that the script and the protocol disagree on the minimum
  word length), and the after-test rerun with the page-heading bug fixed.
- `test/v2/decode.py`: the frozen decoder with one line changed (a page heading is a line beginning `# page`, not any
  line beginning `#`). `test/v2/measure.py` is the frozen `measure.py`, copied so that it imports the fixed decoder.
  Rerun: `python -I test/result/measure_minlen4.py test/v2 test/freeze/key_settled.tsv test/freeze/lex_italian.txt 1000
  ../transcription_R8374.txt ../transcription_R8376.txt ../transcription_R8380.txt` (from this folder).
  On the final transcriptions this gives 0.585 over 1,051 letters against a shuffled maximum of 0.322 (two reruns by
  the cold check, 11 Dec 2026). The after-test figure in `RESULT.txt`, 0.591 over 1,041 letters against 0.321, was
  computed on the files as measured (`settled/letter_R8380_S_as_measured.txt` for R8380); the final files differ by
  the R8380 sign settled after the run and by one R8376 group changed by the cold check (02 read 01, see NOTES).
  The registered run: the same command with `test/freeze` in place of `test/v2` and the settled files as measured
  (`settled/letter_R8380_S_as_measured.txt` for R8380; R8374 and R8376 are identical to `../transcription_*.txt`
  apart from their page lines).
- `keyA/key_A.tsv`, `blind_helper/key_B.tsv`: the two key readings. `blind_helper/letter_*_B.txt`: the blind reader's
  letter transcriptions; `blind_helper/NOTES.md`: its method and doubts (its working crops stay local, as the images
  are licensed). `lettersA/letter_R8380_A.txt`: the builder's own transcription of R8380, made before the blind one
  was opened.
- `settled/SETTLEMENT.md`: how the differences were settled on the images.
- Readers: both AI agents (Claude Opus 5.5), 11 Dec 2026. No person has checked these files.
