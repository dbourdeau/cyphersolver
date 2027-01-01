# brodowski1921no576: Stefan Brodowski to Georgy Chicherin and Red Army Operations Directorate, Berlin to Moscow, 28 June 1921: SWET Radiogram Nr 576 on Germany's 67-million-mark internment claim and Soviet counterclaims (CAW-WBH I.301.8.660/2 p. 50, catalogue 11252)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `47 / 62 = 75.81%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `24`-column SWET Order `060` permutation `[5, 7, 21, 14, 1, 11, 12, 18, 20, 0, 10, 13, 15, 17, 19, 16, 4, 2, 8, 3, 23, 6, 9, 22]`; `272 / 293 = 92.8%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 50` (`I_301_8_660_2.pdf`, PDF pp. `50`; witness crops: `archive scans (not redistributed): page_050_dispatch.jpg`):

- **Clear heading / docket:** `3. nr 313 berlin w/140 29/6. 11,30 m - / tschitscherino moskau - / funkspruch nr 576 vom 28. juni 1921 swet - (f. 189; 'swet' circled in purple; bottom right crossed-out '150'; signature '- brodwosky ar')`
- **Dual SWET decimal indicators:** early `7824025126`, late `0004767692` (`596` payload digits = `298` digit pairs, terminal zero fill `4`).

Berlin-to-Moscow SWET Radiogram Nr 576 of 28 June 1921 from Stefan Bratman-Brodowski to Georgy Chicherin with copy to the Red Army Operations Directorate (CAW-WBH I.301.8.660/2 p. 50): reports Berlin's demand under the 6 May 1921 German-Soviet supplementary agreement for 67 million German marks by 1 July for maintaining Red Army troops interned in East Prussia in 1920, and urgently requests property inventories of the interned 11th and 15th Rifle Divisions plus unit equipment and horse valuations to substantiate Soviet counterclaims.

### Deciphered Text (`reading.md`)

> Копия оперативное управление Краснои Армии. Гермпра требует [п]о дополнительному договору от шестого мая уплаты до первого июля шесть[де]сят [с]емь миллионов герм марок за содержание интернированных красноармеицев за время до первого января сего года. [Ш]лите срочно дополнительно [в]се док[у]менты касающие[ся] имущества интернированнои Красармии в частности один[на]дцато[и] и пя[тнадц]ат[ои] [с]т[релк] диви[з]и[и] для обоснования наши[х] контртребовании. [Те]л[е]графируите це[ны] единиц во[ин]ско[го] с[на]ряжения также среднюю цену лошади

### English Translation (`translation.md`)

> Copy to Operations Directorate of the Red Army. Under the supplementary agreement of 6 May, the German government demands payment by 1 July of sixty-seven million German marks for the maintenance of interned Red Army soldiers for the period up to 1 January of this year. Send urgently all additional documents concerning the property of the interned Red Army, in particular of the 11th and 15th Rifle Divisions, to substantiate our counterclaims. Telegraph unit prices of military equipment as well as the average price of a horse.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `24`-column SWET Order `060` permutation `[5, 7, 21, 14, 1, 11, 12, 18, 20, 0, 10, 13, 15, 17, 19, 16, 4, 2, 8, 3, 23, 6, 9, 22]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 7.41`, `0 / 5000` exceedances.
  2. `24`-column transposition permutation control (5,000 trials): `z = 10.87`, `0 / 5000` exceedances.
  3. `596`-digit payload stream permutation control (5,000 trials): `z = 11.17`, `0 / 5000` exceedances.

## Transcription doubts

- Early decimal indicator (`060`, `596`) identifies 24-column Order `060` and `596` payload digits (`298` pairs, terminal zero fill `4` from `20000`); inserting `1` dropped group before raw index `125` in the final block restores exact alignment across the entire wire — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 15 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 50 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `50`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `24`-column Order `060` permutation `[5, 7, 21, 14, 1, 11, 12, 18, 20, 0, 10, 13, 15, 17, 19, 16, 4, 2, 8, 3, 23, 6, 9, 22]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
