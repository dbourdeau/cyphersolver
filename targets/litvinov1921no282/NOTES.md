# litvinov1921no282: Maxim Litvinov to Yuri Lutovinov, Moscow to Berlin, 21 June 1921: SWET Radiogram Nr 282 Repeat (Relay 426 / Nr 3900) rejecting resettlement of Montenegrins to Soviet Russia and visas for delegate Jovicevic (CAW-WBH I.301.8.660/3 p. 63, catalogue 9053)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `18 / 33 = 54.55%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 25-column SWET Order `097`; `120 / 136 = 88.2%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 63` (`I_301_8_660_3.pdf`, PDF pp. `63`; witness crops: `archive scans (not redistributed): page_063_dispatch.jpg`):

- **Clear heading / docket:** `Moskau nr 426 w 77 le 21/6 11 Berlin polpred Lutowinowu nr 282 powtorzenie = swet - ... 21 Juni nr 3900 e Litwinow odebrał plut Nagdziarz.`
- **Dual SWET decimal indicators:** early `1512718162`, late `8047734162` (`282` payload digits = `141` digit pairs, terminal zero fill `3`).

Outgoing Moscow SWET radiogram Nr 282 repeat (wireless nr 426, internal nr 3900 of 21 June 1921) from Maxim Litvinov to Yuri Lutovinov in Berlin: replies to Berlin Nr 526, reminding the mission that Vatslav Vorovsky (Soviet representative in Rome) had already been informed repeatedly that Moscow definitively rejected proposals to resettle Montenegrins in Soviet Russia and instructing Berlin to refuse passport visas to Montenegrin delegate Jovicevic.

### Deciphered Text (`reading.md`)

> Ваша пять д[в]а ше[с]ть. Мы уже несколько [ра]з теле[г]рафи[рова]ли Воро[в]ско[му] что вопрос о пе[ре]селении черногорцев [в] Россию око[н]чательно [ре]шен отрицательно. [В]виду етого приез[д] сюда их деле[га]та Иовичевича соверш[е]нно излишен пре[д]ла[га]е[м] п[а]спорта не визи[рова]ть

### English Translation (`translation.md`)

> Your No. 526. We have already telegraphed Vorovsky several times that the question of resettling the Montenegrins to Russia has been finally decided in the negative. In view of this, the arrival here of their delegate Jovicevic is completely unnecessary; we propose not granting visas on their passports.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `25`-column SWET Order `097` permutation `[1, 10, 16, 21, 2, 12, 4, 23, 11, 15, 24, 18, 3, 0, 5, 6, 13, 22, 7, 14, 17, 20, 8, 9, 19]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 5.80`, `0 / 5000` exceedances.
  2. `25`-column transposition permutation control (5,000 trials): `z = 7.17`, `0 / 5000` exceedances.
  3. `282`-digit payload stream permutation control (5,000 trials): `z = 7.05`, `0 / 5000` exceedances.

## Transcription doubts

- Block 0 before `00025` (index 25) has `24` raw groups including verbatim duplicate `00689 00689` at indices `11–12`, indicating 1 dropped group in Block 0 (`drop_duplicate_group_indices: [11]`, `insert_masked_group_before_raw_indices: [16]`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Both early (`097`, `282`) and late (`097`, `282`) decimal indicators match 25-column Order `097` and `282` payload digits (`141` pairs, terminal zero fill `3` from final `55000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 15 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 63 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `63`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `25`-column Order `097` permutation `[1, 10, 16, 21, 2, 12, 4, 23, 11, 15, 24, 18, 3, 0, 5, 6, 13, 22, 7, 14, 17, 20, 8, 9, 19]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
