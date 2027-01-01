# lutovinov1921no553: Yuri Lutovinov (relaying Karl Schroeder and Jacob Reich 'Thomas') to Mikhail Kobetsky, Grigory Zinoviev, Karl Radek, and Maxim Litvinov, Berlin to Moscow, 21 June 1921: SWET-Latin Radiogram Nr 553 on KAPD and Italian PSI delegates to the Third Comintern Congress (CAW-WBH I.301.8.660/3 pp. 21-22, catalogue 9043)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `59 / 72 = 81.94%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921_latin/key.tsv` table and 25-column SWET Order `049a`; `317 / 320 = 99.1%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 21-22` (`I_301_8_660_3.pdf`, PDF pp. `21-22`; witness crops: `archive scans (not redistributed): page_021_dispatch.jpg`, `archive scans (not redistributed): page_022_dispatch.jpg`):

- **Clear heading / docket:** `berlin rpt nr 246. 4753. 22 6. 2130 pm - tschitscherin moskau - funkspruch nr 553. vom 21. juni 1921. swet. (p021 top-right pencil: '300', bottom-right: '224'; p022 top-right: '301'; signature at end: 'lutowinow. / Magdziarz plut.')`
- **Dual SWET decimal indicators:** early `6544914380`, late `3095092869` (`660` payload digits = `330` digit pairs, terminal zero fill `0`).

Three-part Berlin-to-Moscow SWET-Latin radiogram Nr 553 of 21 June 1921 signed by Yuri Lutovinov: (1) Karl Schroeder (KAPD Managing Executive Committee) notifies Mikhail Kobetsky of special mandates for KAPD delegates Alexander Schwab, Louis, and Jan Appel to the Third Comintern Congress; (2) 'Thomas' (Jacob Reich) informs Zinoviev, Radek, and Kobetsky of the arrival in Berlin of Italian Socialist Party (PSI) delegates Fabrizio Maffi, Ezio Riboldi, and Costantino Lazzari; and (3) Lutovinov confirms in Latin-transliterated Russian receipt of Moscow No. 13441 of 20 June for Maxim Litvinov.

### Deciphered Text (`reading.md`)

> An Kobecki. Ne[u]e besondere Mandate fuer [A]le[x]ander Louis Jan als Vertreter der K. A. P. D. unterwegs. Diese Genossen sind bevollmaechtigt die Parte[i] i[m] Rahmen ihres Programms auf dem Kongress [z]u vertreten. Geschaeftsfuerender Hauptausschuss Schroeder. Ab[s]a[t]z. An Sinowjew Radek Kobecki. Soeben drei italienische Delegierte Ma[f]f[i] Riboldi und Lazzari angekommen. Weiterreise wahrsch[ei]nlich morgen. Thomas. Absatz. Wascha nr odin tri schet[i]re schet[i]re odin ot dwa nol schest poluschena. Mier[i] prinjat[i]. Eto [pe]redajte Litwinowu. Lutowinow.

### English Translation (`translation.md`)

> To Kobetsky [Kobecki]. New special mandates for Alexander [Schwab], Louis, and Jan [Appel] as representatives of the KAPD [Communist Workers' Party of Germany] are on the way. These comrades are authorized to represent the party within the framework of its program at the Congress. Managing Executive Committee, Schroeder. Paragraph. To Zinoviev, Radek, Kobetsky. Three Italian delegates — Maffi, Riboldi, and Lazzari — have just arrived. Onward journey probably tomorrow. Thomas [Jacob Reich]. Paragraph. [Russian in Latin script:] Your No. 13441 of 20.6 received. Measures have been taken. Pass this to Litvinov. Lutovinov.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921_latin/key.tsv`, SHA-256 `f7c5266d59e693e6...`, zero cells modified) superenciphered by `25`-column SWET Order `049a` permutation `[3, 16, 1, 6, 22, 19, 18, 14, 17, 2, 12, 9, 20, 21, 4, 11, 5, 15, 7, 23, 24, 10, 8, 13, 0]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 9.04`, `0 / 5000` exceedances.
  2. `25`-column transposition permutation control (5,000 trials): `z = 6.69`, `0 / 5000` exceedances.
  3. `660`-digit payload stream permutation control (5,000 trials): `z = 6.63`, `0 / 5000` exceedances.

## Transcription doubts

- Upper half of PDF p. 21 holds the conclusion of an earlier Lutovinov dispatch ending `50200 - lutowinow`; Funkspruch Nr 553 begins in the lower half of p. 21 and continues across p. 22 with all five 25-group counters (`00025`..`00125`) at exact intervals — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Slight manuscript overwrites on p. 21 L2 g4 (`96096`), p. 21 L5 g5 (`81662`), and p. 22 L7 g2 (`01603`) produce localized single-pair brackets marked honestly in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 13 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 21-22 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `21-22`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921_latin/key.tsv` (`SHA-256: f7c5266d59e693e62346112717aef20ae432c1e1a1de6043ed4df6ee9111009c`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `25`-column Order `049a` permutation `[3, 16, 1, 6, 22, 19, 18, 14, 17, 2, 12, 9, 20, 21, 4, 11, 5, 15, 7, 23, 24, 10, 8, 13, 0]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
