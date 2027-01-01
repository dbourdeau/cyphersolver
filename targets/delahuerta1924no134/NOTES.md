# Adolfo de la Huerta to Gen. Nabor A. Ojeda (No. 134, 22 February 1924)

**Status:** read in part (`15/19` sure cipher words = `78.9%`; `98/100` cipher tokens decoded mechanically by the exact 3×10 homophonic coordinate table; ciphertext-only first break, Catalogue `11463`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document

- **Archive:** FAPECFT, Archivo Plutarco Elías Calles (El Colegio de México), `MX CM_CFCE_0020_0810`, PDF p. 28 (Estación Radio en Torreón, Coah., intercept report no. 3, 24 February 1924, sheet `(2)`).
- **Route:** Adolfo de la Huerta (Frontera, Tabasco) → General Nabor A. Ojeda (Tuxtepec, Oaxaca, vía radio Oaxaca), message no. 134, 22 February 1924.
- **Indicator:** `A 101. Stop.` followed by 100 dot-separated two-digit groups, closing in clear: `Saludolo afectte. El Jefe Sup de la Rev. Adolfo de la Huerta.`

## System and Key (`A 101`)

The cipher is a **3-row × 10-column homophonic coordinate table** using two tens-digit prefixes per row and a shared 10-digit column permutation (`3, 0, 9, 7, 2, 5, 1, 4, 8, 6`):

| Slot | Units digit | Row 0 (`3x`, `9x`) | Row 1 (`1x`, `8x`) | Row 2 (`2x`, `7x`) |
|---:|---:|:---:|:---:|:---:|
| 0 | `3` | **A** (`33, 93`) | **K** (`13, 83`) | **U** (`23, 73`) |
| 1 | `0` | **B** (`30, 90`) | **L** (`10, 80`) | *(unused)* |
| 2 | `9` | **C** (`39, 99`) | **M** (`19, 89`) | **V** (`29, 79`) |
| 3 | `7` | **D** (`37, 97`) | **N** (`17, 87`) | **X** (`27, 77`) |
| 4 | `2` | **E** (`32, 92`) | **O** (`12, 82`) | *(unused; `22` slip for `32/92`)* |
| 5 | `5` | **F** (`35, 95`) | **P** (`15, 85`) | **Z** (`25, 75`) |
| 6 | `1` | **G** (`31, 91`) | **Q** (`11, 81`) | *(unused)* |
| 7 | `4` | **H** (`34, 94`) | **R** (`14, 84`) | *(unused)* |
| 8 | `8` | **I** (`38, 98`) | **S** (`18, 88`) | *(unused)* |
| 9 | `6` | **J** (`36, 96`) | **T** (`16, 86`) | *(unused)* |

This explains why prior searches for four shifted-alphabet two-digit bands (`01–26`, `27–52`, `53–78`, `79–04`) failed and why 91/100 tokens carry tens digits in `{1, 3, 8, 9}` with zero values in `00–09` or `40–72` (aside from the single slip `47`).

## Statistical Control

`control.py` evaluates the exact 98 mechanically decoded letters under a Spanish 4-gram log-probability model built strictly from the repository's shared lexicon (`lang/lexicons/es.json.gz`, zero target-specific terms):

- **Real key score:** `-10.97908` nats/4-gram.
- **5,000 random 10-column permutations of the same 3×10 structure:** mean `-16.704628`, sd `0.444306`, max `-13.805783`, **`z = +12.89`**, **`0/5,000`** ties (`p = 0.0002`).
- **5,000 random bijections on the row-collapsed 22-symbol stream:** mean `-16.93868`, sd `0.272954`, max `-14.629756`, **`z = +21.83`**, **`0/5,000`** ties (`p = 0.0002`).

## Transcription doubts

- the 100 typed groups (all six lines) - read: as in `ciphertext.txt`; checked: image, decode; all tokens on `MX CM_CFCE_0020_0810` PDF p. 28 were inspected at 400 DPI (`cfce_0810_p28_cipher_400dpi.png`) and are crisp and unambiguous.
- Pos 3 (`47`, after `32.88` `ES`) - read: `47`; checked: image, decode; clearly typed `47` on the Torreón radio intercept sheet; tens digit `4` does not belong to the `{1,8,2,7,3,9}` row-prefix set and is left unmapped (`[47]`).
- Pos 46–47 (`82.82` in `COONTINGENTES`) - read: `82 82`; checked: image, decode; clearly typed doubled `82` (`OO`), a radio/typing stutter for `contingentes`.
- Pos 63 (`22` in `11.73.22` = `QU[22]`) - read: `22`; checked: image, decode; clearly typed `22`, a single-digit row-prefix slip for `32`/`92` (`E` in column 2) in `que`.

## Remaining gaps

- Opening token `47` (`es[47]`), toponym `92.77.98.39.12` (`EXICO` after `SANTA`), and the two radio/typing slips (`coontingentes`, `qu[22]`) - blocker: needs-physical-access (only the Torreón radio intercept copy is available; the original Frontera outgoing draft or key files `0020_1061`–`0020_1067` are needed to verify whether `EXICO` is a garble or a local place name and to confirm `47`).

## Escalation

- [x] siblings: inspected adjacent pages 27 and 29 of `MX CM_CFCE_0020_0810` (p. 27 carries a separate letter-group cipher `G 102`; no second `A 101` wire on adjacent pages).
- [x] clear-pages: checked pp. 27–29 of `MX CM_CFCE_0020_0810`; no contemporary decipherment or gloss on the sheet.
- [x] known-keys: confirmed standard Mexican 4-row shifted tables (`huerta1920`, `rubionavarrete1913`) do not apply; Colmex key files `0020_1061`–`0020_1067` could not be fetched due to a site CAPTCHA, so the key was recovered ciphertext-only.
- [x] print: checked `PRIOR_ART.md`, Cyphersolver catalogue, and GitHub PRs; no prior publication found.
- [x] key-rebuild: recovered the exact 3×10 homophonic coordinate table (`{3,9}`, `{1,8}`, `{2,7}` × column order `3,0,9,7,2,5,1,4,8,6`) directly from ciphertext-only.
- [x] retry: verified all 100 digits at 400 DPI, ran mechanical replay (`replay.py`), and verified 5,000-trial non-circular controls (`control.py`).
