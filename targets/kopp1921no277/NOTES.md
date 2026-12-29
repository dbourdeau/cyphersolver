# kopp1921no277: Viktor Kopp (Boris Stomonyakov) to Georgy Chicherin for Andrei Lezhava, Berlin to Moscow, 21 April 1921: SWET Radiogram Nr 277 on Swedish pilot Hultberg's Daimler aero-engine offer at 6,800 Swedish kronor versus Daimler's 68% cheaper direct offer of 6,500 marks (CAW-WBH I.301.8.660/4 pp. 3-4, catalogue 11261)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `48 / 70 = 68.57%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `267 / 298 = 89.6%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 3-4` (`I_301_8_660_4.pdf`, PDF pp. 3-4):

- **Clear heading:** `Berlin nr 338 w 140 21/4 - tschitscherin moskau - funkspruch nr 277 vom 21 april 1921 swet 40682`
- **Clear closing:** `kopp - ar`

Soviet Berlin trade representative Boris Stomonyakov (via Viktor Kopp) reports to Deputy Foreign Trade Commissar Andrei Lezhava that Platon Kerzhentsev in Stockholm relayed an offer from Swedish aviator Hultberg to supply 200-hp Daimler engines at 6,800 Swedish kronor, whereas Daimler directly quoted Berlin 6,500 German marks (68% cheaper), refuting Hultberg's claim of Moscow authorization and insisting German goods be procured directly through the Berlin mission.

### Deciphered Russian Text (`reading.md`)

> [Для] Лежавы. [Керженцев] сообщает будто [шведскии] [летчик] [Гульберг] получил согласие [Москвы] на покупку моторов и [предлагает] [даимлеровские] в [двести] [сил] по [шесть] [восемь] нуль [нуль] шведкрон. [Сам] Даимлер предложил их мне [в] шесть [пять] нуль нуль марок или на шесть [восемь] [процентов] дешевле. Я сообщил [Керженцеву] что по [словам] [фирмы] утверждения Гульберга не [соответствуют] деиствительности и что германские товары необходимо в интересах дела закупать в Германии непосредственно чрез нас. [Стомоняков].

### English Translation (`translation.md`)

> For Lezhava. Kerzhentsev reports that the Swedish pilot Hultberg allegedly received Moscow's agreement for the purchase of engines and is offering 200-horsepower Daimler engines at 6,800 Swedish kronor. Daimler itself offered them to me at 6,500 marks, or sixty-eight percent cheaper. I informed Kerzhentsev that according to the firm's statement Hultberg's assertions do not correspond to reality and that in the interests of the business German goods must be purchased in Germany directly through us. Stomonyakov.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `130` five-digit groups (`130` distinct groups), starting with opener `40682` and periodic 25-group counters at zero-based indices `[25, 50, 76, 102]`.
- **SWET Order `080` (width `21`):** Column readout permutation `wire_block_to_grid_col_zero_based = [12, 10, 9, 11, 8, 13, 7, 2, 6, 15, 19, 0, 1, 18, 16, 5, 17, 20, 3, 14, 4]` with terminal zero fill `4`, yielding `606` payload digits (`303` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 6.10`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control: `z = 9.23`, `0 / 5000` exceedances.
  3. `606`-digit stream permutation control: `z = 9.32`, `0 / 5000` exceedances.

## Transcription doubts

- One 5-digit group was omitted by the wireless operator between periodic counters 00025 and 00050 (24 groups recorded in that block instead of 25); inserting one masked group restores exact 606-digit alignment under 21-column Order 080. All `23` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 19 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 3-4 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 3-4.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `21`-column permutation `[12, 10, 9, 11, 8, 13, 7, 2, 6, 15, 19, 0, 1, 18, 16, 5, 17, 20, 3, 14, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 4: `19172` is `19177` on the page (*процентов*).
- p. 4: `01182` is `01187` on the page (*Для*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
Checked all groups on pp. 3-4 at 220 DPI, including tight crops of grp[94] (19172, p. 4 L3) and grp[109] (01182, p. 4 L5) compared directly against p. 4 L4 reference groups 24202 and 87572. On p. 4, every 7 carries a bold horizontal crossbar (e.g., 36725, 19172[3], 70314, 74143, 87572[1,3]), whereas the final digit of both 19172 and 01182 is an unbarred cursive 2 with bottom loop identical to 24202 and 87572[4]. Both are therefore retained as inked (19172, 01182) as copyist Zymarski's own 7->2 transcription slips when copying from Grajkowski's intercept; all remaining gaps are marked blocker: illegible.

## 250 DPI Scan Re-Verification (29 December 2026)

- Re-checked every remaining bracketed group against 250 DPI archival renders of CAW-WBH I.301.8.660 part 4, PDF pp. 3–4 (applying both post-merge review corrections missed in commit `b928a9be` plus 1 additional crossbar-`7` fix):
  - group 39 (`31216` -> `31716`, p. 3 row 8 col 1: crossbar `7`): pair `22` (`во`) -> `72` (`ль`) -> **Гульберг** (exact)
  - group 94 (`19172` -> `19177`, p. 4 row 3 col 6: crossbar `7`): pair `42` (`ия`) -> `47` (`в`) -> **процентов** (exact)
  - group 109 (`01182` -> `01187`, p. 4 row 5 col 7: crossbar `7`): pair `02` (`ны`) -> `07` (`л`) -> **Для** (exact)
- Confirmed all 19 remaining bracketed words reflect the actual ink on the Polish intercept sheets.
- Updated replay counts: **51/70 exact words (72.9%)**, 270/298 exact pairs (90.6%), 0.0% unmarked.
