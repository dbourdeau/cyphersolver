# carranza1916: Venustiano Carranza and Alvaro Obregon (2 and 4 May 1916, Catalogues #5527 and #5653)

Status: read in part (179/194 = 0.9227 cipher words exact, `15` marked words, as `docs/_replay.py` counts them; 0 unread holes). Document 1 (`#5527`): 147/161 (`0.9130`, `read in part`, `14` marked slip/omission words). Document 2 (`#5653`): 32/33 (`0.9697`, `read`, `1` marked slip word). In `replay.json`, `966/980` cipher units (`98.6%`) decode verbatim (`14` marked units, `0` unmarked, `0` dropped, `0` unread). The pure 4-band algebraic key `(B, Z, B, K)` was recovered from `#5527` alone under strict cross-document quarantine, frozen with a Layer-1 DigiCert RFC 3161 timestamp before `#5653` was downloaded, and validated one-shot on unseen `#5653` (`tools/holdout/measure.py`: `lex = 0.7018`, `z = +15.83`, `p = 0.0001`, `0/9,999` controls, `VALIDATED`; `tools/holdout/check.py`: `result: valid`), `docs/_validate.py` (`verdict: pass`, score `-2.229`), and an exhaustive `26^4 = 456,976`-key matched 4-cycle control proof (`z = +16.82` to `+30.81`, `0/1,000`, `p = 0.001`).

## Archival Sources and Adjacent-Folio Vetting

- **Document 1 (`#5527`, Training):** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 73, fols. 42-44, UNM Digital Repository item 499 (`unm_fapecft_499.pdf`, `12,000,244` bytes, `49` pages, SHA-256 `c8e9f35ad8088885e2c0e1f147b03f9d22a8dcc0e1c4885ed771a00dd7b14610`). Adjacent leaves `fols. 39-41` and `45-47` were rendered at 300 DPI and inspected visually: all are unrelated clear telegrams, and `fols. 42-44` carry no contemporary clerk decipherment (`plaintext.location: ["none"]`, `attack: "ciphertext-only"`).
- **El Colegio de Mexico Parallel Copy (`#5527`):** Inspected `fce_0011_0073.pdf` (`12,343,183` bytes, `49` pages, SHA-256 `ae3f23e8e642b42654299764e4a464954fd4bdd17170befd753195f61c250474`, from `https://repositorio.colmex.mx/pdf_viewer/m039k697f?locale=es#page=42`) at 300 DPI and 20x side-by-side (`reports/colmex_vs_unm_comparison.png`). It is an unwatermarked parallel digitization of the exact same received Ciudad Juarez copy (FAPECFT inv. 73, fols. 42-44, identical page geometry), independently confirming `35` (`han`) on fol. 42 L1, `45` (`preciso`) on fol. 43 L7, marginal overtype `99` (`e`) on fol. 43 L17-18, and all remaining received wire/encoding slips.
- **Document 2 (`#5653`, Quarantined Holdout):** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 75, fols. 35-36, UNM Digital Repository item 501 (`unm_fapecft_501.pdf`, `18,328,451` bytes, `96` pages, SHA-256 `7b6e986cf7bea79e59335fbb67c84b1b4a45325d7217874663dcd96c80824e54`), downloaded only after Layer-1 DigiCert RFC 3161 key freeze (`Dec 11 10:06:54 2026 GMT`). Scope is strictly Obregon's independent coded addendum after the closed quotation of Luis Gutierrez's embedded report on f. 35 (whose clear original is on ff. 83-88). Adjacent leaves `fols. 33-34` and `37-38` contain no contemporary decipherment for Obregon's addendum (`plaintext.location: ["none"]`).

## Historical Context

During the May 1916 Ciudad Juarez / El Paso conferences between Secretary of War General Alvaro Obregon and U.S. Army Chief of Staff General Hugh L. Scott over the Punitive Expedition, First Chief Venustiano Carranza wired Obregon on 2 May 1916 (`#5527`) relaying Eliseo Arredondo's assurance from Washington that Scott was authorized to negotiate U.S. troop withdrawal, instructing Obregon to propose a maximum 15-day gradual withdrawal schedule so Constitutionalist forces could garrison vacated border positions, insisting on a formal written record (*acta*), and introducing envoys Lic. Amador and Lic. Samuel Belden. Two days later (`#5653`, 4 May 1916), Obregon forwarded General Luis Gutierrez's Chihuahua battlefield report with a private coded addendum warning Carranza not to show the report to General Scott because the anti-bandit campaign in Chihuahua had been a failure that would embarrass Mexico before the U.S. government, while noting that Scott had offered him a report on General Pershing's operations.

## Cipher Mechanism

Mexican Constitutionalist 4-band shifted-alphabet numerical substitution cipher (`carranza1915` family), using all 100 two-digit codes `01-99` plus `00` (= `100`):

