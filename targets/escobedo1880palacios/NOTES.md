# escobedo1880palacios: Letters in "Cifra Palacios" to Gen. Mariano Escobedo in New York, July–August 1880 (Catalogue #13040)

Status: **in progress** (`read in part`: 10 of 17 cipher words exact = **58.8%**, 7 holes under README Conventions, 109 of 110 cipher tokens = **99.1%** mapped across 29 of 30 distinct symbols on all 6 catalogue pages, including *Juan Bustamante*, *Gar[c]ía Ro[h]es*, and *[?C]añedo Vidal* in Letter 1 and *Garc[í]a Cade[n][a]*, *Palacios los*, *arreg[l]ado con Raigosa*, *Palacios*, *Treviño*, and *Cepeda* in Letter 2; the opening proper name of L1 on vol. 20 p. 189 remains unread; 5,000-trial Spanish character-trigram permutation control on mapped tokens: `Z = +8.04`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 20, PDF pp. 189–192 (ff. 03913–03914, Juan Sustaita, 27 July 1880) and vol. 21, PDF pp. 49–50 (f. 04027, Y. J. Monroy, 14 August 1880), via Memórica México.
- **Image conditions:** Legible ink on graph paper; Escobedo added light pencil glosses directly under several cipher words (*Juan Bustamante*, *García Cadena*, *Palacios los*, *arreglado con Raigosa*, *Treviño*). Scans are linked by URL and SHA-256 in `sources.tsv`.

## Prior Work & Credits
- **Project draft (`#13040`, 23 Dec 2026):** `catalogue.json` `#13040` and `research/hunt_2026-12-23/mexico2/held.json` record the earlier project draft from Gen. Mariano Escobedo's pencil letters, reading *Juan Bustamante* and *García* in Letter 1. Accordingly `first_break` is `false`.
- **Joshua Farrow (`warrofua`, issue `#4139`, CC BY 4.0, folded into `held.json` via `#4275`):** Identified the writer of Letter 1 as **Juan Sustaita**, recovered **`VII = v`** (with `10 = d`), read the end of L1 as **García Ro[h]es**, and read L3 as **[?C]añedo Vidal** (noting that the first sign of L3 is not like the `8`s on p. 189, so `[?C]` remains probable, while *Vidal* is confirmed by the following paragraph "Me dijo Vidal").

## Cipher System & Key Recovery
- **System:** Mixed-symbol homophonic substitution ("Cifra Palacios") combining Arabic numerals (`1..42`), lowercase letters (`d, h, m, p, x, ñ`), Roman numerals (`VI, VII`), and punctuation (`!`), with multiple homophones for high-frequency vowels and consonants (`a = 3, 7, 9`; `d = 8, 10`; `e = 1, 5`; `l = 6, p, C`; `o = !, x`; `v = VI, VII`).
- **Historical context:** Written to the exiled Lerdo loyalist General Mariano Escobedo in New York in July–August 1880, immediately after Manuel González's election victory over Trinidad García de la Cadena. Juan Sustaita reports on Pedro Martínez's Matehuala seizure, betrayal by `[unsolved name]` and **Gar[c]ía Ro[h]es** (who handed over letters of Don **Juan Bustamante**), and plans to introduce him to **[?C]añedo** and **Vidal**. Y. J. Monroy reports that **García [de la] Cadena** is ready to take up arms and place his resources in **Palacios**'s hands as arranged with **Raigosa** (Senator Genaro Raigosa of Zacatecas), and urges Escobedo to write to Hipólito [Charles] in Coahuila, who is at odds with **Treviño** and aligned with **Cepeda** (Gen. Victoriano Cepeda).

## Scribe Slips & Paleographic Notes
- **L1 (`v20 p. 189`):** `C-1-21-7-27-8-d-9-VII-3-28-VI-16-7-27-8-20-7-27-!-h-5-28` ends in `gardiaro?es` = **Gar[c]ía Ro[h]es** (`8` = `d` for `c` in *García*, `h` unmapped in *Ro[h]es*; under `27` and `28` of the second line someone wrote `r` and `s` in ink). The front (`lenardpavasv`) has values but remains unread. Its opening sign is a `C` with a dot inside, the same sign that ends *Vidal* on p. 190, so `C` = `l`, as `warrofua` wrote (`€` there).
- **L3 (`v20 p. 190`):** `8-7-ñ-1-10-!-VII-20-10-9-C` decodes `dañedovidal` = **[?C]añedo Vidal** (`VII = v`, `10 = d`, clear `ñ`). Following `warrofua` (issue `#4139`), the first sign may not be `8`, so `[?C]` stays probable while *Vidal* is exact (5/5) and confirmed by "Me dijo Vidal" in the next paragraph.
- **L4 (`v21 p. 49`):** `16-3-27-4-21-9-4-7-8-1-20-11` transposes `21` (`n`) and `20` (`i`) and ends with `11` (`b` slip for `a` or `11` homophone) in *Garc[í]a Cade[n][a]*.
- **L6 (`v21 p. 49`):** `3-27-27-1-16-9-8-!` omits `6` (`l`) in *arreg[l]ado* (Escobedo's pencil still reads *arreglado*).
- **L9 (`v21 p. 50`):** `19-1-d-5-8-7` decodes `cepeda` (*Cepeda*); Escobedo penciled `m` under `19`, though `19` is otherwise unattested and historical context with Hipólito Charles and Jerónimo Treviño points to Victoriano Cepeda.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 29 mapped plaintext values in `key.tsv` evaluated on the 109 mapped tokens under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.2637`, null = `-9.7345 ± 0.0585` (max `-9.4626`), **`Z = +8.04`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- **L1 (`v20 p. 189`):** First 12 tokens (`C-1-21-7-27-8-d-9-VII-3-28-VI`, decoding `lenardpavasv`) remain unread; `h` is unmapped.
- **L3 (`v20 p. 190`):** First sign (transcribed `8` here; read as a looped non-`8` sign by `warrofua`) leaves `[?C]` in `[?C]añedo` probable. If it is an 8, one value for this letter, `8` = `c` (with `10` = `d`), gives both *García* and *Cañedo*; it does not explain the front of L1. Not counted.

## Remaining gaps
- Seven of 17 cipher words are holes under README Conventions: the unread front of L1 (`lenardpavasv`, blocker: `no-key-material`), `Gar[c]ía` and `Ro[h]es` (`h` unmapped), probable `[?C]añedo` in L3, and the three marked scribe slips in Letter 2 (`Garc[í]a`, `Cade[n][a]`, `arreg[l]ado`).

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13040`), `research/hunt_2026-12-23/mexico2/held.json`, and issue `#4139` (`warrofua`, CC BY 4.0).
- [x] Inspected zoomed crops of all cipher runs on vol. 20 pp. 189–192 and vol. 21 pp. 49–50.
- [x] Verified mechanical replay (`0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +8.04`, `0/5000`).
- [x] Review of 28 December 2026 (PR #4706, an AI agent): vol. 20 pp. 189-190 compared with the scan; the last sign of L3 corrected from `6` to `C`. Vol. 21 not compared.
