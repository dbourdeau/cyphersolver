# Controls for the R3826 stretch

All figures are from the single frozen run of MQS-04 (stamped 2026-12-23T04:24:49Z, manifest a69b32d34beabb9eb3511c7f5d1a41bd3bd074642e1b71c681fd0c9d9e0847d0). The script was re-run unchanged on 2026-12-23 at about 09:42Z: its output is byte-identical (controls_output_rerun_23Dec2026.txt).

| Test | Real | Best control | Controls at or above real |
|---|---|---|---|
| 129-sign stretch, full frozen key: 5,000 key shuffles, seed 20261112 | -2.6525 | -4.0700 | 0 of 5,000 |
| same, seed 7 | -2.6525 | -3.9322 | 0 of 5,000 |
| Held-out half: key from lines 1-14 on lines 15-28 (1,073 signs, 8 no value), seed 20261112 | -2.6736 | -4.1771 | 0 of 5,000 |
| same, seed 7 | -2.6736 | -4.1020 | 0 of 5,000 |
| Aligner: share of signs taking their main value (real alignment) | 91.3% | - | - |
| Same aligner on reversed plaintext | - | 34.1% | - |
| Same aligner on shuffled ciphertext | - | 32.1% | - |

- Score: mean trigram log-probability per letter, model trained on the OCR text of Thorpe 1858 (modern editorial English; i/j and u/v merged). The OCR file is not in this folder (downloaded data; sha256 ef9e462234f4557f77f61ff173494e26143c12759c089348d553ad8112082054).
- Shuffle: letter values permuted among one-letter signs only; nulls and word signs fixed ("class-preserving").
- Held-out: the first-half annealer used n-gram statistics from the first half of the decipherment only.
- Limits: the shuffles test that the key gives English, not that every letter is right. The stretch was seen in aligner output before the freeze (DECLARATION in MQS-04 Part B). The held-out test is on text that has a decipherment; the stretch itself has none, so it has no held-out check of its own beyond the key leaf.
- controls_frozen_script.py reads files outside this folder (the full frozen transcription, the key JSONs and the OCR text); it is kept for the record, not to be run from here. alignment_log.txt is the aligner's log (sign, value, [agree, total]).

AI-checked; no person has checked this by hand.
