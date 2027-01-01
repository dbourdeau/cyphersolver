# brodowski1921no578: Stefan Brodowski (relaying VKPD Zentrale) to Wilhelm Koenen at Comintern Moscow, Berlin to Moscow, 29 June 1921: SWET-Latin Radiogram Nr 578 protesting Curt Stroemer's reports on Comintern disavowal of the March Action (CAW-WBH I.301.8.660/3 pp. 76, 73, catalogue 9050)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `61 / 81 = 75.31%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921_latin/key.tsv` table and 26-column SWET Order `045`; `426 / 445 = 95.7%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 76,73` (`I_301_8_660_3.pdf`, PDF pp. `76,73`; witness crops: `archive scans (not redistributed): page_076_dispatch.jpg`, `archive scans (not redistributed): page_073_dispatch.jpg`):

- **Clear heading / docket:** `No 337 Berlin 205 - 30/6 Tschitscherin Moscou - funkspruch numer 578 vom 29 juni 1921 swet: (end: Brodovsky. / odebrał plut Wasilewski)`
- **Dual SWET decimal indicators:** early `3744612430`, late `6994083736` (`910` payload digits = `455` digit pairs, terminal zero fill `0`).

Relayed by Stefan Brodowski in Berlin (SWET-Latin Radiogram Nr 578 of 29 June 1921, misbound across PDF p. 76 followed by p. 73): urgent protest from the VKPD Zentrale in Berlin to Wilhelm Koenen at the Third Comintern Congress in Moscow warning against Curt Stroemer's reports that the ECCI and Congress are disavowing the March Action (Maerzaktion) while Paul Levi's opposition organizes, concluding with a Russian service note that companion dispatch Nr 579 (catalogue #9048, in 4-digit Soluze code) is routed to Cheka foreign-intelligence representative Stanislav Mogilevsky.

### Deciphered Text (`reading.md`)

> Komintern an Koenen. Stroemer verbreitet Mitteilungen [Ex]ekutive und Kongress mi[s]sbilligen M[a]erzak[t]i[on] deutsche Delegation habe Verteidigung Maerzaktion aufgegeben. [W]irkung dieser Mittei[l]ung [sch]on jetzt schwere Gefahr. Bisher alle deutschen Organisationen zuletzt Ostpreu[s]sen Komma Thueringen [v]olle [Bi]lligung unserer Haltung. Desa[vo]u[ie]rung jetzt bedeutet Verwirrung und Laehmung fuer Zukunft. Rueckwirkung einer auch nur indirekten Des[avou]ierung fuer alle Sektionen Mittel und [We]steuropas katastr[oph]al. Levi Opposition organisiert sich [Pa]rteidisziplin gebrochen. Schwanken d[er] E[x]eku[t]ive wird Opportunismus erneu[t] staerken und [K]ommunistische Ar[be]iterpartei rechtfertigen. Zentrale. Nome[r] piat sem dewjat [pe]redaetsia Mogilewskomu

### English Translation (`translation.md`)

> Comintern, to Koenen. Stroemer is circulating reports that the Executive and the Congress disapprove of the March Action and that the German delegation has abandoned the defense of the March Action. The effect of this report is already a grave danger. Up to now all German organizations — most recently East Prussia, Thuringia — have given full approval to our stance. A disavowal now means confusion and paralysis for the future. The repercussions of even an indirect disavowal would be catastrophic for all sections of Central and Western Europe. The Levi opposition is organizing itself; party discipline has been broken. Vacillation by the Executive will strengthen opportunism anew and vindicate the Communist Workers' Party [KAPD]. Zentrale. [Russian in Latin script:] Number five seven nine [579] is being passed to Mogilevsky.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921_latin/key.tsv`, SHA-256 `f7c5266d59e693e6...`, zero cells modified) superenciphered by `26`-column SWET Order `045` permutation `[18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 10.10`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control (5,000 trials): `z = 9.44`, `0 / 5000` exceedances.
  3. `910`-digit payload stream permutation control (5,000 trials): `z = 10.01`, `0 / 5000` exceedances.

## Transcription doubts

- Bound out of sequence in `I_301_8_660_3.pdf` with the first part on PDF p. 76 and the continuation on PDF p. 73; all seven 25-group counters (`00025`..`00175`) align without a single dropped or duplicated group (`194` raw groups, `910` payload digits = `455` pairs) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- As documented in `targets/swet1921/indicators.tsv` (witness `546`), decimal indicator label `046` maps to the 26-column Order `045` permutation — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 20 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 76,73 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `76,73`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921_latin/key.tsv` (`SHA-256: f7c5266d59e693e62346112717aef20ae432c1e1a1de6043ed4df6ee9111009c`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `26`-column Order `045` permutation `[18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
