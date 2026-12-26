# gorbunov1921no325: Nikolai Gorbunov to Viktor Kopp and Stefan Brodowski, Moscow to Berlin, 10 July 1921: SWET Radiogram Nr 325 on recalling Prof. Petrovsky's dismissed Berlin staff and GBP 10,000 Narkomvneshtorg payment to Joseph Schultz (CAW-WBH I.301.8.660/2 pp. 139-140, catalogue 11258)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `50 / 71 = 70.42%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and newly recovered `28`-column SWET Order `012` permutation `[5, 23, 0, 15, 2, 4, 7, 8, 19, 21, 13, 9, 22, 6, 25, 3, 27, 12, 14, 26, 11, 1, 10, 17, 20, 18, 16, 24]` (broken from ciphertext alone); `292 / 321 = 91.0%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 139-140` (`I_301_8_660_2.pdf`, PDF pp. `139-140`; witness crops: `archive scans (not redistributed): page_139_dispatch.jpg`, `archive scans (not redistributed): page_140_dispatch.jpg`):

- **Clear heading / docket:** `Nr 152 w 156 Moskau 10/7 = Polpred Kop Berlin nr 325 Swet | Signature: 10 Juli 1921 426/s Gorbunow | Przyjęto przez sierżanta Wierszcholskiego | Folios 278 (bottom)–279`
- **Dual SWET decimal indicators:** early `1594205536`, late `1484637482` (`666` payload digits = `333` digit pairs, terminal zero fill `4`).

Moscow-to-Berlin SWET Radiogram Nr 325 of 10 July 1921 (outgoing No. 426/s) signed by SNK Business Manager Nikolai Gorbunov to Viktor Kopp and Stefan Brodowski (CAW-WBH I.301.8.660/2 pp. 139–140, with partial second reception on p. 135 bottom): orders the return to Moscow of Professor Petrovsky's dismissed Berlin staff (Broido, Rabinovich, typists Rein and Yue), confirms Narkomvneshtorg written authorization via Litvinov and Boyakov for immediate payment of 10,000 pounds sterling to Joseph Schultz, reports wire No. 609 undecipherable, and asks Brodowski to pass dispatches 322 and 323 to Orlov. Recovers previously unbanked 28-column SWET Order `012` from ciphertext alone.

### Deciphered Text (`reading.md`)

> Вышлите Москву сотрудников профессора [Пе]тровского тире Броидо зпт Рабинович зпт машинистку Реин и машинистку торговои миссии Юе. По сведениям перечисленные лица со [с]лужбы представительстве уволены. [А]бзац [Бро]довскому пять [и]юля семь пять [о] [в]ыдач[е] Иосиф[у] Шульц [д]есять [т]ысяч фунтов Нарком[вне]шторго[м] сде[ла]но распоряжение [Л]и[твиновым] Боякову. Имеется пи[с]ьменное уведомление [На]ркомвнешто[р]га. День[г]и немедленно нуж[но] в[ыдать] абзац [ш]есть но[ль] девять не расшифровается [аб]зац для Бродовско[го]. Наши номера три два два [и] три два три пере[да]ите Орлову.

### English Translation (`translation.md`)

> Send to Moscow the staff members of Professor Petrovsky — Broido, comma, Rabinovich, comma, typist Rein, and Trade Mission typist Yue. According to reports, the persons listed have been dismissed from service at the representation. Paragraph, to Brodowski, 5 July, No. 75: regarding the disbursement to Joseph Schultz of ten thousand pounds, instructions have been issued by Narkomvneshtorg through Litvinov to Boyakov. Written notification from Narkomvneshtorg is on file. The money must be paid out immediately. Paragraph: No. 609 cannot be deciphered. Paragraph for Brodowski: pass our numbers 322 and 323 to Orlov.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by newly recovered `28`-column SWET Order `012` permutation `[5, 23, 0, 15, 2, 4, 7, 8, 19, 21, 13, 9, 22, 6, 25, 3, 27, 12, 14, 26, 11, 1, 10, 17, 20, 18, 16, 24]` (broken from ciphertext alone).
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 8.00`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control (5,000 trials): `z = 11.52`, `0 / 5000` exceedances.
  3. `666`-digit payload stream permutation control (5,000 trials): `z = 11.62`, `0 / 5000` exceedances.

## Transcription doubts

- Collating the partial parallel intercept on PDF p. 135 bottom (`Z poz do mop początku brak`) confirms that Block 3 on p. 140 dropped `1` group before raw index `64` (`50413` on p. 135, masked conservatively as `?????` in primary replay) while Block 5 duplicated/inserted `98592` after `95920` at raw index `105`, and verifies 4-digit truncations at `30..32` (`?1291`, `67?15`, `45?47`), `4` (`1?440`), and `98` (`019?2`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Both early (`012`, `666`) and late (`666`, `012`) decimal indicators match `666` payload digits (`333` pairs, terminal zero fill `4` from `00000`) and newly recovered 28-column Order `012` permutation `[5, 23, 0, 15, 2, 4, 7, 8, 19, 21, 13, 9, 22, 6, 25, 3, 27, 12, 14, 26, 11, 1, 10, 17, 20, 18, 16, 24]` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 21 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 139-140 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `139-140`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `28`-column Order `012` permutation `[5, 23, 0, 15, 2, 4, 7, 8, 19, 21, 13, 9, 22, 6, 25, 3, 27, 12, 14, 26, 11, 1, 10, 17, 20, 18, 16, 24]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
