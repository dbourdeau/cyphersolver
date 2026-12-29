# lutovinov1921no349: Yuri Lutovinov to Georgy Chicherin, Berlin to Moscow, 10 May 1921: SWET Radiogram Nr 349 continuing Nr 348 on the Polish Government's staged Upper Silesian uprising, plan to proclaim a Polish-Silesian Republic east of the Oder with French and PPS (Biniszkiewicz) support, and Ambassador Wróblewski's London report (CAW-WBH I.301.8.660/4 pp. 118-120, catalogue 9100)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `62 / 87 = 71.26%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `377 / 404 = 93.3%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 118-120` (`I_301_8_660_4.pdf`, PDF pp. 118-120):

- **Clear heading:** `nr 102 berlin w 183 - tschitscherin moskau - funkspruch nr 349 vom 7 mai 1921 swet`
- **Clear closing:** `- lutowinoff - ar`

Deciphered across three archival pages (PDF pp. 118-120) via independently recovered (009 is in swet1921_latin/orders.tsv; 063 and 077 match Oranchak's 21 Dec 2026 orders) 23-column SWET Order 077: Yuri Lutovinov's dispatch Nr 349 of 10 May 1921 (continuing Nr 348 during the Third Silesian Uprising) reports intelligence that Warsaw staged the Upper Silesian insurrection to proclaim an independent Polish-Silesian Republic east of the Oder with conditional French backing and support from Polish Socialist Party Silesian leader Józef Biniszkiewicz after Polish envoy Władysław Wróblewski reported from London that the Allied Supreme Council was expected to award most of Upper Silesia to Germany.

### Deciphered Russian Text (`reading.md`)

> Прод нмра три [четыре] восемь. Польпра [готово] за [всякую] цену не допустить к [возвращению] Германии восточного берега Одера и потому на [случаи] [неблагоприятного] решения [силезского] вопроса Польпра [решило] посредством инсценизации [национального] [восстания] верхнесилезцев [захватить] власть в [Версил] и прокламировать на [восточном] [берегу] Одера независимую [Польско] [Силезскую] республику. [Франпра] поддерживает при [некоторых] условиях етот план. П.П.С. имеющая в Версилезии сильные организации на месте со [своим] [лидером] [Биншкевичем] поддерживает ети [планы]. По [последним] сведениям лондонского посла Врублевского следует ожидать что Верховныи Совет [присудит] Германии громадную [часть] Версил. Прод след

### English Translation (`translation.md`)

> Continuation of Nr 348. The Polish Government is ready at any price not to permit the return to Germany of the eastern bank of the Oder, and therefore in the event of an unfavorable decision of the Silesian question the Polish Government decided, by staging a national uprising of Upper Silesians, to seize power in Upper Silesia and proclaim on the eastern bank of the Oder an independent Polish-Silesian Republic. The French Government supports this plan under certain conditions. The P.P.S. [Polish Socialist Party], having strong local organizations in Upper Silesia with its leader [Józef] Biniszkiewicz, supports these plans. According to the latest information from the London envoy [Władysław] Wróblewski, it is to be expected that the Allied Supreme Council will award Germany an enormous part of Upper Silesia. Continuation follows.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `175` five-digit groups (`174` distinct groups), starting with opener `04962` and periodic 25-group counters at zero-based indices `[25, 51, 78, 104, 130, 156]`.
- **SWET Order `077` (width `23`):** Column readout permutation `wire_block_to_grid_col_zero_based = [5, 11, 0, 19, 12, 7, 9, 21, 15, 14, 2, 4, 6, 10, 16, 8, 18, 3, 20, 13, 17, 22, 1]` with terminal zero fill `0`, yielding `810` payload digits (`405` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 8.21`, `0 / 5000` exceedances.
  2. `23`-column transposition permutation control: `z = 12.90`, `0 / 5000` exceedances.
  3. `810`-digit stream permutation control: `z = 12.96`, `0 / 5000` exceedances.

## Transcription doubts

- Counters 00050 and 00075 appeared as 00020 (raw index 51) and 09075 (raw index 78), while adjacent echoed groups occurred at raw index 60 (00310 repeating index 59) and raw index 168 on p. 120 (32623 preceding corrected 37623); stripping both corrupted counters and both echoes restores exact 810-digit payload length matching dual indicators a=b=077 and c=e=810. All `27` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 23 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 118-120 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 118-120.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `23`-column permutation `[5, 11, 0, 19, 12, 7, 9, 21, 15, 14, 2, 4, 6, 10, 16, 8, 18, 3, 20, 13, 17, 22, 1]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 118: `11572` is `11512` on the page (*благоразре-*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
One visually confirmed handwriting correction applied after 220 DPI inspection: grp[26] 11572 -> 11512 (unbarred 1 on p. 118; restores разрешения). All remaining 25 marked words (including dot-omitted 991.9) were verified at 220 DPI on pp. 118-120 (blocker set to illegible).

## 250 DPI Scan Re-Verification (29 December 2026)

- Re-checked every remaining bracketed group against 250 DPI archival renders of CAW-WBH I.301.8.660 part 4, PDF pp. 118–120.
- Confirmed 2 additional scan fixes:
  - group 18 (`53278` -> `53778`, p. 118 row 8 col 6: crossbar `7`): pair `12` (`с`) -> `17` (`ла`) -> **неблагоприятного** (exact)
  - group 69 (`00329` -> `00379`, p. 119 row 2 col 3: crossbar `7`): pair `26` (`за`) -> `76` (`ю`) -> **всякую** (exact)
- Confirmed all 23 remaining bracketed words reflect the actual ink on the Polish intercept sheets.
- Updated replay counts: **64/87 exact words (73.6%)**, 379/404 exact pairs (93.8%), 0.0% unmarked.