- Band 1 (`01-26`): starts at `B` (`01=b, ..., 25=z, 26=a`)
- Band 2 (`27-52`): starts at `Z` (`27=z, 28=a, ..., 52=y`)
- Band 3 (`53-78`): starts at `B` (`53=b, ..., 77=z, 78=a`)
- Band 4 (`79-99, 00=100`): starts at `K` (`79=k, ..., 94=z, 95=a, ..., 99=e, 00=f`)

## Post-Freeze Transcription Corrections to `transcription.txt`

Frozen `transcription_5527.txt` (SHA-256 `b7bf5b2e...`), `transcription_5653.txt`, `key_v1.tsv`, and all files in `verification/` remain 100% untouched byte-for-byte. A 20x high-contrast pre-merge re-check (`reports/review_recheck_f42_f43.png`) identified two faint typewriter digits in `#5527` that were corrected in combined `transcription.txt` only:

1. **`fol. 43, line 7` (`es preciso`):** `15 46 99` -> `15 45 99` (`45 = r`, flat top bar of `5` confirmed at 20x -> `preciso` exact).
2. **`fol. 42, line 1` (`no se han`):** `04 36 95` -> `04 35 95` (`35 = h`, open-left bowl of `5` matching `fol. 42` reference `5`s and distinct from closed-left `6`s at 20x -> `han` exact).

## Apparatus of Marked Units and Telegraph/Encoding Slips (14 Marked Units across 15 Marked Words in `reading.md`)

All differences between mechanical key output and diplomatic Spanish are explicitly bracketed in `reading.md` (`0` silent, `0` dropped, `0` unread in `replay.json`):

### 1. Omitted Letters (Left Out in Encoding or Typing, Not 1-Digit Substitutions)
| Run | Doc | Folio | Mechanical | Diplomatic | Note |
|---|---|---:|---|---|---|
| D1_R01 | #5527 | 42 | `confrencias` | `conf[e]rencias` | Missing `e` in `conferencias` |
| D1_R11 | #5527 | 44 | `ua` | `u[n]a` | Missing `n` in `una` |
| D1_R12 | #5527 | 44 | `lienciado` | `li[c]enciado` | Missing `c` in `licenciado` |

### 2. Marginal Overtype / Extraneous Cipher Group
| Run | Doc | Folio | Received Code | Mechanical | Diplomatic | Note |
|---|---|---:|---|---|---|---|
| D1_R09 | #5527 | 43 | `99` | `e` | `se acercara [a] la linea` | Spurious marginal overtype `99` (`e`) typed below `06` at start of fol. 43 line 18; deleted with adjacent `[a]` bracket (`delm` -> `marked` in `replay.json`) |

### 3. Single-Code Substitutions (Telegraph / Encoding Slips)
| Run | Doc | Folio | Received -> Intended | Mechanical -> Diplomatic | Digit Distance |
|---|---|---:|---|---|---|
| D1_R07 | #5527 | 43 | `46 (s)` -> `36 (i)` | `ret[i]ren` | 1 (`4`->`3`) |
| D1_R08 | #5527 | 43 | `79 (k)` -> `69 (r)` | `reti[r]en` | 1 (`7`->`6`) |
| D1_R11 | #5527 | 44 | `42 (o)` -> `32 (e)` | `fu[e]rzas` | 1 (`4`->`3`) |
| D1_R11 | #5527 | 44 | `78 (a)` -> `70 (s)` | `americana[s]` | 1 (`8`->`0`) |
| D1_R12 | #5527 | 44 | `63 (l)` -> `65 (n)` | `asu[n]to` | 1 (`3`->`5`) |
| D1_R12 | #5527 | 44 | `42 (o)` -> `43 (p)` | `[p]ara` | 1 (`2`->`3`) |
| D1_R12 | #5527 | 44 | `64 (m)` -> `63 (l)` | `l[l]evando` | 1 (`4`->`3`) |
| D1_R12 | #5527 | 44 | `97 (c)` -> `95 (a)` | `[a]` | 1 (`7`->`5`) |
| D1_R12 | #5527 | 44 | `43 (p)` -> `53 (b)` / `26 (a)` -> `36 (i)` | `tam[b][i]en` | 1 (`4`->`5`), 1 (`2`->`3`) |
| D1_R12 | #5527 | 44 | `70 (s)` -> `72 (u)` | `[u]tilice` | 1 (`0`->`2`) |
| D1_R12 | #5527 | 44 | `42 (o)` -> `32 (e)` | `s[e]rvicios` | 1 (`4`->`3`) |
| D2_R04 | #5653 | 35 | `75 (x)` -> `76 (y)` | `[y] nos pondriamos` | 1 (`5`->`6`) |

## Pre-Registered Cross-Document Holdout and Statistical Validation

