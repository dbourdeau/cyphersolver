# larranaga1869: Gen. Manuel Larrañaga and Gen. Mariano Escobedo to the Minister of War, June 1869 – 11 January 1870 (Catalogue #13019)

Status: **read in part, open avenues** (153 of 173 cipher words = 88.4% exact; 20 words have a corrected, supplied or extra letter (`replay.json` counts 17, without `ca[f]ballos`, `rest[h]stablecer` and the stray `[teue]`); 872 of 879 cipher tokens have a value; 5,000-trial Spanish trigram permutation control: `Z = +8.53`, `0/5000`).

Published first: Mark Vladimir Prizmic put three telegrams of this folder (9867 pp. 134-136, pp. 248-249 and p. 166) on Zenodo on 29 December 2026 (*Twenty-two cipher telegrams of the Mexican War Ministry, 1868-1880*, nos. 1-3, https://doi.org/10.5281/zenodo.25750149). They came here on 1 January 2027; his paper was found on 2 January.

1 January 2027: 5 more telegrams (issues #5896, #5903 and #5905; 5 read), in the section "Five more telegrams in this key, 1867 to 1871". All 8 texts of the folder: 8 read; 461 of 481 cipher words (95.8%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

31 December 2026: 2 more telegrams (issues #5685 and #5735; 2 read), in the section "Two more telegrams in this key, 1870 and 1876".

**Same key as `monroy1869`** (catalogue 13036; 21 of 21 shared values). One key, one entry: the two folders belong together.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/9288`, PDF pp. 2, 11, 15, 16, 17 (ff. 1, 7, 11, 12, 13) and `exp. XI/481.4/10846`, PDF pp. 6–7, 12–15 (ff. 4r–v, 8r–9v), via Memórica México.
- **Image conditions:** Clean calligraphic telegraph sheets; every page was verified at high resolution and linked by URL and SHA-256 in `sources.tsv`.

## Cipher System & Prior Key Publication
- **System:** Homophonic and polyphonic two-digit numerical substitution (`12`–`95`, 27 mapped entries in `key.tsv`), period- or hyphen-separated without word divisions, interspersed with clear Spanish. Includes the Spanish digraph `62=ll` (in `ellos`, L7), homophones `32`/`42`=`a`, `26`/`45`/`86`=`y`, and `38`/`39`=`t`, and polyphones `45`=`u`/`y` and `74`=`g`/`n`. Standard 19th-century Mexican orthography (`ecsasperada`, `Moctesuma`, `piesas`, `montana`, `concerbar`) is preserved verbatim.
- **Prior work (Roberto Narváez, 2015):** Roberto Narváez published Larrañaga's key as a table in *Historia Mexicana* 65/2 (2015), p. 856 (`https://doi.org/10.24201/hm.v65i2.3164`). Of our original 26 ciphertext-only values, 22 appear in his printed table, while four (`26=y`, `38=t`, `62=ll`, `92=z`) do not. His table also gives `42=a`, `45=y`, and `74=n`, which we incorporate into `key.tsv` and `replay.py` (`POLYPHONY = {"45": ["y"], "74": ["n"]}`), so `Juan` (L1), `Bustamante y` (L1), `conspiración` (L1), and `no hay ni` (L3) decode directly without emendation. Narváez also reports deciphering 16 of the 18 telegrams of `exp. 9288` and submitting those unpublished results to the SEDENA archive on 7 December 2013 (not seen here; likely covering T1–T5, while T6–T7 are from `exp. 10846`).

## Independent Verification & Sheet Collation
- **Brice Dudout (`@bdudout`, PR #4721, 2026-12-28):** Independent collation of all seven telegrams from the same Memórica PDFs agreed at 870 of 879 cipher positions initially (T2, T3, T4 in full) and identified 9 sheet-verified token corrections plus the clear-text name `Gral Eguiluz` in T7 (`10846` p. 12, correcting `Gral. Sánchez`). All 9 numbers and `Gral Eguiluz` were re-verified directly against high-resolution renders of `9288` pp. 2, 17 and `10846` pp. 6, 12, 13:
  - T1 (`9288` p. 2): L2 no. 4 `57` -> `59` (`apresad[o]`); L2 no. 10 `32` -> `42` (`Juan`); L7 no. 6 `73` -> `70` (`u[n]a`); L8 no. 4 `73` -> `74` (`conspiración`); L8 no. 8 `57` -> `59` (`sid[o]`).
  - T5 (`9288` p. 17): L4 no. 6 `48` -> `45` (`ve[i]nte`, sheet slip `y` for `i`).
  - T6 (`10846` p. 6): L10 no. 7 `44` -> `46` (`or[d]en`).
  - T7 (`10846` p. 13): L4 no. 9 `18` -> `14` (`[q]ue`); L16 no. 9 `94` -> `44` (`des[p]render`).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 27 plaintext values in `key.tsv` evaluated on the 872 mapped tokens (873 characters) under `es.json.gz` Spanish character-trigram log-likelihood: real = `-8.0252`, null = `-12.2365 +/- 0.4939` (max `-10.3317`), **`Z = +8.53`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription doubts
- **Unmapped telegraphist slips (7 tokens across 6 distinct numbers)** - read: `59` for `57=o` in L1 (`apresad[o]`) and L2 (`sid[o]`); `70` for `73=n` in L1 (`u[n]a`), `46` for `44=d` in L7 (`or[d]en`), `11` for `32=a` in L10 (`confi[a]ndo`), `14` for `18=q` in L11 (`[q]ue`) and `72` for `73=n` in L12 (`dispo[n]ible`); checked: image, decode, transcription; clearly written on the sheets, left unmapped in `key.tsv`, bracketed in `reading.md`.
- **Mapped clerk slips and dittographies** - read: L1 `26=y` for `p` (`[p]or`); L6 `45=u/y` for `i` (`ve[i]nte`, slip `y` for `i`) and stray `33=f` (`ca[f]ballos`); L7 dittography `39 66 45 66` (`[teue]`), slip `rest[h]stablecer`, and `73=n` for `c` (`mu[c]hos`); L10 `38=t` for `18=q` (`en [q]ue`) and omitted `o` (`dispuest[o]`); L11 `set[e]ci[e]ntos`; L12 `cu[y]a`, `44=d` for `94=p` (`des[p]render`), and `r[u]mbo`; L13 `lleg[u]e`; checked: image, decode, transcription; faithfully transcribed and bracketed in `reading.md`.

## Two more telegrams in this key, 1870 and 1876 (issues #5685 and #5735)

Added on 31 December 2026 from issues #5685 and #5735 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5685-5735.md) · [English](translation_5685-5735.md) · [transcription](transcription_5685-5735.txt) · [word by word](words_5685-5735.tsv) · [check](decode_5685-5735.py)

General Sóstenes Rocha used the key in May 1870, and General Escobedo once in February 1876. Both have clear copies. No new value is needed. In the telegram of 1876 the number 29 stands three times where *t* is wanted; it is not added to the key.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10846 pp. 20-21, 24](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10846.pdf#page=20) | Gen. S. Rocha to the Minister of War | Tula de Tamaulipas, 7 May 1870 | pp. 22-23 | 615 | 131 | 116 | 15 | 0 | read |
| [11361 p. 154](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11361.pdf#page=154) | Gen. M. Escobedo to the Minister of War | Morelia, 13 February 1876 | p. 155 | 55 | 12 | 8 | 4 | 0 | read |

Together: 670 signs, 143 cipher words, 124 from the key, 19 more from a clear text of the time, 0 holes (143 of 143, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 10846 pp. 20-21, 24: *en* (e?), *fuerzas* (?uerzas), *Martínez* (mhrtinez), *cuanto* (tuanto), *orillado* (orellado), *rumbo* (ru?bo), *vuelven* (vuelv?af), *faltar* (laltar), *aumentará* (aumentr), *dejar* (dvjrr), *se* (sl), *fin* (f?n), *la* (sa), *lo* (l), *Martínez* (ma?tines); signs left over: 96 (?), 16 (l)
- 11361 p. 154: *al* (fl), *Martínez* (mar?inez), *éste* (es?e), *infantes* (infan?es)

Checks:

- The key was run over all the signs by script (decode_5685-5735.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5685 and #5735): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Five more telegrams in this key, 1867 to 1871 (issues #5896, #5903 and #5905)

Added on 1 January 2027 from issues #5896, #5903 and #5905 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5896-5905.md) · [English](translation_5896-5905.md) · [transcription](transcription_5896-5905.txt) · [word by word](words_5896-5905.tsv) · [check](decode_5896-5905.py)

All five have clear texts of the time. That of 5 August 1867 is the earliest known use of the key; it is dated San Luis Potosí and was passed on from Querétaro. In it 93 stands once for *z*: a slip or a second number, not added to the key. Colonel Montesinos and the Minister used the key in May 1868, and Governor Hernández y Hernández in June 1871; the hunt notes of this repository (research/hunt_2026-12-23/mexico/held.json) list the last. No new value is needed. The same key: [monroy1869](../monroy1869/NOTES.md).

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [9824 pp. 218-219](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9824.pdf#page=218) | Gen. Mariano Escobedo to the Minister of War | San Luis Potosí, 5 August 1867 | p. 220 | 186 | 39 | 32 | 7 | 0 | read |
| [9867 pp. 248-249](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9867.pdf#page=248) | Col. José Montesinos to the Minister of War | San Luis Potosí, 12 May 1868 | p. 247 | 135 | 24 | 24 | 0 | 0 | read |
| [9867 pp. 134-136](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9867.pdf#page=134) | Col. José Montesinos to the Minister of War | San Luis Potosí, 12 May 1868 | p. 168 | 326 | 56 | 53 | 3 | 0 | read |
| [9867 p. 166](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9867.pdf#page=166) | the Minister of War, Ignacio Mejía to Col. José Montesinos | Mexico City, 13 May 1868 | p. 165 | 84 | 16 | 16 | 0 | 0 | read |
| [9884 p. 201](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9884.pdf#page=201) | Governor Francisco Hernández y Hernández to the Minister of War | Orizaba, 7 June 1871 | p. 202 | 143 | 30 | 26 | 4 | 0 | read |

Together: 874 signs, 165 cipher words, 151 from the key, 14 more from a clear text of the time, 0 holes (165 of 165, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 9824 pp. 218-219: *Tamaulipas* (tamaulimas), *fuerza* (fuer?a), *Linares* (lfares), *Monterey* (monteree), *salido* (salid?), *Linares* (lina?es), *y* (e)
- 9867 pp. 134-136: *general* (generas), *fuerza* (huerza), *campanas* (campana)
- 9884 p. 201: *suplico* (euplico), *con* (co?), *Legislatura* (legistura), *solo* (s?lo)

Checks:

- The key was run over all the signs by script (decode_5896-5905.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5896, #5903 and #5905): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps
- 20 words with a telegraphist's slip - blocker: workable; listed under Transcription doubts; a second copy could settle them

## Escalation
- [x] siblings: the other telegrams of the same key and file are in this folder or in the folder named above.
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] retry: the bracketed words, from the scan.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues, and reconciled with Roberto Narváez (*Historia Mexicana* 65/2, 2015, p. 856) and his 7 Dec 2013 SEDENA submission of 16/18 telegrams of `exp. 9288`.
- [x] Verified high-resolution renders of all 11 archival pages (`9288` pp. 2, 11, 15, 16, 17; `10846` pp. 6–7, 12–15), incorporated all 9 sheet-verified token corrections and `Gral Eguiluz` from Brice Dudout's independent collation, and recorded PDF SHA-256 hashes in `sources.tsv`.
- [x] Verified mechanical replay (`_replay.py --check`, 872/879 mapped, 99.1% exact+polyphony on units, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +8.53`, `0/5000`).

## Open avenues
- Compare every bracketed word with the scan again, writing down the sign on the sheet before looking at the key.
- Look for a second copy of the messages (sender's book, Ministry copies) in the same series.
