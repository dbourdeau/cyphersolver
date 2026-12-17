# obregon1916_calles (Catalogue #5774)

Status: read (5 of 5 cipher words exact, 100.0%; 29 of 29 cipher groups exact, 0 holes).

## Document
- **Archive & shelfmark:** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 81, fol. 35 (UNM Digital Repository item 507, page 35).
- **Date & route:** 10 May 1916, Ciudad Juarez, Chihuahua -> Agua Prieta, Sonora.
- **Correspondents:** General Alvaro Obregon (Secretary of War and Marine) to General Plutarco Elias Calles.
- **Source PDF:** `unm_fapecft_507.pdf` (`16,567,564` bytes, `94` pages, SHA-256 `e8a5baee79318c9c0b8c084ffaa5e9fb922c784bdbc58e8f6e25163dd76772f6`).
- **Sources and rights:** The original is held by FAPECFT (Fondo Álvaro Obregón, inv. 81, fol. 35). The University of New Mexico facsimile names FAPECFT as rights holder under CC BY-NC-ND 4.0. The scan is linked, not copied.

## Cipher System & Key (`LFVC`)
Four-band 01-indexed shifted-alphabet numerical substitution (29 two-digit groups, 24 distinct, range `01..95`):
- Band 1 (`01..26`): `A-Z` starting at `L` (`01=L .. 26=K`)
- Band 2 (`27..52`): `A-Z` starting at `F` (`27=F .. 52=E`)
- Band 3 (`53..78`): `A-Z` starting at `V` (`53=V .. 78=U`)
- Band 4 (`79..99`): `A-Z` starting at `C` (`79=C .. 99=W`; `00` does not occur)

Code `52` in Run 1 decodes to `E` (`parquE`), proving `01`-indexed band boundaries (`27..52`) rather than `00`-indexed (`KEUB`, where `52=U` gives `parquU`).

## Sibling-Key Reconciliation & Prior-Art Audit
Table `LFVC` was recovered blindly from Training (`R02`, 16 tokens) alone before inspecting sibling folders, then reconciled against all 12 published 1916-1920 FAPECFT four-row tables on `upstream/main` (plus `pesqueira1917` and staging folders `carranza1916-fapecft`, `gonzalez1916-fapecft`):

| Target | Table | Source / PR | Match with `#5774` (`LFVC`) |
|---|---|---|---|
| `carranza1916` | `BZBK` | PRs `#1857`, `#1883` | Distinct |
| `gonzalez1916` | `QJSV` | PRs `#1845`, `#1883` | Distinct |
| `castro1916` | `UTLH` | PR `#1861` | Distinct |
| `millan1916` | `ZFLH` | PR `#1861` | Distinct |
| `pablogonzalez1916` | `JKGM` | PR `#1861` | Distinct |
| `pesqueira1916` | `CEED` | PR `#1861` | Distinct |
| `trevino1916` | `RBHD` | PR `#1861` | Distinct |
| `murguia1916` | `OHQT` | PR `#1883` | Distinct |
| `estrada1916` | `RDTU` | PR `#1883` | Distinct |
| `villarreal1920` | `COEN` | PR `#1883` | Distinct |
| `zertuche1920` | `DTOR` | PR `#1883` | Distinct |
| `calles1916` (`#5771`, inv. 81 fol. 8) | `ZZZR` | PR `#1902` | Distinct |
| `pesqueira1917` | `EMCK` | 1917 FAPECFT | Distinct |
| `obregon1916_calles` (`#5774`, inv. 81 fol. 35) | `LFVC` | This folder | Target |

- **Open PR / Prior-Art Audit:** Open PR `#1893` (77 files) and issue `#1885` (`akmathes`, 11 IDs `5507..5785`) do not contain `#5774` or `LFVC`. PRs `#1861`/`#1883` (`CraigVG`) reserved `#5774` as a held-out test for `#5771`'s `ZZZR` without reading `#5774`. PR `#1902` (`targets/calles1916/NOTES.md` and `known_tables.py`, Craig Vander Galien, 11 Dec 2026) already named `LFVC` as the table of `#5774` without publishing a transcription, key file, reading, translation, or target folder. Remaining unsolved May 1916 FAPECFT catalogue incipits (`#5652`, `#5661`, `#5761`, `#5785`, `#5893`) do not decode under `LFVC`. Offline print works (Fabela, *Documentos historicos* XII; Narvaez 2019) remain unchecked.

