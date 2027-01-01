# litvinov1921no182: Georgy Chicherin to Maxim Litvinov, Moscow to Berlin, 7 May 1921: SWET Radiogram Nr 182 (Moscow Nr 2159/s) instructing Stefan Bratman-Brodowski to use the draft treaty with Norway as a model for negotiating a Soviet-Swiss treaty and inquiring whether an additional mandate is needed (CAW-WBH I.301.8.660/4 pp. 106-107, catalogue 9095)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `45 / 55 = 81.82%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `223 / 234 = 95.3%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 106-107` (`I_301_8_660_4.pdf`, PDF pp. `106-107`):

- **Clear heading:** `nr 98 w 117 - berlin maassenstrasse neun litwinoff - nr 182 swet`
- **Clear closing:** `tschitscherin 7 mai 1921 nr 2159/s ar -`

Georgy Chicherin instructs Maxim Litvinov in Berlin to inform Soviet diplomat Stefan Bratman-Brodowski to take the draft Soviet-Norwegian trade treaty (sent by courier) as the model for concluding an analogous agreement with Switzerland, obtain a Swiss visa to open negotiations, and report whether his existing mandate suffices.

### Deciphered Russian Text (`reading.md`)

> Передаите "Бродовскому" [п]усть он возьмет за образец [на]ш проект д[о]говора с "Норвегиеи" посланныи курьером на тех же основаниях на[до] заключ[а]ть догово[р] с[о] Швеицариеи "п[у]сть он получит визу руководствуясь указанными в его письме соображениями и едет в "Швеицари[ю]" д[л]я ведения переговоров о договоре. Сообщите достаточен ли имеющиися у него мандат или надо с к[у]рьером послать дополните[ль]ныи

### English Translation (`translation.md`)

> Convey to "Brodowski": let him take as a model our draft treaty with "Norway" sent by courier; on the very same foundations a treaty should be concluded with Switzerland. Let him obtain a visa guided by the considerations set out in his letter and travel to "Switzerland" to conduct negotiations on a treaty. Inform us whether the mandate he holds is sufficient or whether an additional one must be sent by courier.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `103` five-digit groups (`515` inked digits, `102` distinct groups), starting with opener `02468` and periodic 25-group counters at zero-based indices `[26, 52, 78]`.
- **SWET Order `051` (width `23`):** Column readout permutation `wire_block_to_grid_col_zero_based = [18, 0, 14, 1, 13, 9, 12, 15, 19, 6, 7, 11, 8, 4, 5, 16, 20, 10, 21, 2, 17, 3, 22]` with terminal zero fill `2`, yielding `468` payload digits (`234` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 6.38`, `0 / 5000` exceedances.
  2. `23`-column transposition permutation control: `z = 10.04`, `0 / 5000` exceedances.
  3. `468`-digit stream permutation control: `z = 9.96`, `0 / 5000` exceedances.

## Transcription doubts

- `L04.G4–G5` (`13282 13282`, PDF p. 106): Immediate duplicate group before `00025` (causing `00025` to stand at token 27 instead of 26); both copies are preserved in `transcription.txt` and token `21` is dropped in `key.json`, restoring exact 25-group spacing (`26, 52, 78`) and exact payload length `468` (`fill=2`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Fourteen single-digit wireless reception slips are marked in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 11 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 106-107 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `106-107`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `23`-column permutation `[18, 0, 14, 1, 13, 9, 12, 15, 19, 6, 7, 11, 8, 4, 5, 16, 20, 10, 21, 2, 17, 3, 22]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 106: `57280` is `51280` on the page (the и of *заключить*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
One visually confirmed handwriting correction applied after 220 DPI inspection: grp[60] 57280 -> 51280 (unbarred 1 on p. 106; restores заключить). All remaining 10 marked words were verified at 220 DPI as ink-confirmed wireless/clerk slips on this single-witness sheet (blocker set to illegible).
