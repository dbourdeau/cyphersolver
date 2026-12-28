# olvera1876: General Rafael Olvera, Colonel A. F. Valle, and Minister Ignacio Mejía, Querétaro, May–June 1876 (Catalogue #13042)

Status: **in progress** (read in part: 234/251 cipher tokens decoded verbatim = 93.2%, 61/61 decoded words exact = 100.0%, 0.0% unmarked diff, 17 open nomenclator word-code occurrences; 5,000-trial Spanish trigram permutation control on the 23 letter codes: `Z = +14.41`, `0/5000`, `p < 0.00020`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11355`, PDF pp. 161, 178, 179, via Memórica México.
- **Image conditions:** Clean 220 DPI renders of all three sheets; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Reversed-alphabet numerical monoalphabetic substitution (`1=z .. 28=a`, with 23 attested single-letter codes) combined with higher-numbered nomenclator word codes (`29..308`).
- **Confirmed nomenclator word codes (8):** `29=al`, `64=coronel` (independently corroborated verbatim by Minister Mejía's clear reply on p. 161: *"Los dragones del coronel Reyes"*), `76=de`, `95=el`, `127=Gral.`, `129=que`, `148=la`, `308=una`.
- **Open nomenclator word codes (17 occurrences across 12 codes):** `60, 77, 99, 110, 121, 150, 158, 161, 229, 252, 285, 304` are left honestly unmapped in `key.tsv` and bracketed by code number in `reading.md`.
- **Mejía's cipher reply on p. 179:** The 31-token cipher passage in Minister Ignacio Mejía's reply at the bottom of p. 179 decodes 100% verbatim to *"inteligencia de Olvera con Martínez"*, confirming `1=z` and validating the full reversed-alphabet key.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 23 single-letter plaintext values (`1..28`) evaluated on the 217 letter tokens of `#13042`: real = `-9.1309`, null = `-9.8149 ± 0.0475` (max `-9.4736`), **`Z = +14.41`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- 12 low-frequency nomenclator word codes (`60, 77, 99, 110, 121, 150, 158, 161, 229, 252, 285, 304`; 17 occurrences total) remain open; all 23 letter codes and 8 core nomenclator words are fully recovered and verified.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/bandala1876`, PRs, and issues (confirmed distinct from `targets/bandala1876`; no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_11355.pdf` and recorded URLs and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff, 234/234 mapped units exact) and 5,000-trial Spanish trigram permutation control (`Z = +14.41`, `0/5000`).
