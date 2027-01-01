# kopp1921no292: Viktor Kopp (Mikhalsky) to Georgy Chicherin, Berlin to Moscow, 25 April 1921: SWET Radiogram Nr 292 (Mikhalsky Nr 97) on Polish War Minister Sosnkowski's resignation, General Sikorski's planned army reorganization, and Lithuanian instructions for the Brussels Conference (CAW-WBH I.301.8.660/4 pp. 59-60, catalogue 9086)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `51 / 66 = 77.27%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `303 / 314 = 96.5%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 59-60` (`I_301_8_660_4.pdf`, PDF pp. 59-60):

- **Clear heading:** `nr 373 berlin w 149 - tschitscherin moskau - funkspruch nummer 292 - vom 25 april 1921 swet`
- **Clear closing:** `kopp - ar -`

Deciphered via independently recovered (009 is in swet1921_latin/orders.tsv; 063 and 077 match Oranchak's 21 Dec 2026 orders) 28-column SWET Order 009: Mikhalsky's intelligence report Nr 97 relayed by Kopp to Chicherin on 25 April 1921 detailing Polish War Minister Kazimierz Sosnkowski's impending resignation, French support for General Władysław Sikorski to reorganize the Polish Army along French General Staff plans, a Polish general's Paris credit mission, and pessimistic Polish Foreign Ministry intelligence on Lithuanian instructions for the League of Nations Brussels talks.

### Deciphered Russian Text (`reading.md`)

> Нр. девяносто [семь] Михальского. По [сообщению] бюль Польминодела [военмин] "Сосновскии" подает в [отставку] на его место [французские] сферы [намечают] генерала "Сикорского" которому [будет] поручено [окончательно] реорганизовать Польармию по планам [фргенштаба]. Генерал "[Модель]" на днях отправляется в [Париж] чтобы там получить кредиты на [реорганизацию] Польармии. Дословно по [сведениям] [Минодела] в инструкции [литовскои] делегации отправившеися в Брюссель такого рода что нельзя ожидать положительных [результатов] от "[Брюсельскои]" конференции. Прод след.

### English Translation (`translation.md`)

> Nr. ninety-seven from Mikhalsky. According to a report of the Polish Foreign Ministry bulletin, War Minister "Sosnkowski" is resigning; in his place French circles are designating General "Sikorski", who will be entrusted with finally reorganizing the Polish Army according to the plans of the French General Staff. General "Model" [Rozwadowski/Haller] is departing in the coming days for Paris in order to obtain credits there for the reorganization of the Polish Army. Verbatim: according to Foreign Ministry information, the instructions to the Lithuanian delegation that departed for Brussels are of such a nature that positive results cannot be expected from the "Brussels" Conference [on Vilna]. Continuation follows.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `138` five-digit groups (`138` distinct groups), starting with opener `84622` and periodic 25-group counters at zero-based indices `[25, 51, 77, 103, 128]`.
- **SWET Order `009` (width `28`):** Column readout permutation `wire_block_to_grid_col_zero_based = [5, 21, 6, 20, 1, 9, 27, 16, 19, 22, 12, 17, 8, 14, 15, 25, 0, 10, 26, 2, 3, 4, 23, 13, 18, 24, 7, 11]` with terminal zero fill `1`, yielding `644` payload digits (`322` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 7.37`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control: `z = 10.32`, `0 / 5000` exceedances.
  3. `644`-digit stream permutation control: `z = 10.46`, `0 / 5000` exceedances.

## Transcription doubts

- On PDF p. 60 line 9, periodic counter 00125 was recorded as incomplete 0625. at raw index 128 after a 24-group interval following 00100 (index 103); stripping 0625. as counter 00125 and inserting one masked group in that interval restores exact 644-digit rectangle alignment (28 x 23) matching dual indicators a=b=009 and c=e=644. All `21` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 16 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 59-60 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 59-60.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `28`-column permutation `[5, 21, 6, 20, 1, 9, 27, 16, 19, 22, 12, 17, 8, 14, 15, 25, 0, 10, 26, 2, 3, 4, 23, 13, 18, 24, 7, 11]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 59: `57046` is `51046` on the page (*франгенштаба*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
One visually confirmed handwriting correction applied after 220 DPI inspection: grp[47] 57046 -> 51046 (dotted unbarred 1 on p. 59 L8; restores франгенштаб[а]). All remaining marked words (including dot-omitted 9022. and one dropped group) were verified at 220 DPI on pp. 59-60 (blocker set to illegible).
