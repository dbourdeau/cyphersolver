# kopp1921no193: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 7 April 1921: SWET Radiogram Nr 193 on Bekir Sami Bey's London Conference diplomacy, British guarantees to Ankara, Armenia, the Baghdad Railway, French efforts to detach Turkey from Soviet Russia, the Greek offensive, Berzin, and Fedorovsky (CAW-WBH I.301.8.660/3 pp. 101-102, catalogue 9062)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict unbracketed cipher-word share `86 / 107 = 80.37%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `436 / 458 = 95.2%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 101–102, Funkspruch Nr 193` (https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=101; archive scans not redistributed):

- **Clear heading / docket:** `Torun 2963 odebrano dnia 9.IV.1921 11 godz. 40 min. przez Elert przepis. Zymanski | nr 100 berlin w 207 - tschitscherin moskau - funkspruch nummer 193 vom 7 april 1921 swet -- | [closing p. 102] - Kopp -`
- **Dual SWET decimal indicators:** early `2704920518 (039 / 918)`, late `7126892409 (918 / 039; terminal 19000 gives fill=2; duplicate 79454 before 79445 at idx 120 dropped; 0 missing groups)` (`918` payload digits = `459` digit pairs, terminal zero fill `2`).

Berlin-to-Moscow SWET Radiogram Nr 193 of 7 April 1921 from Viktor Kopp to Georgy Chicherin (CAW-WBH I.301.8.660/3 pp. 101–102, catalogue 9062 — jointly recovering novel 30-column Order 039 with #9198 and confirmed blindly on #9006 and #9096): reports an informant's meeting with Ankara Foreign Minister Bekir Sami Bey after the London Conference — British guarantees on six vilayets, Armenia, and the Baghdad Railway, French efforts to split Ankara from Moscow, Bekir Sami's resentment over unfulfilled Soviet arms promises, British financing of the Greek offensive from Egypt, routing of No. 191 to Jan Berzin (GRU), and a Gosizdat credit note from Fedorovsky.

### Deciphered Text (`reading.md`)

> [Зи]на беи сообща[ет] следующее о своем свидании с Бе[к]и[р] Сами. Англия гарантировала ангорпра шесть вилаиетов вопрос об Армении отложен на неопределенное время [с] тем однако [ч]то ни[ка]кие [со]глашения Турции с А[р]мениеи или ее частью не будут име[ть] [об]язательнои силы. В Сирии Багдадская желдоро[га] остается в руках турок. Линия Франции своди[тся] к [по]кровительству ангорпра с тем чтобы ото[р]вать Турцию [от] Совроссии. Ли[ч]но Бекир Сами ве[де]т франкофильскую линию ибо чрезвычаино недоволен Москвои которая не с[дер]жала своих обещ[ан]ии о поддержке турок оружием. Греческое наступление финансируется Англиеи [и] поддерживается оружием из Египта. Абзац номер сто девяносто первыи передается в "е.о." Берзину. Абзац копия Госиздату. Кредит пять миллионов шесть[со]т тысяч получил. Федоровскии.

### English Translation (`translation.md`)

> [Ziya/...] Bey reports the following concerning his meeting with Bekir Sami [Kunduh, Foreign Minister of the Ankara Grand National Assembly]. Britain has guaranteed the Ankara government six vilayets; the Armenian question has been postponed indefinitely, on condition, however, that no agreements between Turkey and Armenia or any part of it shall have binding force. In Syria, the Baghdad Railway remains in Turkish hands. France's line amounts to patronizing the Ankara government in order to detach Turkey from Soviet Russia. Personally, Bekir Sami pursues a Francophile line, as he is extraordinarily dissatisfied with Moscow, which failed to keep its promises to support the Turks with arms. The Greek offensive is financed by Britain and supported with arms from Egypt. Paragraph. Number 191 is being passed to 'E.O.' Berzin [Jan Berzin, Red Army Intelligence / GRU]. Paragraph. Copy to Gosizdat [State Publishing House]. Received credit of five million six hundred thousand. Fedorovsky.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `30`-column SWET Order `039` permutation `[1, 23, 4, 19, 13, 15, 6, 8, 27, 29, 11, 7, 26, 9, 12, 14, 16, 25, 17, 22, 5, 10, 20, 24, 3, 0, 2, 28, 21, 18]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 6.59`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 11.08`, `0 / 5000` exceedances.
  3. `918`-digit payload stream permutation control (5,000 trials): `z = 11.22`, `0 / 5000` exceedances.

## Transcription doubts

- `82113`, `35741`, `90115`, `13339`, `58126`, `23001`, `69772`, `61491`, `27698`, `01020`, `95120`, `92409` (pp. 101–102 of I_301_8_660_3.pdf) - read: `82113`, `35741`, `90115`, `13339`, `58126`, `23001`, `69772`, `61491`, `27698`, `01020`, `95120`, `92409`; checked: image, decode; zoomed crops distinguish Zymanski's crossed `7` from uncrossed `1`/`3`, `6` from `0`, and `9` from `2`, resolving twelve 1-pass handwriting slips (and fixing late indicator `92409` -> `039`).
- `666922` (p. 101, row 9, underlined with squiggle, raw index 69) and `79454 79445` (p. 102, row 4, raw indices 120–121) - read: `66622` (stray `9` omitted) and duplicate `79454` dropped before corrected `79445`; checked: image, decode; the clerk underlined `666922` as an over-length 6-digit group (removing stray `9` restores both `франкофильскую` and `чрезвычайно`), and dropping duplicate `79454` restores exact 26-group counter spacing between `00100` and `00125`.

## Remaining gaps

- 21 bracketed word(s) affected by isolated 1921 wireless reception/encoding slips (including opening surname `[Зи]на беи` from literal `ьнабеи`) - blocker: illegible; single-witness Torun intercept copy (`I.301.8.660/3 pp. 101–102`) with no parallel station copy located.

## Escalation

- [x] siblings: solved jointly with `#9198` (`chicherin1921no115`, 96.8% exact words) and confirmed blindly on held-out `#9006` (`kopp1921no639`) and `#9096` (`chicherin1921no181`); no duplicate intercept copy of Nr 193 located.
- [x] clear-pages: inspected pp. 101–102 of `I_301_8_660_3.pdf`; only clear Torun station header and `- Kopp -` appear, no contemporary decipherment.
- [x] known-keys: verified unchanged frozen `targets/swet1921/key.tsv` and checked all published SWET orders before recovering novel 30-column Order `039`.
- [x] print: checked *DVP SSSR* vol. IV, historical accounts of Bekir Sami Bey's April 1921 diplomacy, and Oranchak's live SWET page (`#9062` explicitly `not read`); no prior solution exists.
- [x] key-rebuild: recovered full 30-column Order `039` permutation; all 30 columns are uniquely fixed and verified across multiple independent dispatches.
- [x] retry: re-examined every doubtful digit on zoomed crops of pp. 101–102; remaining bracketed letters stem from verbatim 1921 wireless reception slips.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
