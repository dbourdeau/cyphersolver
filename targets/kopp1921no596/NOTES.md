# kopp1921no596: Berlin Plenipotentiary Representative (via Viktor Kopp) to Georgy Chicherin, Berlin to Moscow, 4 July 1921: SWET Radiogram Nr 596 on returning from Giessen, notifying Gustav Hilger and Adolf vonfeldt/Wiedenfeld, reception by Friedrich Rosen, and Politburo terms of appointment (CAW-WBH I.301.8.660/2 pp. 41-42, catalogue 9003)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `49 / 81 = 60.49%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `21`-column SWET Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]`; `337 / 374 = 90.1%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 41-42` (`I_301_8_660_2.pdf`, PDF pp. `41-42`; witness crops: `archive scans (not redistributed): page_041_dispatch.jpg`, `archive scans (not redistributed): page_042_dispatch.jpg`):

- **Clear heading / docket:** `nr 37 berlin w 174 = tschitscherin moskau - funkspruch nummer 596 vom 4 juli 1921 swet`
- **Dual SWET decimal indicators:** early `1920635?56`, late `6864637716` (`756` payload digits = `378` digit pairs, terminal zero fill `4`).

Berlin-to-Moscow SWET Radiogram Nr 596 of 4 July 1921 (dated 3 July 1921; 21-column Order `096`, `756` payload digits): replying to Moscow Nr 300/3889 of 20 June, the newly arrived Soviet representative in Berlin (Stefan Brodowski / Nikolay Krestinsky's mission transition under the 6 May 1921 German-Soviet Provisional Agreement) reports assuming duties upon arriving from Hesse, asks NKID to formally notify Gustav Hilger of his appointment simultaneously with Moscow's agrément reply for German representative Kurt Wiedenfeld so he can secure reception by German Foreign Minister Friedrich Rosen, and requests clarification on the Politburo resolution characterizing his appointment as temporary.

### Deciphered Text (`reading.md`)

> Ваш номе[р] три ноль ноль дроб[ь] три восемь восе[м]ь девять от д[в]ад[ца]ти июня. Сег[о]дн[я] по приезде из [Г]ессена вступил [в] исполне[ни]е свои[х] обязанностеи. [В]виду созда[н]н[ы]х последним дого[во]ром новых формаль[ны]х условии прошу нотифицировать оффициально мое назначение Гильгеру одновременно с ответом о Виде[н]фельде. Необхо[ди]мо срочное уре[г]улирование етих формальностеи ибо иначе нель[з]я приступить к решению ва[ж]неи[ш]их очередны[х] [во]просов дипломатичес[к]ои работы [и] нельзя даже определенно рассчитывать на п[р]ием у Роз[е]на. По поводу [ре]шени[я] Политбюро про[ш]у [ра]зяснения [от]носи[те]льно временно[го] х[а]рактера назна[че]ния [т]ри июля [д]ва один года

### English Translation (`translation.md`)

> Your No. 300/3889 of 20 June. Today upon arriving from Hesse [Giessen] I assumed the performance of my duties. In view of the new formal conditions created by the recent treaty [the 6 May 1921 German-Soviet Provisional Agreement], I ask that my appointment be officially notified to Hilger simultaneously with the reply regarding Wiedenfeld. Urgent settlement of these formalities is essential, since otherwise it is impossible to proceed to resolving the most important current questions of diplomatic work and one cannot even count definitely on a reception by [Foreign Minister Friedrich] Rosen. Regarding the Politburo decision, I request clarification concerning the temporary character of my appointment. 3 July [19]21.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `21`-column SWET Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 7.06`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control (5,000 trials): `z = 11.69`, `0 / 5000` exceedances.
  3. `756`-digit payload stream permutation control (5,000 trials): `z = 11.51`, `0 / 5000` exceedances.

## Transcription doubts

- Block 0 before `00025` (`24`) contains `23` body groups (`1` dropped group in wireless reception, placed at raw index `8`), while Blocks 1–5 each contain exact `25`-group intervals — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Late indicator (`756`, `096`) matches 21-column Order `096` and `756` payload digits (`378` pairs, terminal zero fill `4` from final `60000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 32 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 41-42 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `41-42`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `21`-column Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
