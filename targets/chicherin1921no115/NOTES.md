# chicherin1921no115: Georgy Chicherin (relaying Lev Karakhan with postscript by Karl Radek) to Pawel Lapinski in Berlin, Moscow to Berlin, 13 April 1921: SWET Radiogram Nr 115 (1223/s) on Karakhan's appointment as Soviet Ambassador to Warsaw (CAW-WBH I.301.8.660/3 pp. 132-133, catalogue 9198)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read (strict unbracketed cipher-word share `60 / 62 = 96.77%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `235 / 237 = 99.2%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 132–133, Funkspruch Nr 115 (1223/s)` (https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=132; archive scans not redistributed):

- **Clear heading / docket:** `Torun 3087 odebrano dnia 15.4.1921 09 godz. 00 min. przez Elert przepis. Zymanski | nr 115 swet | [closing p. 133] 13 april 1921 nr 1223/s Tschitscherin ar -`
- **Dual SWET decimal indicators:** early `7840929284 (039 / 474)`, late `1904944604 (039 / 474; Moscow->Berlin format; terminal 94230 gives fill=1; counter 00025 received as 00085 at idx 19; duplicate 45975 at idx 79 dropped)` (`474` payload digits = `237` digit pairs, terminal zero fill `1`).

Moscow-to-Berlin SWET Radiogram Nr 115 (1223/s) of 13 April 1921 from Georgy Chicherin relaying Lev Karakhan (with a postscript by Karl Radek) to Pawel Lapinski (CAW-WBH I.301.8.660/3 pp. 132–133, catalogue 9198 — jointly recovering novel 30-column Order 039 with #9062 and blindly confirmed on #9006 and #9096): Karakhan announces his appointment as Soviet ambassador to Warsaw after the Treaty of Riga, invites Lapinski to join him as counselor or consultant noting Warsaw has a direct wire to Moscow, and Karl Radek adds a personal endorsement urging Lapinski to accept.

### Deciphered Text (`reading.md`)

> Лапинскому. Я назна[че]н послом Варшаву был бы вам очень обязан если бы согласились поехать со мнои в качестве советника или консультанта в зависимости от вашего решения хотя бы на первое время. Если согласитесь известим польское правите[ль]ство. Ваша общеосведомительная работа ничего не потеряет из Варшавы имеем прямои провод в Москву. Карахан. Приписка тов. Радека. Вполне согласен с Караханом и настаиваю на его предложении

### English Translation (`translation.md`)

> To Lapinski [Pawel Lapinski / Lewinson]. I have been appointed ambassador [to] Warsaw; I would be greatly obliged to you if you would agree to come with me as counselor or consultant, depending on your decision, at least for the initial period. If you agree, we will notify the Polish government. Your general intelligence/information work will lose nothing: from Warsaw we have a direct wire to Moscow. Karakhan [Lev Karakhan]. Postscript by Comrade Radek [Karl Radek]: I fully agree with Karakhan and urge acceptance of his proposal.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 8.15`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 11.24`, `0 / 5000` exceedances.
  3. `474`-digit payload stream permutation control (5,000 trials): `z = 11.30`, `0 / 5000` exceedances.

## Transcription doubts

- `34977`, `37281`, `11020`, `29241`, `40319`, `43317`, `01691` (pp. 132 of I_301_8_660_3.pdf) - read: `34977`, `37281`, `11020`, `29241`, `40319`, `43317`, `01691`; checked: image, decode; zoomed native crops distinguish Zymanski's crossed `7` from uncrossed `1`, cursive `0`, `2`, and `3`, resolving seven 1-pass handwriting misreads and leaving only two 1-digit slips in the entire 62-word message.
- `00085` (raw index 19) and `45975 45975` (raw indices 79–80) - read: counter `00025` received as `00085` and repeated group `45975` (first copy dropped); checked: image, decode; dropping the repeated `45975` gives exact 26-group counter spacing (`19 -> 45 -> 71 -> 98`) and exact 474-digit payload matching dual indicator `039/474`.

## Remaining gaps

- 2 bracketed word(s) (`назна[че]н` from `32141`, `правите[ль]ство` from `44748`) - blocker: illegible; single-witness 1921 Torun intercept copy (`I.301.8.660/3 pp. 132–133`) with two isolated 1-digit reception slips.

## Escalation

- [x] siblings: solved jointly with `#9062` (`kopp1921no193`) and confirmed blindly on held-out `#9006` (`kopp1921no639`) and `#9096` (`chicherin1921no181`); no duplicate intercept copy of Nr 115 located.
- [x] clear-pages: inspected pp. 132–133 of `I_301_8_660_3.pdf`; only clear Torun station header and closing `13 april 1921 nr 1223/s Tschitscherin` appear, no contemporary decipherment.
- [x] known-keys: verified unchanged frozen `targets/swet1921/key.tsv` and checked all published SWET orders before recovering novel 30-column Order `039`.
- [x] print: checked *DVP SSSR* vol. IV, Lenin PSS vol. 52 references to Radek/Lapinski, and Oranchak's live SWET page (explicitly `not read`); no prior solution exists.
- [x] key-rebuild: recovered full 30-column Order `039` permutation; all 30 columns are uniquely fixed (235/237 exact pairs = 99.2%, 60/62 exact words = 96.8%, meeting the 95% full-read bar).
- [x] retry: re-examined every digit on zoomed crops of pp. 132–133; the only two remaining bracketed words reflect verbatim 1-digit slips (`32141`, `44748`).

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
