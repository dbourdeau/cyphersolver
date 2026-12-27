# kopp1921no205: Viktor Kopp (relaying Jacob Reich 'Thomas') to Georgy Chicherin / Comintern Moscow, Berlin to Moscow, 9 April 1921: SWET-Latin Radiogram Nr 205 reporting roll-call votes of the VKPD Central Committee on Clara Zetkin's resolution and Paul Levi after the March Action (CAW-WBH I.301.8.660/3 pp. 112-113, catalogue 11259)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `30 / 57 = 52.63%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921_latin/key.tsv` table and 22-column SWET Order `081`; `274 / 287 = 95.5%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 112-113` (`I_301_8_660_3.pdf`, PDF pp. `112-113`; witness crops: `archive scans (not redistributed): page_112_dispatch.jpg`, `archive scans (not redistributed): page_113_dispatch.jpg`):

- **Clear heading / docket:** `nr 136 berlin w 140 - tschitscherin moskau - funkspruch nr 205 vom 9 april 1921 - swet 79315`
- **Dual SWET decimal indicators:** early `1945113478`, late `2571865391` (`598` payload digits = `299` digit pairs, terminal zero fill `2`).

Relayed by Viktor Kopp in Berlin (SWET-Latin Radiogram Nr 205 of 9 April 1921, signed 'Thomas' = Jacob Reich, head of the Comintern West European Secretariat): reports the decisive 7–8 April 1921 VKPD Central Committee (Zentralausschuss) roll-call votes following the March Action and Paul Levi's expulsion crisis, recording Clara Zetkin's speech distancing herself from Levi, the 6–43–3 defeat of Zetkin's resolution, the 26–14 adoption of the Zentrale resolution, and rejection of an immediate extraordinary party congress.

### Deciphered Text (`reading.md`)

> F[o]rts[etzung]. [Z]e[tkin] sprach schw[ae]cher als i[h]re [Re]solution und zeigte merkliche Tendenzen des Abru[e]ckens von Levi. Kein ein[z]iger Disku[s]s[io]nsredner sprach fu[e]r [C]laras Resol[u]tion. Namentliche Abst[im]mung. Resolut[i]on [C]lara sechs fu[e]r dreiund[v]ierzig gegen drei Enthaltu[n]gen. [Re]solution Zentrale sechsundzwanzig fu[e]r vierzehn gegen ei[n] Vertrauen[s]v[o]tum [der] Zentrale neun St[im]menthaltung. Sof[o]rt[i]ge Einberufung Parteitag mit allen gegen elf St[im]men abgelehnt. Bitte Empf[an]g besta[e]tigen Thomas

### English Translation (`translation.md`)

> Continuation. Zetkin spoke more weakly than her resolution and showed noticeable tendencies of distancing herself from Levi. Not a single discussion speaker spoke in favor of Clara's resolution. Roll-call vote: Clara's resolution — 6 for, 43 against, 3 abstentions. Resolution of the Zentrale — 26 for, 14 against; vote of confidence in the Zentrale — 9 abstentions. Immediate convocation of a Party Congress rejected by all votes against 11. Please confirm receipt. Thomas [Jacob Reich].

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921_latin/key.tsv`, SHA-256 `f7c5266d59e693e6...`, zero cells modified) superenciphered by `22`-column SWET Order `081` permutation `[19, 18, 4, 11, 5, 13, 21, 8, 20, 6, 0, 3, 7, 14, 16, 12, 2, 17, 9, 1, 10, 15]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 9.35`, `0 / 5000` exceedances.
  2. `22`-column transposition permutation control (5,000 trials): `z = 8.17`, `0 / 5000` exceedances.
  3. `598`-digit payload stream permutation control (5,000 trials): `z = 8.39`, `0 / 5000` exceedances.

## Transcription doubts

- All four 25-group counters (`00025`..`00100`) align at exact intervals (`129` raw groups, `598` payload digits = `299` pairs, 22-column Order `081`, terminal zero fill `2` from `89500`), confirmed by both early (`081`, `598`) and late (`598`, `081`) decimal indicators — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- SWET-Latin encodes `i/u` shifts and phonetic spellings (`abstimumg`, `stimen`, `schierzig` slip) which are bracketed strictly where mechanical letters differ from normalized German — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 27 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 112-113 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `112-113`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921_latin/key.tsv` (`SHA-256: f7c5266d59e693e62346112717aef20ae432c1e1a1de6043ed4df6ee9111009c`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `22`-column Order `081` permutation `[19, 18, 4, 11, 5, 13, 21, 8, 20, 6, 0, 3, 7, 14, 16, 12, 2, 17, 9, 1, 10, 15]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
