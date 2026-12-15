# validation/: what is here

Four steps, in order; every step is hashed and the manifests carry freetsa.org timestamps (`.tsq` request, `.tsr` reply; verify with `openssl ts -verify`).

- `transcription/`: the two blind passes of the cipher (A, B), the arbitration rule (`REGLE-ARBITRAGE.md`, hashed and stamped before the passes) and the consensus. Rule files and passes are partly in French.
- `v1-failed/`: first pre-registered test (key learned on L01-L12, measured on L13-L23): M = 0.8457 < 0.85, not validated. `measure.py` needs a 17th-century English lexicon (Digges 1655) that is not in the repository (the script, left as hashed, loads it from a local path); its hash is in `PREREG.sha256`.
- `v2-not-measured/`: second pre-registration, never measured (the key changed first), and the rule and effects of the blind sign sheet, with the answers. The sheet itself (thumbnails from BL images) and the control key are not published.
- `v3/`: third pre-registration and the one measurement that passed (M = 0.8615), the clear copy readings, the arbitration, the result, and `CSP-521-RAPPROCHEMENT.md` (written after the measure).
- `fable-sources/`: Fable 5.2's answer as received (alphabet, key proposal, corrections, reading, observations, tests); `007-OBSERVATIONS-VIGNETTES.md` is Fable's remarks on the thumbnails it saw, text only.

Manifest paths (`PREREG-v3.sha256`, `AVANT-MESURE.sha256`, `PREREG-v2.sha256`, `PREREG.sha256`) are those of the original working folder (for example `../LECTURE-v3.md`, `fable-sources/...`, `../prereg-v2/...`); the files themselves are here under the sub-folders above, byte for byte. Hash with `shasum -a 256 <file>`.

Measure command (v3), from `v3/`:
`python3 -I measure_v2.py DECHIFFREMENT-v3.json CLAIR-CONSENSUS.json EQUIVALENCES.tsv KEY-v3.json 200 20261205102`
The measurement is not to be repeated as a new test: the clear copy has been read and the thresholds were frozen. Re-running it only reproduces the stored result.
