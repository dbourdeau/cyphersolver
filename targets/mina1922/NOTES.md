# Notes on mina1922 (CEHM-Carso DCXXI.3.328.1, Catalogue #10742, and six later letters)

Status: read (199 of 208 cipher words over seven letters; six letters of 1922 to 1924 were added on 23 Dec 2026, see [ariza_letters](ariza_letters/NOTES.md)). For DCXXI.3.328.1: 32 of 34 cipher words exact (`0.9412`, short-text floor `floor_used: true`; 180 of 182 signs exact, 2 marked slips).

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
- **Enríquez de Rivera** (`L15`): collaborator commended for his work.

## Six more letters of the same writer (added 23 Dec 2026)
Pablo Ariza, as "Juan Espinosa", to Félix Díaz, 16 November 1922 to 2 June 1924: 167 of 174 cipher words clean. Transcription, key, readings, English and checks are in [ariza_letters/](ariza_letters/NOTES.md). They use the key above, found by agp1p7, and add B=D, D=B and C=C. Contributed by Brice Dudout with Claude agents (#3299).

## Transcription doubts
- `B` (DCXXI.8.781.1, p1.09, before E-2-33-15) - read: `damas`, counted as a hole; checked: image, decode, transcription; overtyped, one copy has B, the other D
- `D` (DCXXI.10.1026.2, p1.05, third sign) - read: `gobierno`; checked: image, decode, transcription; two letters typed one over the other, outline D; open in the second copy; the period note in the margin has only "G de Sinaloa". Counted as read. If it is a hole, that letter has 3 holes in 24 words and is read in part
- `1` (`L13`, between `Crisoforo` and `Ocampo`, yielding `crisoforonocampo`) - read: `Crisóforo [O]campo` (extra `1` = `n` may be a middle initial `N.` rather than a slip); checked: image (`p2_spans_L11_L15.jpg`), decode.
- `...-18-A-8-E-y` (L01 end, zoomed crop p1_spans_L01_L03.jpg (removed 21 Dec 2026: CEHM reserves all rights; reopen the scan)) - read: `Manuel Ferrer Vega` + clear `y`; checked: image, decode; trailing lowercase `y` is the Spanish conjunction *y* ('and'), confirmed by `L08` repeating the identical 16-token name without `-y`.
- `3-33-05-17-I-16-33` (L05, zoomed crop p1_spans_L04_L05.jpg (removed 21 Dec 2026: CEHM reserves all rights; reopen the scan)) - read: `la Junta`; checked: image, decode; fifth token uses typewriter uppercase `I` for digit `1` (vs. `L04` `3-33-05-17-1-16-33`), recorded in `key.tsv` as `I -> n`.
- `ca[t]olicos` (L12, zoomed crop p2_spans_L11_L15.jpg (removed 21 Dec 2026: CEHM reserves all rights; reopen the scan)) - read: `ca[t]olicos`; checked: image, decode; mechanical output is `cauolicos` (`17 = u` for adjacent `16 = t`), marked explicitly as a 1-digit enciphering slip.
- `Crisoforo [O]campo` (L13, zoomed crop p2_spans_L11_L15.jpg (removed 21 Dec 2026: CEHM reserves all rights; reopen the scan)) - read: `Crisoforo [O]campo`; checked: image, decode; mechanical output is `crisoforonocampo` with one stray `1` (`n`) token before `Ocampo`, marked explicitly.

## Added on 29 December 2026

- [beling_10_991_2/](beling_10_991_2/NOTES.md): DCXXI.10.991.2 (4 January 1924, lead 12922): 23 of 28 cipher words, read in part with this key unchanged, not in the counts above. No decipherment of the time is on it. By Andrew Beling, with AI agents (PR #5151).

## Remaining gaps
- L12 ca[t]olicos and L13 Crisoforo [O]campo (DCXXI.3.328.1) - blocker: illegible; one enciphering slip each
- Silva, Antonio, Panuncio, Agustín, Gral twice (six letters) - blocker: no-key-material; the typist's slips, a sign missing or wrong in the cipher itself
- damas (DCXXI.8.781.1, p1.09) - blocker: illegible; the first sign is overtyped

## Escalation
- [ ] siblings: six letters added on 23 Dec 2026. Nine more in the same alphabet, named in `research/hunt_2026-12-21/cehm/held.json`, are not read here: DCXXI.3.256.2, 3.298.1, 4.360.2, 4.376.2, 4.420.2, 5.431.2, 5.439.2, 5.470.2, 5.481.1; DCXXI.3.244.1 and 3.250.2 are Argumedo's letters, read with Narváez's table in targets/argumedo1921.
- [x] clear-pages: DCXXI.8.760.2 has a third image, opened at the write-up of 23 Dec 2026: a [handwritten sheet of the time](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/8/760/2/DCXXI.8.760.2.0003.jpg) with its nine runs in clear. It agrees with the key and confirms *Antonio* and *Panuncio*, which stay holes in the count. For DCXXI.3.328.1: inspected both full high-resolution CEHM-Carso pages (`DCXXI.3.328.1.0001.jpg` and `.0002.jpg`); clear Spanish text frames all 15 embedded cipher spans, with no archival decipherment on either page
- [x] known-keys: checked all Mexican Revolutionary numeric/alphanumeric keys in `targets/` and Narváez (2015); confirmed this 1922 four-block algebraic homophonic table (`33..37`, `9..1`, `11..22`, `04..09`, plus `E/A/Z/W/V`) is a new key (`first_break: true`)
- [x] print: checked CEHM catalogue metadata, Narváez (2015), DECODE, HCPortal, Cryptiana, and `cyphersolver` history; no prior decipherment of `DCXXI.3.328.1` exists
- [x] key-rebuild: recovered all 31 attested symbol values directly from ciphertext-only contextual cribs (`la Junta`, `jefe de aviacion`, `movimiento armado`, `felicistas`) and verified zero unassigned codes
- [x] retry: re-checked both 1-token encipherer slips (`L12 ca[t]olicos` and `L13 Crisoforo [O]campo`) on zoomed crops (zoomed crop p2_spans_L11_L15.jpg (removed 21 Dec 2026: CEHM reserves all rights; reopen the scan)), keeping both explicitly marked (`unmarked 0 (0.0%)`)
- [n/a] physical: the high-resolution CEHM-Carso typewritten scans are sharp and fully legible throughout

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Pablo Ariza, Mexico City, to J. Jackson, New Orleans, 2 November 1921](https://www.ww1ciphers.com/m/3384) (his count: none given). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
