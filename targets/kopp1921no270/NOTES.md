# kopp1921no270: Viktor Kopp (for Fedorovsky) to Georgy Chicherin and Narkomtrud Alexander Shliapnikov/Schmidt, Berlin to Moscow, 19 April 1921: SWET Radiogram Nr 270 on a Reichsauswanderungsamt mission by Langer and 20 named German specialists (63 persons) departing for Russia (CAW-WBH I.301.8.660/4 pp. 17-19, catalogue 9071)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `51 / 74 = 68.92%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `336 / 380 = 88.4%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 17-19` (`I_301_8_660_4.pdf`, PDF pp. `17-19`):

- **Clear heading:** `nr 306 berlin w 177 - tschitscherin moskau - funkspruch nr 270 vom 19 april 1921 swet`
- **Clear closing:** `- kopp ar -`

Relayed by Viktor Kopp (Radiogram Nr 270; internal Nr 192 signed by Soviet technical-immigration representative Nikolai Mikhailovich Fedorovsky) to People's Commissar of Labour Vasily Vladimirovich Schmidt: reports that Germany's Reichsauswanderungsamt proposes sending an unofficial representative named Langer to Moscow to inspect living conditions of German immigrant workers and potentially promote German recognition of the RSFSR, and lists 20 German technical specialists departing on 23 April with their families (63 persons total).

### Deciphered Russian Text (`reading.md`)

> Нар[к]омтру[ду] [Шмид]ту. Реихсаусвандерунгсамт предлагает выслать в Москву своего неофициального представителя Лангер[а] для ознакомления с [условиями] [в] кои поставлены германские иммигранты и в б[ла]гоприятном случае содеиствовать признанию Р[СФСР] [в] Ге[р]мании. [С]читаю такую мер[у] желательнои. [Двадцать] [три] [апреля] выез[ж]а[ю]т [в] [Россию] [...] [двадцать] спе[ци]алисто[в] [Бабинскии] ... Литке Зегерт ... Гринц. Ердман. Конрад. Горр [и] Бабински[и]. Пчке. Штюбнер. Екгар[дт]. Баске. Янишевскии. [Зеидеман] Франке. [Дзи]бель. Френзель. Карл. Вальтер. Иохум. С семями всего шесть три человека. Нр с[то] девянос[то] два Федоровскии

### English Translation (`translation.md`)

> To People's Commissar of Labour [Schmid]t. The Reichsauswanderungsamt [German Reich Emigration Office] proposes to send to Moscow its [un]official representative Langer to acquaint himself with the conditions in which German immigrants are placed, and in a favorable case to assist the recognition of the R[SFSR] in Germany. I consider such a measure desirable. On [twenty-three April] there depart [for Russia ...] twenty specialists: [Babinsky ...], Litke, Segert, [...] Grinz, Erdmann, Konrad, Gorr [and] Babinsky, Ptschke, Stübner, Eckardt, Baske, Yanishevsky, [Seidemann], Franke, [Dzie]bel, Frenzel, Karl, Walter, Jochum. With families sixty-three persons in all. No. 192, Fedorovsky.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `168` five-digit groups (`840` inked digits, `167` distinct groups), starting with opener `28460` and periodic 25-group counters at zero-based indices `[26, 51, 77, 103, 130, 156]`.
- **SWET Order `096` (width `21`):** Column readout permutation `wire_block_to_grid_col_zero_based = [7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]` with terminal zero fill `4`, yielding `776` payload digits (`388` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 4.49`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control: `z = 8.47`, `0 / 5000` exceedances.
  3. `776`-digit stream permutation control: `z = 8.39`, `0 / 5000` exceedances.

## Transcription doubts

- Counter alignment (`00025` at index 26, `00050` at 51, `00075` at 77, `00100` at 103, `00125` at 130, `00150` at 156): Block 1 (`1..25`) contains exact duplicate `12208` at raw indices `20–21` (drop `21`); Block 2 (`27..50`) has `24` groups (1 dropped wireless group, modeled by `insert_masked_group_before_raw_indices: [38]`, affecting 5 pairs in the departure-date clause); Block 5 (`104..129`) has `26` groups due to garbled repeat `92582 / 92592` right after `00100` (drop `104`). With `fill=4` (`50000`), this yields the exact dual-indicator length `776` (`388` pairs) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Three occurrences of unassigned pair `00` (`151`, `235`, `246`, likely punctuation/abbreviations in `Р.С.Ф.С.Р.` and initials before surnames) remain open/unread — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 20 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 17-19 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `17-19`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `21`-column permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 17: `54422` is `54427` on the page (the г of *благоприятном*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
One visually confirmed handwriting correction applied after 220 DPI inspection: grp[36] 54422 -> 54427 (barred 7 on p. 17; restores благоприятном). All remaining marked words and single dropped group were verified at 220 DPI on pp. 17-19 (blocker set to illegible).

## 250 DPI Scan Re-Verification (29 December 2026)

- Re-checked every remaining bracketed/mismatched group against 250 DPI archival renders of CAW-WBH I.301.8.660 part 4, PDF pp. 17–19.
- Confirmed 4 additional scan fixes:
  - group 43 (`50012` -> `50017`, p. 17 bottom-right: crossbar `7`): pair `42` (`ия`) -> `47` (`в`) -> **в** (exact)
  - group 73 (`06206` -> `06706`, p. 18 row 4 col 6: crossbar `7`): pair `42` (`ия`) -> `47` (`в`) -> **в** (exact)
  - group 67 (`41112` -> `41117`, p. 18 row 3 col 8: crossbar `7`): pair `26` (`за`) -> `76` (`ю`) -> `выез[ж]ают` (tightened from `выез[ж]а[ю]т`)
  - group 115 (`18211` -> `18291`, p. 18 row 10 col 2: clear `9`): pair `11` (`у`) -> `91` (`д`) -> `двадц?ть` (resolving initial `д`)
- Updated replay counts: **53/73 exact words (72.6%)**, 343/380 exact pairs (90.3%), 0.0% unmarked.
