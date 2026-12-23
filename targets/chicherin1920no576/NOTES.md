# Georgy Chicherin to Maxim Litvinov in Copenhagen, 8 March 1920: ROSSIA Series 321 Dispatch No. 576 (indicator 43975) on Hungarian communists' sea passage, cipher routing with Kopp, proposing Kharkiv for peace talks with Romania, Krasin vs. trade unions on foreign metalworkers, and relaying John Reed's Moscow telegram (CAW-WBH I.301.8.653/4 pp. 9–11, catalogue 10633)

Status: read in part (`109 / 185` exact words = `58.92%`, `816 / 972` exact scored cells = `84.0%`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.653, part 4, PDF pp. 9–11 (pencil folios 397–399, Station 9, PTG radio 396, series 321, dispatch no. 576) ([Archive PDF](https://web.archive.org/web/20200703192750id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_4.pdf#page=9), Catalogue `#10633`).
- **Cipher System**: Soviet NKID ROSSIA single 25-column rectangular transposition over Latin-transliterated Russian and English (ROSSIA Key 43, indicator 43975 = key 43 + 975 grid cells, 25 columns x 39 rows = 975 letters = 195 five-letter groups; wire_block_for_each_plain_column_zero_based = [18, 5, 19, 6, 4, 0, 21, 1, 9, 2, 12, 14, 10, 11, 15, 8, 24, 3, 16, 13, 20, 22, 17, 7, 23]).
- **Indicator & Grid Geometry**: The spoken Russian indicator `(rossia) tchetyre tri dewiat sem piat` (`43975`), repeated at the close on sheet 3, encodes ROSSIA key `43` followed by exact grid cell count `975` (`25 columns x 39 rows = 975 = 195 x 5`). Notably, readout block `0` (plaintext column 6, rows 1–5) happened to contain the five vertical Russian letters `n-a-m-e-s` (from `ve[n]gerskih`, `nelgzi[a]`, `more[m]`, `pro[e]zde`, `obratili[s]`), causing Polish operator Lutomski to write `names` at the end of clear preamble line 2 before cancelling it there and entering `names` in cell 1 of cipher row 3.

## Historical Summary

Transmitted via Petrograd (PTG radio 396) from Georgy Chicherin to Maxim Litvinov in Copenhagen on 8 March 1920 (series 321, dispatch no. 576, ROSSIA 43975): asks whether sea passage under a neutral flag can be secured for the Hungarian communists (noting Moscow has already approached Estonia via Isidor Gukovsky regarding transit and asking Litvinov to inform Viktor Kopp); inquires whether Moscow can regularly exchange cipher telegrams with Kopp through Litvinov or whether Litvinov holds a direct cipher with Kopp; notes a reply asking France to address itself to Litvinov and discusses German repatriation promises; proposes Kharkiv for peace negotiations with Romania jointly with Soviet Ukraine; confirms foreign workers and agronomists may be invited while noting ongoing disputes between trade unions and Leonid Krasin (who opposes inviting foreign metalworkers); instructs Kopp that POW doctors must be repatriated first; transmits the New York address ('Bovain, New York', repeated twice) for 'Dzhem'; and relays an English message from American journalist John Reed ('rid') in Moscow for Litvinov and ROSTA ('Had two weeks interesting and very encouraging stay Moscow; on return [...] expect see you soon, wiring our route [...]').

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1920no576 --check`)**: `109 / 185` exact cipher words (`58.92%`), `69` marked emendations, `5` unread holes, **`0` unmarked differences (`0.0%`)** (`816 / 972` exact scored letter cells = `84.0%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1920no576/control.py`)**: Scored with `lang/lexicons/en.json.gz` (`14489` lexicon words) and a strictly disjoint historical Russian 3-gram corpus (`60446` Latin-transliterated characters, excluding all `rossia1920`, `chicherin1919/1920`, `kopp1920`, `salambo`, and `violet1920` folders):
  1. **Random 25-Column Order Permutation (`5,000` trials)**: real `-3.172751` vs. random mean `-4.088207` (`std = 0.066043`, `max = -3.790352`), **`z = 13.86`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.172751` vs. random mean `-4.122715` (`std = 0.06222`, `max = -3.919263`), **`z = 15.27`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Opening cipher group `names` (g1, p. 9 row 3 col 1) — read: cipher group 1 (`n a m e s`), cancelled by operator Lutomski at the right end of clear preamble line 2 and re-entered in cell 1 of row 3; checked: image, indicator `43975` (`195 x 5 = 975 = 25 x 39`), decode (`n-a-m-e-s` supplies the exact vertical letters in column 6 rows 1–5 of `[vengerskih]`, `[nelgzia]`, `morem`, `[proezde]`, `[obratilis]`).
- Four-letter group `nkxm` (g25, p. 9 row 5 col 5) — read: `nk?xm` (5 cells, one medial stroke dropped in reception); checked: image, 5-position placement test across `W = 25`, decode.
- Cursive groups `oiuak` (g60, p. 9 row 8 col 10), `mugli` (g75, p. 9 row 10 col 5), and `wnrnk` (g86, p. 9 row 11 col 6) — read: 5-letter groups `oiuak`, `mugli`, `wnrnk` (relying on Lutomski's consistent breve mark over every `u`); checked: image, exact `39`-row column boundaries, decode.
- Dotted group `..cop` (g185, p. 10 row 10 col 5) and stray anticipatory `v` below `ciuzo` at bottom-left of p. 10 — read: `??cop` (5 cells) on p. 10, followed directly by `vccav` in cell 1 of sheet 3 (p. 11); checked: image, indicator `43975`, decode.

## Remaining gaps

- `76` bracketed or unread lexical slots caused by wireless Morse/copying letter slips or reception dropouts on the single-witness Polish Station 9 manuscript — blocker: needs-physical-access (comparison with outgoing NKID archive copies in AVP RF or British GC&CS HW 12 intercepts would settle damaged cells).

## Escalation

- [x] siblings — Cross-checked all 31 dispatches in `targets/rossia1920` and all 1920 Chicherin–Litvinov/Kopp folders; confirmed neither column permutation (`43975`) matches any previously recovered repository order.
- [x] clear-pages — Inspected all multi-page Polish Station 9 receiving forms (Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.653, part 4, PDF pp. 9–11 (pencil folios 397–399, Station 9, PTG radio 396, series 321, dispatch no. 576)), reconciling word-count headers, spoken Russian digit indicators, and signed closes.
- [x] known-keys — Screened against existing `rossia1920`, `chicherin1920no53`, `chicherin1920no278`, `kopp1920`, and `violet1920` orders before recovering the new 25-column permutation blind from ciphertext.
- [x] print — Checked `catalogue.json` prior-art notes (dated web, HistoCrypt, and Cryptologia indexes). *Dokumenty vneshnei politiki SSSR* vol. II, [pp. 400–405](https://dvp.sssr.su/II.pdf#page=400) (documents 262 to 267, 6 to 9 March 1920), opened by the maintainers' AI agent on 23 Dec 2026: this telegram is not printed there, but document 264 (p. 402), Chicherin's radio note no. 582 of 8 March to the Romanian prime minister Vaida-Voevod, proposes Kharkov as the place for the talks and asks for Ukraine to take part. That agrees with the sentence on Romania here, from outside the cipher. The rest of the volume, other editions and UK NA HW 12 were not searched.
- [x] key-rebuild — Reconstructed exact `25 x 39 = 975` grid alignment and verified across two 5,000-trial controls (`z = 13.86` and `z = 15.27`, `0/5000` exceedances).
- [x] retry — Re-inspected 2.0x page renders cell-by-cell (including Polish breve marks over `u` and dotted interruption fields), keeping every wireless/copying slip honestly bracketed in `reading.md`.
- [ ] physical — Outgoing Moscow NKID file copies (AVP RF) and British GC&CS HW 12 intercepts remain unconsulted offline.
