# olvera1876: General Rafael Olvera, Colonel A. F. Valle, and Minister Ignacio Mejía, Querétaro, May–June 1876 (Catalogue #13042)

Status: **in progress** (read in part: 292/312 cipher tokens decoded verbatim = 93.6%, 82/104 cipher words read cleanly [78.8%] with 22 holes [18 open/obscured codes, 2 marked words, 2 garbled words on p. 179 L9–10], `0.0%` unmarked diff in `docs/_replay.py`; 5,000-trial Spanish trigram permutation control on the 24 letter codes: `Z = +13.58`, `0/5000`, `p < 0.00020`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11355`, PDF pp. 161, 178, 179, via Memórica México.
- **Image conditions:** Clean 220 DPI renders of all three sheets; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository. One token on p. 179 (`L19`, after `5-13-26-14-26-`) has its first digit obscured by an ink blot (`[*]4`) and is transcribed as `?`.

## Cipher System, Shared Key & Prior Work
- **Shared key (`targets/rocha1873`, Andrew Beling, PR #4341, 27 Dec 2026):** Reversed-alphabet numerical monoalphabetic substitution (`1=z .. 28=a`, with 24 attested letter codes including `17=ll` and `23=c`) combined with an alphabetical nomenclator (`29..308`). Applying `targets/rocha1873`'s key values (`23=c`, `148=la`, `150=los`, `229=que`, `253=se`, plus `121=fuerza` inferred in `rocha1873` from `targets/garcia1873` and independently confirmed here by *"la fuerza que he visto ... pues no tiene ni aspecto de fuerza regularizada"*) directly decodes the previously open phrases, including *"de los dragones"*, *"que trabaja sin descanso"*, *"se [149] dieron al Gral. Olvera"*, and *"que se las lleve atendidos los Informes"*.
- **Earlier project note (23 Dec 2026):** The project (`bourdeau`) noted this key on 23 December 2026 (`catalogue.json` `#13042`, `vetting.key_held`, partial screening draft); `first_break` is `false`.
- **Additional nomenclator word codes attested in `olvera1876` (6):** `29=al`, `64=coronel` (corroborated verbatim by Mejía's clear reply on p. 161: *"Los dragones del coronel Reyes"*), `76=de`, `95=el`, `127=Gral.`, `308=una`.
- **Sheet slips & open codes:** On p. 178 (`L10`), the sheet writes `129` in `76 129 95 enemigo` (*"antes de [que] el enemigo"*), a one-digit slip for `229=que`; `129` is kept in `transcription.txt`, left unmapped in `key.tsv`, and bracketed as `[que]` in `reading.md`. On p. 179 (`L17`), the 16-token run `9 22 9 26 9 26 26 16 12 18 27 8 2 28 8 26` mechanically decodes to `rgrere emplbs y a se` (likely garbled transmission of *"regrese ..."*) and is counted as 2 holes rather than claimed as clean Spanish. Thirteen open codes (`25, 60, 77, 98, 99, 110, 129, 149, 158, 161, 252, 285, 304`) plus one ink-blot-obscured token (`?`, 20 occurrences total) remain unmapped.
- **Mejía's cipher reply on p. 179:** The 31-token cipher passage at the bottom of p. 179 decodes 100% verbatim to *"inteligencia de Olvera con Martínez"* (with `23=c` in both *inteligencia* and *con*, and `1=z` in *Martínez*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 24 letter values (`1..28`) evaluated on the 263 letter tokens (265 decoded characters) of `#13042`: real = `-9.1894`, null = `-9.8073 ± 0.0455` (max `-9.4870`), **`Z = +13.58`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- 13 unmapped nomenclator/slip codes (`25, 60, 77, 98, 99, 110, 129, 149, 158, 161, 252, 285, 304`) and 1 obscured token (`?`) — 20 token occurrences total — plus the garbled 16-token run on p. 179 (`L17`) remain open.

## Escalation
- [x] Matched `targets/rocha1873` (Andrew Beling) and noted the project's 23 Dec 2026 key (`first_break: false`).
- [x] Re-checked all three pages (`11355` pp. 161, 178, 179), added all missing p. 179 cipher passages, and corrected `23=c`.
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff, 292/292 mapped units exact) and 5,000-trial Spanish trigram permutation control (`Z = +13.58`, `0/5000`).
