# Notes on mina1922 (CEHM-Carso DCXXI.3.328.1, Catalogue #10742)

## Overview and cipher structure
Two-page typewritten report in Spanish from José Mina (alias of Pablo Ariza) in Mexico City to R. W. Greer (alias of General Félix Díaz) in New Orleans, dated 16 January 1922. Fifteen hyphenated homophonic cipher spans (182 cipher tokens, 31 distinct symbols) conceal personal names, ranks, organizations, and operational details of the planned Felicista uprising.

The recovered key follows a zero-free-parameter algebraic construction:
1. Primary block `33..37` = `A..E` (ascending; `34=B` unattested in this letter).
2. Descending block `9..1` = `F..N` (`7=H`, `4=K` unattested).
3. Ascending block `11..22` = `O..Z` (`19..21` unattested).
4. Zero-padded homophone block `04..09` = `I..N` (parallel ascending duplicates for the middle alphabet).
5. Five uppercase letter homophones for high-frequency Spanish letters: `E=A`, `A=E`, `Z=O`, `W=R`, `V=S`.

## Historical identification
- **Manuel Ferrer Vega** (`L01`, `L08`): Felicista intermediary in Mexico City.
- **Sales Díaz** (`L02`): contact offering material support.
- **Jefe de Aviación** (`L03`): aviation commander contacted with the prearranged signal.
- **La Junta** (`L04`, `L05`, `L14`): the Felicista revolutionary junta issuing credentials.
- **Cor. Antonio Tovar** (`L06`) and **Gral. Miguel Morales** (`L07`): military contacts advising on operations.
- **en Jalisco** (`L09`) and **movimiento armado** (`L10`): armed uprising projected for 5–10 February across Michoacán, Guerrero, Jalisco, Puebla, and Veracruz.
- **felicistas** (`L11`) and **católicos** (`L12`): allied factions.
- **Crisóforo Ocampo** (`L13`): prominent Felicista general active in Guerrero.
- **Enrique Z. de Rivera** (`L15`): collaborator commended for his work.

## Transcription doubts
- `...-18-A-8-E-y` (L01 end, `crops/p1_spans_L01_L03.jpg`) - read: `Manuel Ferrer Vega` + clear `y`; checked: image, decode; trailing lowercase `y` is the Spanish conjunction *y* ('and'), confirmed by `L08` repeating the identical 16-token name without `-y`.
- `3-33-05-17-I-16-33` (L05, `crops/p1_spans_L04_L05.jpg`) - read: `la Junta`; checked: image, decode; fifth token uses typewriter uppercase `I` for digit `1` (vs. `L04` `3-33-05-17-1-16-33`), recorded in `key.tsv` as `I -> n`.
- `ca[t]olicos` (L12, `crops/p2_spans_L11_L15.jpg`) - read: `ca[t]olicos`; checked: image, decode; mechanical output is `cauolicos` (`17 = u` for adjacent `16 = t`), marked explicitly as a 1-digit enciphering slip.
- `Crisoforo [O]campo` (L13, `crops/p2_spans_L11_L15.jpg`) - read: `Crisoforo [O]campo`; checked: image, decode; mechanical output is `crisoforonocampo` with one stray `1` (`n`) token before `Ocampo`, marked explicitly.

## Escalation
1. **Unverified key entries**: None — all 31 attested symbols in `key.tsv` are independently anchored by multiple Spanish words and historical proper names and conform to the four deterministic numerical blocks plus five letter homophones.
2. **Unresolved spans**: None — all 15 coded spans (182/182 tokens) are completely decoded.
3. **Unmarked emendations**: Zero (`docs/_replay.py mina1922 --check` reports `unmarked 0 (0.0%)`).
4. **Statistical control**: 5,000-trial random key permutation against `lang/lexicons/es.json.gz` Spanish character trigrams achieves 0 exceedances (`verdict: pass`).
5. **Visual verification**: Every coded span on both pages was visually read from the original CEHM-Carso high-resolution scans and archived as zoomed crops under `crops/`.
6. **Prior art check**: Verified against `catalogue.json`, `targets/`, `gh_prs.json`, `gh_issues.json`, and Narváez (2015); no prior decipherment of `DCXXI.3.328.1` exists (`first_break: true`).
7. **Suggested follow-up**: Test this exact algebraic key against the November 1921 Mina letters (`DCXXI.3.244.1`, `DCXXI.3.250.2`, catalogue #1445) to determine whether Pablo Ariza used the same table throughout 1921–1922.
