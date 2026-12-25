# chicherin1921no181: Georgy Chicherin (relaying Grigory Zinoviev, Karl Radek, and Mikhail Kobetsky) to Viktor Kopp for Thomas (Jakob Reich), Moscow to Berlin, 7 May 1921: SWET Radiogram Nr 181 (2158/s) on confirming only Paul Levi's expulsion at the KPD Reichsausschuss, halting the conflict with Clara Zetkin, and referring matters to ECCI and the 3rd Comintern Congress (CAW-WBH I.301.8.660/4 pp. 107-108, catalogue 9096)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict unbracketed cipher-word share `25 / 46 = 54.35%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `162 / 177 = 91.5%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 107–108, Funkspruch Nr 181 (2158/s)` (https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=107; archive scans not redistributed):

- **Clear heading / docket:** `Torun 3367 z msp do poz | de moskau nr 97 w 100 - berlin maassenstrasse 9 - Kopp nr 181 swet | [closing p. 108] 7 mai 1921 nr 2158/s Tschitscherin -`
- **Dual SWET decimal indicators:** early `1938967336 (039 / 386)`, late `7804989456 (039 / 386; Moscow->Berlin format; terminal 80000 gives fill=4; 3 missing groups at clerk's '---- qrn ----' gap masked before raw index 55; 4-digit group 0193 at raw index 23 masked as 0?193)` (`386` payload digits = `193` digit pairs, terminal zero fill `4`).

Moscow-to-Berlin SWET Radiogram Nr 181 (2158/s) of 7 May 1921 from Georgy Chicherin relaying Grigory Zinoviev, Karl Radek, and Mikhail Kobetsky to Viktor Kopp for Comintern emissary 'Thomas' (Jakob Reich) (CAW-WBH I.301.8.660/4 pp. 107–108, catalogue 9096 — second blind zero-free-parameter held-out confirmation of novel 30-column Order 039 recovered on #9062/#9198): unpublished companion to Lenin's same-day 7 May 1921 wire to Kopp/Thomas, instructing the KPD Reichsausschuss to confirm only Paul Levi's expulsion after the March Action crisis, halt further escalation against Clara Zetkin and other critics, and refer the dispute to ECCI and the upcoming Third Comintern Congress (No. 140).

### Deciphered Text (`reading.md`)

> От [Зиновье]ва Радека и Кобецкого[.] Просим передать Томасу. На [п]ред[с]то[я]щих заседаниях [ре]ихзаушусс советуем [по]дтвердить только [и]с[к]лю[че]ние Леви. Дальше [это]го нико[и]м образом и[тти] [не] с[ле]ду[ет]. Конфликт с [Ц]ет[ки]нои и другими боль[ш]е не обостр[я]ите зпт а пе[ре]даите на реше[ни]е ис[по]лко[ма] Коми[н]терна и третьяго кон[г]ресса. [Н]р один четыре [но]ль

### English Translation (`translation.md`)

> From Zinoviev [Grigory Zinoviev], Radek [Karl Radek], and Kobetsky [Mikhail Kobetsky]. Please pass to Thomas [Jakob Reich, Comintern representative in Berlin]. At the upcoming sessions of the Reichsausschuss [KPD National Committee] we advise confirming only the expulsion of [Paul] Levi. Under no circumstances should one go further than this. Do not escalate the conflict with [Clara] Zetkin and the others any further, comma, but refer it for decision to the Executive Committee of the Comintern [ECCI] and the Third Congress. No. 140.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 5.63`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 7.87`, `0 / 5000` exceedances.
  3. `386`-digit payload stream permutation control (5,000 trials): `z = 7.81`, `0 / 5000` exceedances.

## Transcription doubts

- `11876`, `55193`, `20164`, `35163`, `01156` (pp. 107–108 of I_301_8_660_4.pdf) - read: `11876`, `55193`, `20164`, `35163`, `01156`; checked: image, decode; native-resolution crops show the Torun clerk consistently crosses every `7` through the stem (`07981`, `55709`, `66847`, `93576`, `00075`), whereas these five digits have a hooked/flat top without a crossbar, confirming they are variant `1`s.
- `0193` (p. 107, row 4, raw index 23) and `---- qrn ----` (p. 108, row 3, before raw index 55) - read: verbatim 4-digit group `0193` masked as `0?193` (dropping one of two leading zeros in original `00193`), and 3 missing body groups at the explicit `qrn` mark masked before raw index 55; checked: image, decode; masking the 3 `qrn` groups yields exact 25-group spacing between `00050` and `00075` and exact 386-digit payload matching dual indicator `039/386`.

- Review note (25 Dec 2026): p. 107 shows `01876` where the file has `11876`, and `55109` where it has `55709`. Not changed here.

## Remaining gaps

- 21 bracketed word(s) affected by the 3 explicitly marked `---- qrn ----` missing groups, the 1 dropped digit in `0193`, and isolated 1921 reception/encoding slips - blocker: illegible; single-witness Torun intercept copy (`I.301.8.660/4 pp. 107–108`) with no parallel station copy located.

## Escalation

- [x] siblings: applied novel 30-column Order `039` (recovered jointly from `#9062` + `#9198` and blindly confirmed on `#9006`) blindly here with zero free parameters; no duplicate intercept copy of Nr 181 located.
- [x] clear-pages: inspected pp. 107–108 of `I_301_8_660_4.pdf`; only clear Torun station header (`Kopp nr 181 swet`) and closing (`7 mai 1921 nr 2158/s Tschitscherin`) appear, no contemporary decipherment.
- [x] known-keys: applied unchanged frozen `targets/swet1921/key.tsv` and novel 30-column Order `039` recovered from `#9062` + `#9198`.
- [x] print: checked Lenin *PSS* vol. 52 (which publishes Lenin's separate same-day 7 May 1921 telegram to Kopp/Thomas, not this Zinoviev/Radek/Kobetsky directive), *DVP SSSR* vol. IV, and David Oranchak's live SWET table (`#9096` explicitly `not read`).
- [n/a] key-rebuild: exact 30-column Order `039` from `#9062` + `#9198` was applied completely unchanged with zero refitting so `#9096` serves as a second strict blind held-out confirmation.
- [x] retry: re-examined every doubtful digit on native-resolution crops of pp. 107–108; remaining bracketed letters stem from the clerk's `qrn` gap, dropped digit in `0193`, and verbatim 1921 slips.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
