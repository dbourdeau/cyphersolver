# kopp1921no639: Viktor Kopp (relaying Zarkh) to Georgy Chicherin for Andrei Lezhava, Berlin to Moscow, 12 July 1921: SWET Radiogram Nr 639 on inability to execute No. 326/4203 due to lack of free cash (CAW-WBH I.301.8.660/3 p. 40, catalogue 9006)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read (under 45% of the words exact; strict unbracketed cipher-word share `13 / 29 = 44.83%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `91 / 100 = 91.0%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 40 (middle dispatch), Funkspruch Nr 639` (https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=40; archive scans not redistributed):

- **Clear heading / docket:** `nr 126 Berlin -tschitscherin moskau -funkspruch nummer 639 vom 12 juli 1921 swet | [closing] Kopp`
- **Dual SWET decimal indicators:** early `1540974982 (039 / 222)`, late `4221285829 (222 / 039; terminal 29000 gives fill=3; counter 00025 received as 00654 at exact slot 25; 2 missing groups after 00025 masked before raw indices 29 and 44)` (`222` payload digits = `111` digit pairs, terminal zero fill `3`).

Berlin-to-Moscow SWET Radiogram Nr 639 of 12 July 1921 from Viktor Kopp (relaying Zarkh) to Georgy Chicherin for Andrei Lezhava (CAW-WBH I.301.8.660/3 p. 40, catalogue 9006 — blind zero-free-parameter held-out confirmation of novel 30-column Order 039 recovered on #9062/#9198): informs Lezhava that immediate execution of his 10 July order No. 326/4203 is impossible due to lack of free cash (same-day trade series No. 203 as kopp1921no637 / #9023, clarifying the Berlin trade official's surname Zarkh).

### Deciphered Text (`reading.md`)

> Следующ[ее] дл[я] Ле[ж]авы Ваша от десятого июл[я] но[ме]р три два ше[с]ть дро[бь] че[т]ыре два ноль три немед[ленно]е [и]сполнение невозможно [за] от[с]утствием свободнои [на]лич[н]ости. Номе[р] два ноль т[р]и [б?] Зарх.

### English Translation (`translation.md`)

> The following for Lezhava [Andrei Lezhava, Deputy People's Commissar for Foreign Trade]: Your dispatch of 10 July No. 326/4203. Immediate execution is impossible due to the lack of free cash on hand. No. 203/[b?]. Zarkh.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 5.28`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 6.73`, `0 / 5000` exceedances.
  3. `222`-digit payload stream permutation control (5,000 trials): `z = 6.78`, `0 / 5000` exceedances.

## Transcription doubts

- `50622` and `80588` (p. 40 middle dispatch of I_301_8_660_3.pdf) - read: `50622`, `80588`; checked: image, decode; zoomed crop of the purple-ribbon typescript confirms faint `6` and `8`.
- `00654` (raw index 25) and two missing groups after index 25 - read: counter `00025` corrupted in wireless reception to `00654` at exact slot 25, with 2 dropped body groups masked before raw indices 29 and 44; checked: image, decode; dropping counter `00654` and masking 2 groups yields exact 222-digit payload matching dual indicator `039/222` and continuous Russian.

## Remaining gaps

- 16 bracketed word(s) affected by 2 missing groups after counter `00025` (`00654`) plus isolated single-digit reception slips - blocker: illegible; single-witness Polish typescript intercept (`I.301.8.660/3 p. 40`) with no parallel copy located.

## Escalation

- [x] siblings: checked same-day Berlin trade series `#9023` (`kopp1921no637`, Nr 637 / No. 203/a, 12 July 1921) and applied novel 30-column Order `039` recovered from `#9062` + `#9198` blindly with zero free parameters.
- [x] clear-pages: inspected p. 40 of `I_301_8_660_3.pdf`; only clear radio header (`nr 126 Berlin ... funkspruch nummer 639 vom 12 juli 1921 swet`) and `Kopp` appear, no contemporary decipherment.
- [x] known-keys: applied unchanged frozen `targets/swet1921/key.tsv` and novel 30-column Order `039` recovered from `#9062` + `#9198`.
- [x] print: checked *DVP SSSR* vol. IV and David Oranchak's live SWET table (`#9006` explicitly `not read`); no prior solution exists.
- [n/a] key-rebuild: exact 30-column Order `039` from `#9062` + `#9198` was applied completely unchanged with zero refitting so `#9006` serves as a strict blind held-out confirmation.
- [x] retry: re-examined every faint digit on the zoomed crop of p. 40; remaining bracketed letters stem from the 2 missing groups and isolated 1921 reception slips.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Victor Kopp, Berlin, to Chicherin, Moscow, 12 July 1921](https://www.ww1ciphers.com/m/9655) (his count: deciphered). 72% of his words stand without brackets; our key on our transcription gives 21% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
