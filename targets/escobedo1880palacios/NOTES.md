# escobedo1880palacios: Letters in "Cifra Palacios" to Gen. Mariano Escobedo in New York, July–August 1880 (Catalogue #13040)

Status: **in progress** (`read in part`: 10 of 16 cipher words = **62.5%** read across all 6 catalogue pages, including 100% of Letter 2 on vol. 21 pp. 49–50 — *García Cadena*, *Palacios los*, *arreg[l]ado con Raigosa*, *Palacios*, *Treviño*, *Cepeda* — and *Juan Bustamante* in Letter 1; four proper-name tokens in L1 and L3 on vol. 20 pp. 189–190 remain open due to unattested rare symbols `C, h, ñ, 10`; 5,000-trial Spanish character-trigram permutation control on mapped tokens: `Z = +7.29`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 20, PDF pp. 189–192 (ff. 03913–03914, Juan Sustaita, 27 July 1880) and vol. 21, PDF pp. 49–50 (f. 04027, Y. J. Monroy, 14 August 1880), via Memórica México.
- **Image conditions:** Legible ink on graph paper; Escobedo added light pencil glosses directly under several cipher words (*Juan Bustamante*, *García Cadena*, *Palacios los*, *arreglado con Raigosa*, *Treviño*). Scans are linked by URL and SHA-256 in `sources.tsv`.

## Cipher System & Key Recovery
- **System:** Mixed-symbol homophonic substitution ("Cifra Palacios") combining Arabic numerals (`1..42`), lowercase letters (`d, h, m, p, x, ñ`), Roman numerals (`VI, VII`), and punctuation (`!`), with multiple homophones for high-frequency vowels and consonants (`a = 3, 7, 9`; `e = 1, 5`; `l = 6, p`; `o = !, x`).
- **Historical context:** Written to the exiled Lerdo loyalist General Mariano Escobedo in New York in July–August 1880, immediately after Manuel González's election victory over Trinidad García de la Cadena. Y. J. Monroy reports that **García [de la] Cadena** is ready to take up arms and place his resources in **Palacios**'s hands as arranged with **Raigosa** (Senator Genaro Raigosa of Zacatecas), and urges Escobedo to write to Hipólito [Charles] in Coahuila, who is at odds with **Treviño** and aligned with **Cepeda** (Gen. Victoriano Cepeda).

## Scribe Slips & Paleographic Notes
- **L4 (`v21 p. 49`):** `16-3-27-4-21-9-4-7-8-1-20-11` transposes `21` (`n`) and `20` (`i`) and ends with `11` (`b` slip for `a` or `11` homophone) in *Garc[í]a Cade[n][a]*.
- **L6 (`v21 p. 49`):** `3-27-27-1-16-9-8-!` omits `6` (`l`) in *arreg[l]ado* (Escobedo's pencil still reads *arreglado*).
- **L9 (`v21 p. 50`):** `19-1-d-5-8-7` decodes `[c]epeda` (`Cepeda`); Escobedo penciled `m` under `19`, though `19` is otherwise unattested and historical context with Hipólito Charles and Jerónimo Treviño points to Victoriano Cepeda.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 26 mapped plaintext values in `key.tsv` evaluated on the 103 mapped tokens under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.2933`, null = `-9.7351 ± 0.0606` (max `-9.4657`), **`Z = +7.29`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- **L1 (`v20 p. 189`):** `C-1-21-7-27-8-d-9-VII-3-28-VI-16-7-27-8-20-7-27-!-h-5-28` contains two rare unattested symbols (`C`, `h`) and appears to encode two proper names joined by `VII` (`y`).
- **L3 (`v20 p. 190`):** `8-7-ñ-1-10-!-VII-20-10-9-6` contains two rare unattested symbols (`ñ`, `10`) encoding two proper names joined by `VII` (`y`).

## Remaining gaps
- Four proper-name tokens in L1 and L3 (`v20 pp. 189–190`) remain open due to four rare unattested symbols (`C, h, ñ, 10`) not glossed in pencil (blocker: no-key-material).

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13040` open; Escobedo's pencil glosses and issue 4139 noted in `PRIOR_ART.md`).
- [x] Inspected zoomed crops of all cipher runs on vol. 20 pp. 189–192 and vol. 21 pp. 49–50.
- [x] Verified mechanical replay (`0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +7.29`, `0/5000`).
