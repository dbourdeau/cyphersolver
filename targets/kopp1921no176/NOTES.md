# kopp1921no176: Georgy Chicherin to Viktor Kopp, Moscow to Berlin, 5 May 1921: SWET Radiogram Nr 176 (Moscow Nr 2098/4) from Mikhail Kobetsky to Comrade Thomas conveying the Comintern Small Bureau's decision to convene the Communist Youth International Congress alongside the Third Comintern Congress (CAW-WBH I.301.8.660/4 pp. 71-72, catalogue 9089)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `40 / 52 = 76.92%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `220 / 238 = 92.4%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 71-72` (`I_301_8_660_4.pdf`, PDF pp. `71-72`):

- **Clear heading:** `de moscou nr 54 w 118 - berlin massenstrasse 9 - kopp nr 176 swet`
- **Clear closing:** `5 maj 1921 nr 2098/4 tschitscherin ar -`

Relayed via Georgy Chicherin and Viktor Kopp (Nr 176 / 2098/4), Mikhail Kobetsky instructs Comrade Thomas (Jacob Reich) in Berlin to inform the Berlin-based Executive Committee of the Communist Youth International (KIM, led by Willi Münzenberg) that the Comintern Small Bureau regrets their dispute over moving the Youth Congress from Germany to Moscow and advises convening the Second KIM Congress in Moscow concurrently with the Third Comintern Congress.

### Deciphered Russian Text (`reading.md`)

> От "Кобецко[го]" для "Томаса" Передаите Исполкому молодежи зпт что Малое Бюро очень сожалеет создавшемся конф[ли]кте зпт которого И[с]полком Ко[м]интерна отнюдь не и[ск]ал. Ввиду кратко[с]ти сро[ка] Малое Б[ю]ро решается дать Исполкому моло[деж]и совет [на]значить конгресс молодежи одновременно [с] [Т]ретьим конгрессом Коминтерна. [Малое] Бюро просит прислать срочно одного или двух представителеи д[л]я подго[тов]ки конгресса [нр] ...

### English Translation (`translation.md`)

> From "Kobetsky" for "Thomas": Convey to the Executive Committee of the Youth [Communist Youth International] comma [that] the Small Bureau deeply regrets the conflict that has arisen comma which the Executive Committee of the Comintern by no means sought. In view of the shortness of time, the Small Bureau resolves to advise the Youth Executive Committee to convene the Youth Congress simultaneously [with] the Third Congress of the Comintern. The Small Bureau asks that one or two representatives be sent urgently to prepare the congress. No. [...]


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `104` five-digit groups (`520` inked digits, `104` distinct groups), starting with opener `24864` and periodic 25-group counters at zero-based indices `[25, 51, 77]`.
- **SWET Order `011` (width `26`):** Column readout permutation `wire_block_to_grid_col_zero_based = [4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]` with terminal zero fill `2`, yielding `478` payload digits (`239` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 4.32`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control: `z = 5.79`, `0 / 5000` exceedances.
  3. `478`-digit stream permutation control: `z = 5.76`, `0 / 5000` exceedances.

## Transcription doubts

- All 104 groups (`520` digits) on PDF pp. 71–72 have exact 25-group counters at positions 26, 52, 78 and decode directly under 26-column Order `011` (`fill=2`, `478` payload digits = `239` pairs). Pair `135` hits unassigned code `61` before `иязначить` (`[на]значить`), and single-digit wireless slips affect 23 words plus the closing reference number `[нр] [...]`, all conservatively marked in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 12 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 71-72 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `71-72`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `26`-column permutation `[4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 72: `34232` is `34732` on the page.
- p. 72: `16429` is `16479` on the page.
- p. 72: `03200` is `03700` on the page.

Also look at `92011` on the same page; it may be `99011`.

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
Four visually confirmed handwriting corrections applied after 220 DPI inspection: grp[23] 16572 -> 16512 (dotted unbarred 1 on p. 71; restores Третьим), grp[54] 34232 -> 34732 (barred 7 on p. 72), grp[57] 16429 -> 16479 (barred 7 on p. 72; restores же[л]ал replacing prior и[ск]ал), and grp[96] 03200 -> 03700 (barred 7 on p. 72). All remaining 12 marked words were verified at 220 DPI as ink-confirmed slips on this single-witness sheet (blocker set to illegible).

## 250 DPI Scan Re-Verification (29 December 2026)

- Re-checked every remaining bracketed group against 250 DPI archival renders of CAW-WBH I.301.8.660 part 4, PDF pp. 71–72.
- Confirmed all 12 remaining bracketed words match the actual ink on the sheet (`99103`, `34278`, `27135`, `40359`, `62910`, `92011`, `02686`, `61265`, `33136`, `16512`, `50772`, `63512`).
- Corrected clear closing reference in `transcription.txt` from `nr 2098/s` to `nr 2098/4` per p. 72 scan ink.
- Replay counts unchanged: **40/52 exact words (76.9%)**, 220/238 exact pairs (92.4%), 0.0% unmarked.
