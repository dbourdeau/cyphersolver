# berlin1921no454: Berlin Mission (for Lutovinov from Michalski) to Georgy Chicherin, Berlin to Moscow, 30 May 1921: SWET Radiogram Nr 454 on Polish foreign policy, the Treaty of Riga, and the Upper Silesia crisis (CAW-WBH I.301.8.660/2 p. 81, catalogue 9191)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `75 / 116 = 64.66%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `30`-column SWET Order `007` permutation `[1, 6, 12, 9, 11, 23, 25, 7, 0, 2, 15, 22, 24, 26, 27, 4, 14, 17, 20, 8, 16, 21, 5, 10, 19, 3, 13, 29, 28, 18]`; `416 / 480 = 86.7%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 81` (`I_301_8_660_2.pdf`, PDF pp. `81`; witness crops: `archive scans (not redistributed): page_081_dispatch.jpg`):

- **Clear heading / docket:** `Berlin nr 109 216 10/6 .- | [top right] 220 | Tschitscherin Moskau wiederholung funkspruch numer 454 vom 30 maj 1921 swet | [bottom right red pencil flourish/mark]`
- **Dual SWET decimal indicators:** early `809?703050`, late `0830015657` (`960` payload digits = `480` digit pairs, terminal zero fill `0`).

Berlin-to-Moscow SWET Radiogram Nr 454 of 30 May 1921 (retransmitted 10 June 1921, CAW-WBH I.301.8.660/2 p. 81): relays report No. 107 from Soviet Warsaw informant 'Michalski' to Berlin deputy envoy Yuri Lutovinov (No. 2), analyzing how the Third Silesian Uprising has overshadowed Polish-Soviet tensions, consolidated acceptance of the Treaty of Riga, quieted Ukrainian federalist schemes, kept Polish business circles interested in Russian trade, and left only the NPR and PPS agitating over potential conflict with Germany.

### Deciphered Text (`reading.md`)

> Нр. сто семь от Михальс[ко]го. [Для] Лутовинов[а] нр [д]ва. Поворота в политике По[ль]ши по отношению к Совросии [не] замечается. Силезкии вопро[с] оттесни[л] все другие во[п]росы в том чи[сл]е и польс[ко] рускии. Ри[ж]скии мир [с]читается всеми прочны[м]. [И]деи его исправления изме[не]ния украинские федерали[ст]ские фантазии безусло[в]но похоронены. Торгово промы[ш]леные сферы продолжа[ют] обсуждать вопрос о торговле с Росиеи. Недавнии об[ме]н нот принят пресои сов[ер]ше[н]но спокоино. Даже в св[я]зи с силе[з]ким вопросом не[с]мотря на [к]рики пресы о [м]нимых военых приготовле[н]иях Германии нет обычны[х] у[ка]зании на общность деист[в]ии Германии и Росии. Воп[ро]с о Силезии отнюдь не об[ье]динил всех партии. Те[с]нее всего св[я]з[ь] н[ац]иональн[ои] рабоч[еи] [п]арти[и] и польск[ои] социа[л]истическ[ои] только ети две п[а]ртии готовы кричать даже о воине с Г[е]рманиеи [п]род с[л]

### English Translation (`translation.md`)

> No. 107 from Michalski. For Lutovinov, No. 2. No shift in Poland's policy toward Soviet Russia is observed. The Silesian question has pushed aside all other questions, including the Polish-Russian one. The Peace of Riga is regarded by everyone as durable. Ideas of revising or altering it and Ukrainian federalist fantasies are definitively buried. Commercial and industrial circles continue to discuss the question of trade with Russia. The recent exchange of notes was received by the press quite calmly. Even in connection with the Silesian question, despite press outcries about alleged German military preparations, the usual references to joint action by Germany and Russia are absent. The Silesian question has by no means united all parties. Closest of all is the link between the National Workers' Party and the Polish Socialist Party; only these two parties are ready to shout even of war with Germany. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `30`-column SWET Order `007` permutation `[1, 6, 12, 9, 11, 23, 25, 7, 0, 2, 15, 22, 24, 26, 27, 4, 14, 17, 20, 8, 16, 21, 5, 10, 19, 3, 13, 29, 28, 18]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 6.63`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 12.11`, `0 / 5000` exceedances.
  3. `960`-digit payload stream permutation control (5,000 trials): `z = 12.23`, `0 / 5000` exceedances.

## Transcription doubts

- All seven 25-group counters (`00025`..`00175`) align at exact 26-token intervals (`204` raw groups, `960` payload digits = `480` pairs, terminal zero fill `0`), matching both early (`007`, `960`) and late (`960`, `007`) decimal indicators under 30-column Order `007` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- One 4-digit group (`5427` at raw index `4` -> `54?27`) and three 6-digit operator typing slips (`263953` at `35` -> `63953`, `205994` at `128` -> `05994`, `708931` at `154` -> `70931`) restore exact 5-digit group alignment — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 41 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 81 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `81`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `30`-column Order `007` permutation `[1, 6, 12, 9, 11, 23, 25, 7, 0, 2, 15, 22, 24, 26, 27, 4, 14, 17, 20, 8, 16, 21, 5, 10, 19, 3, 13, 29, 28, 18]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