## Reading & Accounting
- **Cipher tokens:** `29 / 29` exact (`100.0%`), `0` telegraph slips, `0` transcription corrections.
- **Cipher words:** `5 / 5` exact (`falta`, `de`, `parque`, `para`, `remitirselos`; `100.0%`, `0` holes).
- **Spanish text:** `Quedo enterado su mensaje ayer, transcribiéndome el del General Estrada, relativo falta de parque. Como usted conoce bien la situación en este respecto, será preciso esperar algunos dias para remitírselos. Afectuosamente.`
- **English translation:** `I acknowledge receipt of your message of yesterday, transcribing to me that of General Estrada regarding lack of ammunition. As you know well the situation in this respect, it will be necessary to wait a few days to send them to you. Affectionately.`

## Pre-Registered Holdout & Exhaustive 26^4 Controls
- **Split:** Clean line/run boundary (`Training = R02`, 16 tokens; `Holdout = R01`, 13 tokens), stamped before cryptanalysis via DigiCert RFC 3161 (`PRE_DECODE_SPLIT_SHA256SUMS.txt.tsr`).
- **One-shot holdout (`verification/RESULT_v1.json`):** `lex score 0.8462; controls best 0.9231, mean 0.0946 (z = 4.81); 2/9999 controls at or above; bar 1.2231 -> NOT VALIDATED`. On 13 letters (`faltadeparque`), 11/13 letters (`falta` + `parque`) are covered (`0.8462`), while 1 of 9,999 shuffles reached `0.9231`, making `bar = best + 0.30 = 1.2231 > 1.0`. The verdict `NOT VALIDATED` is reported verbatim and Holdout was not re-run.
- **`docs/_validate.py`:** Returns `verdict: too short` (`29 < 40` tokens, exit 0).
- **Pure-stdlib exhaustive 26^4 control suite (`reproduce_controls.py --full`):**
```text
Target: obregon1916_calles (#5774), N=29 (R01=13, R02=16), V=24
01-indexed LFVC: R01='faltadeparque' (bg=-2.3385) | R02='pararemitirselos' | 00-indexed KEUB R01='faltadeparquu' (bg=-2.5725, 52=E vs U)
Exhaustive 26^4 (456,976) on R02 (Training, 16): LFVC rank 1/456976 (bg=-2.1586; #1=LFVC -2.1586)
Exhaustive 26^4 (456,976) on R01 (Holdout, 13):  LFVC rank 3/456976 (bg=-2.3385; #1=LFVQ -2.3073)
Exhaustive 26^4 (456,976) on R01+R02 (Full, 29): LFVC rank 1/456976 (bg=-2.2386; #1=LFVC -2.2386)
Full-telegram shuffled refit (n=200, exact 26^4): mean=-3.0752 sd=0.1715 max=-2.6093 z=4.88 ge=0/200
Within-row shuffled refit    (n=200, exact 26^4): mean=-3.0628 sd=0.1657 max=-2.6384 z=4.98 ge=0/200
20 period-matched 1916 Spanish controls (N=29, exact 26^4): bg mean=-2.4467 sd=0.2167, exact_key_rec=14/20
reproduce_controls: OK (21.51s)
```

## Reading Check Output (`docs/_check_reading.py obregon1916_calles`)
```text
marginal       0.5  1/2 sentences  holes 0.1  es reading  tr=y  decryption.txt
marginal       0.5  1/2 sentences  holes 0.1  es reading  tr=y  reading.md
target: clean share 0.5, worst 5774 0.5, shapes {'reading': 1}, translated 1/1
```

## Transcription doubts
- none: all 29 two-digit groups on folio 35 are crisp typewriter print with 0/29 Pass A vs Pass B discrepancies and 29/29 exact key matches; the clear-text letter `d` in `el del Gene-` is faint but legible on the 400 DPI scan, and six digits misread in the low-resolution catalogue vetting note (21/33/77/16/05/58) were settled directly on the 400 DPI 3x audit plate.
