# olvera1876: General Rafael Olvera, Colonel A. F. Valle, and Minister Ignacio Mejía, Querétaro, May–June 1876 (Catalogue #13042)

Status: **in progress** (read in part: 288/312 cipher tokens decoded verbatim = 92.3%, 78/104 cipher words read cleanly [75.0%] with 26 holes [18 open codes, 6 marked words, 2 garbled words on p. 179, L17], `0.0%` unmarked diff in `docs/_replay.py`; 5,000-trial Spanish trigram permutation control on the 24 letter codes: `Z = +13.28`, `0/5000`, `p < 0.00020`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11355`, PDF pp. 161, 178, 179, via Memórica México.
- **Image conditions:** Clean 220 DPI renders of all three sheets; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository. One token on p. 179 (`L19`, after `5-13-26-14-26-`) has lost its first figure to a filing hole (`[*]4`) and is transcribed as `?`; 14 = *n* fits (*vienen armas*).

## Cipher System, Shared Key & Prior Work
- **Shared key (`targets/rocha1873`, Andrew Beling, PR #4341, 27 Dec 2026):** Reversed-alphabet numerical monoalphabetic substitution (`1=z .. 28=a`, with 24 attested letter codes including `17=ll` and `23=c`) combined with an alphabetical nomenclator (`29..308`). Applying `targets/rocha1873`'s key values (`23=c`, `148=la`, `150=los`, `229=que`, `253=se`, plus `121=fuerza` inferred in `rocha1873` from `targets/garcia1873` and independently confirmed here by *"la fuerza que he visto ... pues no tiene ni aspecto de fuerza regularizada"*) directly decodes the previously open phrases, including *"de los dragones"*, *"que trabaja sin descanso"*, *"se [149] dieron al Gral. Olvera"*, and *"que se las lleve atendidos los Informes"*.
- **Earlier project note (23 Dec 2026):** The project (`bourdeau`) noted this key on 23 December 2026 (`catalogue.json` `#13042`, `vetting.key_held`, partial screening draft); `first_break` is `false`.
- **Additional nomenclator word codes attested in `olvera1876` (6):** `29=al`, `64=coronel` (corroborated verbatim by Mejía's clear reply on p. 161: *"Los dragones del coronel Reyes"*), `76=de`, `95=el`, `127=Gral.`, `308=una`.
- **Sheet slips & open codes:** On p. 178 (`L10`), the sheet writes `129` in `76 129 95 enemigo` (*"antes de [que] el enemigo"*), a one-digit slip for `229=que`; `129` is kept in `transcription.txt`, left unmapped in `key.tsv`, and bracketed as `[que]` in `reading.md`. On p. 179 (`L17`), the 16-token run `9 22 9 26 9 26 36 16 12 18 27 8 2 28 8 26` mechanically decodes to `rgrere [36] mplbs y a se` (likely garbled transmission of *"regrese ..."*) and is counted as 2 holes rather than claimed as clean Spanish. Thirteen open codes (`25, 60, 77, 98, 99, 110, 129, 149, 158, 161, 252, 285, 304`) plus one token cut by a filing hole (`?`) remain unmapped.
- **Slips found in the review (29 December 2026):** p. 179 has `36` for `26` in *[e]ntrevista* (L14) and in L17, and `4` for `8` in *exi[s]te* (L15) and *[s]in* (L16). In L17 `27` may be `28`. The other signs of the three pages were compared with the scan and are equal.
- **A clear word under the cipher:** in his draft on p. 179 Mejía first wrote *inteligencia de* in clear, struck it out and put the figures after it. This confirms the key from outside the cipher.
- **Mejía's cipher reply on p. 179:** The 31-token cipher passage at the bottom of p. 179 decodes 100% verbatim to *"inteligencia de Olvera con Martínez"* (with `23=c` in both *inteligencia* and *con*, and `1=z` in *Martínez*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 24 letter values (`1..28`) evaluated on the 259 letter tokens (261 decoded characters) of `#13042`: real = `-9.2040`, null = `-9.8073 ± 0.0454` (max `-9.4923`), **`Z = +13.28`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- eleven word codes without a value (`25, 60, 77, 99, 110, 149, 158, 161, 252, 285, 304`; 17 places) - blocker: workable; other texts in the key of rocha1873 may give them.
- the passage of 16 numbers in L17 - blocker: workable; not understood.
- six words with a wrong or lost figure - blocker: illegible; the slips stand on the only sheets.

## Escalation
- [x] siblings: rocha1873 has the same key; garcia1873 gives the clear text of the same message.
- [x] clear-pages: the clear replies of Mejía on pp. 161 and 179 fit.
- [x] known-keys: rocha1873 (Andrew Beling) applied.
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] key-rebuild: the eleven word codes.
- [ ] retry: L17.
- [x] Matched `targets/rocha1873` (Andrew Beling) and noted the project's 23 Dec 2026 key (`first_break: false`).
- [x] Re-checked all three pages (`11355` pp. 161, 178, 179), added all missing p. 179 cipher passages, and corrected `23=c`.
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff, 288/288 mapped units exact) and 5,000-trial Spanish trigram permutation control (`Z = +13.28`, `0/5000`).
