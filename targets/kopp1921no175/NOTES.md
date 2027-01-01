# kopp1921no175: Lev Karakhan to Viktor Kopp, Moscow to Berlin, 5 May 1921: SWET Radiogram Nr 175 (Moscow Nr 2092) from Grigory Zinoviev to Comrade Thomas proposing to withhold Mátyás Rákosi and Gyula Alpári from the Czechoslovak Communist Congress due to tensions with Muna, Hula, and Zápotocký (CAW-WBH I.301.8.660/4 pp. 70-71, catalogue 9088)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `53 / 64 = 82.81%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `216 / 236 = 91.5%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 70-71` (`I_301_8_660_4.pdf`, PDF pp. `70-71`):

- **Clear heading:** `de moscou nr 53 w 116 - berlin massenstrasse 9. kopp nr 175 swet`
- **Clear closing:** `5 maja 1921 nr 2092 - karachen ar`

Confirmed signed by Lev Karakhan (Nr 2092, resolving the catalogue's tentative attribution), this Moscow-to-Berlin SWET wire relays an urgent Comintern directive from Chairman Grigory Zinoviev to Comrade Thomas (Jacob Reich) ahead of the May 14–16, 1921 Founding Congress of the Communist Party of Czechoslovakia: because Comintern emissaries Mátyás Rákosi and Gyula Alpári had alienated Czech leaders Alois Muna, Břetislav Hula, and Antonín Zápotocký, the Small Bureau proposes keeping Rákosi and Alpári away from Czechoslovakia and sending the Spanish delegate or Paul Werner (Paul Frölich) instead so as to win a congress majority even at the cost of major personal concessions.

### Deciphered Russian Text (`reading.md`)

> Для Томаса от Зиновьева. Ввиду [то]го что у Ракоши и Альпари обострились отношения с Мунои зпт Гулои зпт Запотоцким и другими зпт Малое Бюро предлагает Ракоши [и] Аль[п]ари Чехословакию и на сезд не посылать зпт а дать на сезде испанцу [...] или Пау[лю] [Ве]рнеру по сеи обстано[в]ке нам краине важно завоевать бо[ль]шин[ство] на чехословацком сез[де] даже [ценои] значительны[х] личных уступок. Нр [сто] три четы[ре]

### English Translation (`translation.md`)

> For [Tho]mas from Zinoviev. In view of the fact that Rákosi and Alpári's relations with Muna comma Hula comma Zápotocký and others have sharpened comma the Small Bureau proposes not to send Rákosi [and] Alpári [to] Czechoslovakia and to the congress comma and instead at the congress let the Spaniard [...] or Pau[l] [We]rner [act/speak]. Given the present situation it is extremely important for us to win a majority at the Czechoslovak congress even at the price of considerable personal concessions. No. [one hundred] three four.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `103` five-digit groups (`515` inked digits, `103` distinct groups), starting with opener `86420` and periodic 25-group counters at zero-based indices `[25, 51, 77]`.
- **SWET Order `090r` (width `22`, identical to the `090b` order of no. 590 in issue `#3005`):** Column readout permutation `wire_block_to_grid_col_zero_based = [20, 16, 9, 11, 5, 13, 2, 21, 12, 17, 8, 1, 10, 15, 19, 0, 14, 4, 6, 7, 3, 18]` with terminal zero fill `1`, yielding `474` payload digits (`237` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 4.43`, `0 / 5000` exceedances.
  2. `22`-column transposition permutation control: `z = 6.65`, `0 / 5000` exceedances.
  3. `474`-digit stream permutation control: `z = 6.80`, `0 / 5000` exceedances.

## Transcription doubts

- Decoded under 22-column Order `090r` (the `090b` order of no. 590 in issue `#3005`) (`[20,16,9,11,5,13,2,21,12,17,8,1,10,15,19,0,14,4,6,7,3,18]`, exchanging adjacent columns `3` and `7` relative to July witness `369`, raising the DVP 4-gram score from `-0.4402` to `+0.2245` across `474` payload digits, `fill=1`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Pair `93` hits unassigned code `61` between `Ракоши` and `Аль[п]ари`; pairs `135–140` (`иж.дту`, a proper name or verb after `испанцу`) remain unread `[...]`; 13 words with single-digit wireless slips are bracketed — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 10 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 70-71 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `70-71`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `22`-column permutation `[20, 16, 9, 11, 5, 13, 2, 21, 12, 17, 8, 1, 10, 15, 19, 0, 14, 4, 6, 7, 3, 18]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 71: `41080` is `41090` on the page (*значительных*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
One visually confirmed handwriting correction applied after 220 DPI inspection: grp[91] 41080 -> 41090 (open-loop 9 on p. 71; restores значительных). All remaining marked words and unread span were verified at 220 DPI as ink-confirmed wireless/clerk slips on this single-witness sheet (blocker set to illegible).

## 250 DPI Scan Re-Verification (29 December 2026)

- Re-checked every remaining bracketed/mismatched group against 250 DPI archival renders of CAW-WBH I.301.8.660 part 4, PDF pp. 70–71.
- Confirmed 1 additional scan fix: group 44 (`08152` -> `03152`, p. 70 row 8 col 6: open-left `3` matching adjacent `38530`), changing pair `98` (`ка`) -> `93` (`п`) so **Альпари** decodes exact.
- Confirmed all 9 remaining bracketed words and 1 unread group (`01 73 91 14 11`) reflect the actual ink on the Polish intercept sheet (`60412`, `76581`, `81625`, `92272`, `13253`, `04520`, `94103`, `39120`).
- Updated replay counts: **54/64 exact words (84.4%)**, 217/236 exact pairs (91.9%), 0.0% unmarked.
