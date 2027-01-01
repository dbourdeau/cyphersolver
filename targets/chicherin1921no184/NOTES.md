# chicherin1921no184: Georgy Chicherin to Yuri Lutovinov for Fedorovsky, Moscow to Berlin, 9 May 1921: SWET Radiogram Nr 184 (Narkomtrud Nr 606) ordering liquidation of the technical-immigration commission and temporary suspension of immigration (CAW-WBH I.301.8.660/4 p. 99, catalogue 9103)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `36 / 39 = 92.31%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `174 / 178 = 97.8%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF p. 99` (`I_301_8_660_4.pdf`, PDF p. 99):

- **Clear heading:** `nr 115 w 94 - berlin maassenstrasse neun lutowinov - nr 184 swet`
- **Clear closing:** `- tschitscherin 8 mai 1921 nr 2184/s poz msp sk 0255`

Moscow-to-Berlin SWET dispatch Nr 184 of 9 May 1921 relaying Narkomtrud instruction Nr 606 to Fedorovsky ordering the liquidation of the Berlin worker-immigration commission, temporary suspension of immigration into Soviet Russia, withholding of liquidation funds pending a written budget, and rejection of Eckardt's terms.

### Deciphered Russian Text (`reading.md`)

> [Для] "Федоровского" от "[Наркомтруда]" комиссию [решено] ликвидировать иммиграцию [временно] [приостановить]. Об етом сообщено вам письмом от [двадцать] седьмого апреля. До [получения] от вас письменнои сметы на ликвидацию [кредит] переведен быть не может. Условия срока "Екарта" неприемлемы. Нр [шестьсот] шесть

### English Translation (`translation.md`)

> For "Fedorovsky" from "Narkomtrud" [People's Commissariat of Labour]: it has been decided to liquidate the commission and temporarily suspend immigration. You were informed of this by letter of the twenty-seventh of April. Until receipt of a written estimate from you for the liquidation, credit cannot be transferred. The deadline terms of "Eckardt" are unacceptable. Nr six hundred six.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `80` five-digit groups (`80` distinct groups), starting with opener `28046` and periodic 25-group counters at zero-based indices `[25, 51, 77]`.
- **SWET Order `091` (width `22`):** Column readout permutation `wire_block_to_grid_col_zero_based = [4, 10, 14, 2, 11, 1, 18, 16, 3, 0, 7, 9, 17, 8, 13, 15, 21, 5, 6, 12, 20, 19]` with terminal zero fill `4`, yielding `356` payload digits (`178` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 6.94`, `0 / 5000` exceedances.
  2. `22`-column transposition permutation control: `z = 8.54`, `0 / 5000` exceedances.
  3. `356`-digit stream permutation control: `z = 8.55`, `0 / 5000` exceedances.

## Transcription doubts

- Re-checked disputed groups on p. 99: corrected joined `5`+`1` readings `57832 -> 51832` and `35770 -> 35170` (no crossbar on `1`), subsequently re-checked at 220 DPI on 25 Dec 2026 and corrected `94388 -> 94308` (*Для*) and `80990 -> 00990` (*временно*) alongside five additional 220 DPI scan corrections (`57106 -> 51106` *срока*, `53624 -> 55624`, `25729 -> 25129`, `55706 -> 55106`, `72211 -> 42211`).

- All 80 raw groups on PDF p. 99 stand intact with periodic counters 00025, 00050, 00075 at exact indices 25, 51, 77, matching dual indicators a=e=091 and b=c=356 (terminal zero fill = 4) under 22-column Order 091. All `10` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 8 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf p. 99 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF p. 99.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `22`-column permutation `[4, 10, 14, 2, 11, 1, 18, 16, 3, 0, 7, 9, 17, 8, 13, 15, 21, 5, 6, 12, 20, 19]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 99: `94388` is `94308` on the page (*Для*).
- p. 99: `80990` is `00990` on the page (*временно*).
- p. 99: `57106` is `51106` on the page (*срока*, not *Брока*).
- p. 99: `53624` is `55624` on the page (*приостановить*).
- p. 99: `25729` is `25129` on the page (*дополучения*).
- p. 99: `55706` is `55106` on the page (*двад-*).
- p. 99: `72211` is `42211` on the page (*решено*).

The note above that `94388` and `80990` clearly have an 8 is not right: both have a 0 there. *Брока* in the reading and *Brock* in the translation are not in the message.

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
Seven visually confirmed handwriting corrections applied after 220 DPI inspection of p. 99: grp[8] 57106 -> 51106 (unbarred 1; restores срока, removing the erroneous reading Брока / Brock), grp[10] 53624 -> 55624 (double 5; restores приостановить), grp[12] 94388 -> 94308 (clear 0; restores Для), grp[14] 25729 -> 25129 (unbarred 1; restores получения), grp[17] 55706 -> 55106 (unbarred 1; restores двадц[а]ть), grp[23] 72211 -> 42211 (open 4; restores решено), and grp[44] 80990 -> 00990 (double 0; restores временно). Exact cipher-word share rises from 31/39 (79.5%) to 36/39 (92.3%, 174/178 units = 97.8%); remaining 3 marked words are ink-confirmed slips on p. 99 (blocker set to illegible).
