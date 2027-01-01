# chicherin1921no165: Georgy Chicherin to Viktor Kopp for Aaron Sheinman, Moscow to Berlin, 2 May 1921: SWET Radiogram Nr 165 inquiring urgently about Kopp's departure and negotiations on the Soviet counter-draft (CAW-WBH I.301.8.660/4 p. 87, catalogue 9102)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `29 / 35 = 82.86%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 26-column SWET Order `008`; `111 / 117 = 94.9%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF p. 87` (`I_301_8_660_4.pdf`, PDF p. 87):

- **Clear heading:** `nr. 15 w 70 2/5 r. 17.50 kopp berlin maasen strasse neun - no 165 swet -`
- **Clear closing:** `2/5 1921 no 2024/c - tschitscherin ar.`

Foreign Commissar Georgy Chicherin wires Berlin (Nr 165 of 2 May 1921) for Soviet financier/diplomat Aaron Sheinman, complaining of having received no report since Sheinman's assumed arrival in Berlin and demanding immediate word on Viktor Kopp's recall departure and whether negotiations on the Soviet counter-draft agreement have opened.

### Deciphered Russian Text (`reading.md`)

> Для Шеимана. Не имеем от вас никаких [сведении] полагаем что [вы] уже приехали но нас о том не [осведомили]. В каком положении вопрос об отезде [Коппа]. [Начались] ли переговоры о [нашем] контрпроекте немедленно осведомте нас

### English Translation (`translation.md`)

> For Sheinman. We have no information whatsoever from you; we assume that you have already arrived, yet did not inform us of that. In what state is the question of Kopp's departure? Have negotiations begun on our counter-draft? Inform us immediately.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `55` five-digit groups (`55` distinct groups), starting with opener `40682` and periodic 25-group counters at zero-based indices `[25, 51]`.
- **SWET Order `008` (width `26`):** Column readout permutation `wire_block_to_grid_col_zero_based = [17, 22, 23, 11, 15, 0, 3, 9, 7, 18, 1, 19, 16, 2, 5, 8, 12, 21, 6, 4, 10, 13, 20, 14, 24, 25]` with terminal zero fill `4`, yielding `236` payload digits (`118` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 5.91`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control: `z = 6.97`, `0 / 5000` exceedances.
  3. `236`-digit stream permutation control: `z = 7.00`, `0 / 5000` exceedances.

## Transcription doubts

- All 55 raw groups on PDF p. 87 stand complete with exact counters 00025 and 00050 at indices 25 and 51, matching dual indicators a=e=008 and b=c=236 (terminal zero fill = 4) under 26-column Order 008. All `6` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 6 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf p. 87 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF p. 87.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `26`-column permutation `[17, 22, 23, 11, 15, 0, 3, 9, 7, 18, 1, 19, 16, 2, 5, 8, 12, 21, 6, 4, 10, 13, 20, 14, 24, 25]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.
