# carranza1916: Venustiano Carranza and Alvaro Obregon (2 and 4 May 1916, Catalogues #5527 and #5653)

Status: 100.0% of cipher words across both telegrams (195/195 cipher words, 0 unread holes) are deciphered under the pure 4-band algebraic key `(B, Z, B, K)`. Of the 195 cipher words, 178 (`91.3%`) match verbatim, and of the 980 combined cipher units (`809` in `#5527` + `171` in `#5653`), `965` (`98.5%`) decode verbatim (`15` marked units, `0` unmarked, `0` dropped, `0` unread in `replay.json`). The key was recovered from `#5527` alone under strict cross-document quarantine, frozen with a Layer-1 DigiCert RFC 3161 timestamp before `#5653` was downloaded, and validated one-shot on unseen `#5653` (`tools/holdout/measure.py`: `lex = 0.7018`, `z = +15.83`, `p = 0.0001`, `0/9,999` controls, `VALIDATED`; `tools/holdout/check.py`: `result: valid`), `docs/_validate.py` (`verdict: pass`), and an exhaustive `26^4 = 456,976`-key matched 4-cycle control proof (`z = +16.82` to `+30.81`, `0/1,000`, `p = 0.001`).

## Archival Sources and Adjacent-Folio Vetting

- **Document 1 (`#5527`, Training):** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 73, fols. 42-44, UNM Digital Repository item 499 (`unm_fapecft_499.pdf`, `12,000,244` bytes, `49` pages, SHA-256 `c8e9f35ad8088885e2c0e1f147b03f9d22a8dcc0e1c4885ed771a00dd7b14610`). Adjacent leaves `fols. 39-41` and `45-47` were rendered at 300 DPI and inspected visually: all are unrelated clear telegrams, and `fols. 42-44` carry no contemporary clerk decipherment (`plaintext.location: ["none"]`, `attack: "ciphertext-only"`).
- **Document 2 (`#5653`, Quarantined Holdout):** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 75, fols. 35-36, UNM Digital Repository item 501 (`unm_fapecft_501.pdf`, `18,328,451` bytes, `96` pages, SHA-256 `7b6e986cf7bea79e59335fbb67c84b1b4a45325d7217874663dcd96c80824e54`), downloaded only after Layer-1 DigiCert RFC 3161 key freeze (`Dec 11 10:06:54 2026 GMT`). Scope is strictly Obregon's independent coded addendum after the closed quotation of Luis Gutierrez's embedded report on f. 35 (whose clear original is on ff. 83-88). Adjacent leaves `fols. 33-34` and `37-38` contain no contemporary decipherment for Obregon's addendum (`plaintext.location: ["none"]`).

## Historical Context

During the May 1916 Ciudad Juarez / El Paso conferences between Secretary of War General Alvaro Obregon and U.S. Army Chief of Staff General Hugh L. Scott over the Punitive Expedition, First Chief Venustiano Carranza wired Obregon on 2 May 1916 (`#5527`) relaying Eliseo Arredondo's assurance from Washington that Scott was authorized to negotiate U.S. troop withdrawal, instructing Obregon to propose a maximum 15-day gradual withdrawal schedule so Constitutionalist forces could garrison vacated border positions, insisting on a formal written record (*acta*), and introducing envoys Lic. Amador and Lic. Samuel Belden. Two days later (`#5653`, 4 May 1916), Obregon forwarded General Luis Gutierrez's Chihuahua battlefield report with a private coded addendum warning Carranza not to show the report to General Scott because the anti-bandit campaign in Chihuahua had been a failure that would embarrass Mexico before the U.S. government, while noting that Scott had offered him a report on General Pershing's operations.

## Cipher Mechanism

Mexican Constitutionalist 4-band shifted-alphabet numerical substitution cipher (`carranza1915` family), using all 100 two-digit codes `01-99` plus `00` (= `100`):

- Band 1 (`01-26`): starts at `B` (`01=b, ..., 25=z, 26=a`)
- Band 2 (`27-52`): starts at `Z` (`27=z, 28=a, ..., 52=y`)
- Band 3 (`53-78`): starts at `B` (`53=b, ..., 77=z, 78=a`)
- Band 4 (`79-99, 00=100`): starts at `K` (`79=k, ..., 94=z, 95=a, ..., 99=e, 00=f`)

## Pre-Registered Cross-Document Holdout and Statistical Validation

1. **Layer-1 Pre-Holdout Key Freeze:** `protocol/key_v1.tsv` (`B, Z, B, K`), `transcription_5527.txt`, `lexicon_v1.txt`, and training-only calibration were hashed in `verification/PRE_HOLDOUT_SHA256SUMS.txt` and stamped via DigiCert RFC 3161 (`Dec 11 10:06:54 2026 GMT`, `openssl ts -verify -> Verification: OK`) before `#5653` was downloaded.
2. **Layer-2 One-Shot Cross-Document Holdout (`verification/RESULT_v1.json`):** `MANIFEST_v1.sha256` was frozen with DigiCert RFC 3161 and evaluated one-shot by `tools/holdout/measure.py` on unseen `#5653` (`171` tokens, `8` runs): `lex = 0.7018` vs 9,999 shuffled-key controls (`mean = 0.0706`, `best = 0.2398`, `z = +15.83`, `p = 0.0001`, `0/9,999` at or above, `VALIDATED`). `tools/holdout/check.py carranza1916` returned `result: valid`.
3. **Repository Validation and Exhaustive 456,976-Key Proof:** `docs/_validate.py carranza1916` returned `verdict: pass` on all 980 tokens. Exhaustive enumeration of all `26^4 = 456,976` 4-band keys proves `BZBK` is global `#1` on both `#5527` (`o2 = -2.3840`, margin `+0.5667`) and combined `#5527 + #5653` (`o2 = -2.4205`, `o5_ns = -1.9306`, margin `+1.9549`). Across 1,000 matched 4-cycle negative controls: token-order shuffle `z = +23.21` (`o2`) / `+30.81` (`o5_ns`), 81-code label permutation `z = +16.82` (`o2`) / `+29.88` (`o5_ns`), `0/1,000` (`p = 0.001`).

## Transcription doubts

- none: dual independent blind transcription agreed on 809/809 tokens for `#5527` and 171/171 tokens for `#5653` (100.0%), and 12.5x pre-decode audit plates (`reports/pre_decode_audit_5527.png` and `reports/pre_decode_audit_5653.png`) locked all visually sensitive digits prior to cryptanalysis and holdout evaluation (`0` post-decode digit edits).

## Escalation

- [x] siblings: adjacent folios `fols. 39-41, 45-47` in UNM item 499 and `fols. 33-34, 37-38` in UNM item 501 checked visually; no contemporary decipherment found.
- [x] clear-pages: clear Spanish telegram headers, framing, and signatures transcribed verbatim alongside all 21 coded runs.
- [x] known-keys: existing Mexican 1911-1917 repository keys tested on `#5527` (none matched verbatim; `carranza1915` identified the 4-band shifted-alphabet family).
- [x] print: catalogue `#5527` and `#5653` vetting records no prior decipherment in print or online.
- [x] key-rebuild: 4-band shifts `(B, Z, B, K)` recovered from `#5527` alone and verified one-shot on quarantined `#5653`.
- [x] retry: pure algebraic 4-band key verified with `docs/_replay.py --check`, `docs/_validate.py`, `tools/holdout/check.py`, and exhaustive 456,976-key matched controls.