1. **Layer-1 Pre-Holdout Key Freeze:** `protocol/key_v1.tsv` (`B, Z, B, K`), `transcription_5527.txt`, `lexicon_v1.txt`, and training-only calibration were hashed in `verification/PRE_HOLDOUT_SHA256SUMS.txt` and stamped via DigiCert RFC 3161 (`Dec 11 10:06:54 2026 GMT`, `openssl ts -verify -> Verification: OK`) before `#5653` was downloaded.
2. **Layer-2 One-Shot Cross-Document Holdout (`verification/RESULT_v1.json`):** `MANIFEST_v1.sha256` was frozen with DigiCert RFC 3161 and evaluated one-shot by `tools/holdout/measure.py` on unseen `#5653` (`171` tokens, `8` runs): `lex = 0.7018` vs 9,999 shuffled-key controls (`mean = 0.0706`, `best = 0.2398`, `z = +15.83`, `p = 0.0001`, `0/9,999` at or above, `VALIDATED`). `tools/holdout/check.py carranza1916` returned `result: valid`.
3. **Repository Validation and Exhaustive 456,976-Key Proof:** `docs/_validate.py carranza1916` returned `verdict: pass` (score `-2.229`) on all 980 tokens; `--control` returned `verdict: fail`. Exhaustive enumeration of all `26^4 = 456,976` 4-band keys proves `BZBK` is global `#1` on both `#5527` and combined `#5527 + #5653`. Across 1,000 matched 4-cycle negative controls: token-order shuffle `z = +23.21` (`o2`) / `+30.81` (`o5_ns`), 81-code label permutation `z = +16.82` (`o2`) / `+29.88` (`o5_ns`), `0/1,000` (`p = 0.001`).
4. **Reading Audit (`docs/_check_reading.py`):** Moving the English apparatus table out of `reading.md` into `NOTES.md` allows `docs/_check_reading.py` to evaluate `reading.md` directly as Spanish prose (`shape: reading`). Any residual hole rate in `reading.md` comes solely from in-word `[...]` slip brackets splitting words (`conf[e]rencias` -> `conf` + `rencias`).

## Remaining gaps

- 15 marked telegraph/encoding slip and omission words across `#5527` (14 words) and `#5653` (1 word) - blocker: needs-physical-access; both UNM/FAPECFT (`id/499`) and El Colegio de Mexico (`fce_0011_0073.pdf`) digitize the same received Ciudad Juarez copy (FAPECFT inv. 73), so distinguishing encoding omissions from telegraph wire errors requires physical access to Carranza's outgoing Mexico City draft.

## Transcription doubts

- second digit of `35` (fol. 42 line 1, `no se han`) - read: `35` = h, giving `han`; checked: image, decode, transcription; doubtful, faint. At 400 dpi on UNM 499 p. 42 (PR #1857 review, 11 Dec 2026) the digit is an open-left bowl like the `5` of `95` beside it, not a closed-left `6`; the first reading, `36` (i), would give `ian`, not `han`; the Colmex copy of the same received telegram shows the same digit.
- `45` (fol. 43 line 7, `es preciso`) - read: `45` = r; checked: image, decode, transcription; flat top bar of the `5` at 20x, the decode gives `preciso`, and the Colmex copy agrees.
- marginal `99` (fol. 43 lines 17-18, typed below `06`) - read: `99` = e, a spurious overtype, deleted with the adjacent `[a]`; checked: image, decode, transcription; seen at 20x on UNM and on the Colmex copy; the sentence reads without it.
- none: otherwise, because the dual independent blind transcription agreed on 809 of 809 tokens for `#5527` and 171 of 171 for `#5653`, and 12.5x pre-decode audit plates (`reports/pre_decode_audit_5527.png`, `reports/pre_decode_audit_5653.png`) locked the frozen files before any cryptanalysis.

## Escalation

- [x] siblings: adjacent folios `fols. 39-41, 45-47` in UNM item 499 and `fols. 33-34, 37-38` in UNM item 501 checked visually; no contemporary decipherment found. El Colegio de Mexico parallel copy (`fce_0011_0073.pdf`) inspected at 20x and confirmed to be an unwatermarked scan of the same received copy.
- [x] clear-pages: clear Spanish telegram headers, framing, and signatures transcribed verbatim alongside all 21 coded runs.
- [x] known-keys: existing Mexican 1911-1917 repository keys tested on `#5527` (none matched verbatim; `carranza1915` identified the 4-band shifted-alphabet family).
- [x] print: catalogue `#5527` and `#5653` vetting records no prior decipherment in print or online. Write-up check, 11 Dec 2026: a web search for a clear text of the 2 May telegram (15-day period, *acta*, Amador, Belden) found general accounts only; the Libro Rojo instructions the catalogue names are dated 6 May, not 2 May.
- [x] key-rebuild: 4-band shifts `(B, Z, B, K)` recovered from `#5527` alone and verified one-shot on quarantined `#5653`.
- [x] retry: pure algebraic 4-band key verified with `docs/_replay.py --check`, `docs/_validate.py`, `tools/holdout/check.py`, and exhaustive 456,976-key matched controls.
