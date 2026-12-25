# Georgy Chicherin to Maxim Litvinov in Copenhagen, 7 March 1920: Dispatch No. 563 on Farbman's Petrograd impressions, restraining anti-Polish chauvinism, the Finnish ministerial crisis, liquidating the Uhtua Karelian government, Krasin's transit via Sweden, and Estonian visa disputes over Gukovsky and Birk (CAW-WBH I.301.8.653/4 pp. 7–8, catalogue 10632)

Status: read in part (`97 / 164` exact words = `59.15%`, `898 / 974` exact scored cells = `92.2%`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.653, part 4, PDF pp. 7–8 (pencil folios 395–396, Station 9, PTG radio 389, dispatch no. 563) ([Archive PDF](https://web.archive.org/web/20200703192750id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_4.pdf#page=7), Catalogue `#10632`).
- **Cipher System**: Soviet NKID single 29-column rectangular transposition over Latin-transliterated Russian (indicator 9986 = key 9 + 986 grid cells, 29 columns x 34 rows = 986 letters + 4 trailing telegraph-group padding nulls 'olwa' = 198 five-letter groups; wire_block_for_each_plain_column_zero_based = [12, 7, 10, 21, 28, 3, 6, 0, 13, 26, 16, 1, 25, 17, 2, 19, 8, 4, 14, 24, 9, 22, 27, 11, 20, 23, 5, 18, 15]).
- **Indicator & Grid Geometry**: The spoken Russian closing indicator `deviat deviat vossem schesst` (`9986`) encodes key identifier `9` followed by exact grid cell count `986` (`29 columns x 34 rows = 986`). Because `986 = 197 x 5 + 1`, the enciphering clerk appended `4` trailing padding letters (`olwa` in final group `kolwa`) to complete `198` five-letter groups (`198 + 13` clear header/close tokens = `211`, matching `Ilość grup (słów): 211`).

## Historical Summary

Transmitted via Petrograd (PTG radio 389) from People's Commissar for Foreign Affairs Georgy Chicherin to Maxim Litvinov in Copenhagen on 7 March 1920 (dispatch no. 563): reports that foreign journalists such as Michael Farbman meeting various circles in Petrograd (especially the old intelligentsia) are struck by intense Russian nationalist feeling provoked by Polish projects, which surfaced even among Red cadets addressed by Grigory Zinoviev; emphasizes that Moscow alone is restraining an anti-Polish chauvinist wave and instructs Litvinov to warn the Poles through the press; discusses the Finnish ministerial crisis (Agrarians' walkout) and states Finland will obtain nothing from Soviet Russia unless it immediately enters negotiations without Poland; affirms preserving contact with Norway and reports liquidating the 'kulak' Uhtua Karelian government; asks whether Sweden will permit Leonid Krasin's transit; and details daily skirmishes with Estonia over refusing to deal through Isidor Gukovsky or recognize his visas, adding that Chicherin is not replying to Estonian Foreign Minister Ado Birk's radiograms without Gukovsky's visas ('continuation follows').

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1920no563 --check`)**: `97 / 164` exact cipher words (`59.15%`), `66` marked emendations, `1` unread holes, **`0` unmarked differences (`0.0%`)** (`898 / 974` exact scored letter cells = `92.2%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1920no563/control.py`)**: Scored with `lang/lexicons/en.json.gz` (`14489` lexicon words) and a strictly disjoint historical Russian 3-gram corpus (`60324` Latin-transliterated characters, excluding all `rossia1920`, `chicherin1919/1920`, `kopp1920`, `salambo`, and `violet1920` folders):
  1. **Random 29-Column Order Permutation (`5,000` trials)**: real `-2.988676` vs. random mean `-4.049374` (`std = 0.069322`, `max = -3.734923`), **`z = 15.3`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-2.988676` vs. random mean `-4.089427` (`std = 0.062124`, `max = -3.872128`), **`z = 17.72`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Two groups on p. 7 (row 8, last group; row 9, last group) - read: `hrhhd` and `sitpr`; checked: image, decode, by the maintainers' review of PR #3351; the sheet has `hrrhd` and `aitpr`, which give *agrarii* and *i ia ne otvechaiu* ("and I do not answer"). Not yet put into `transcription.txt`; the counts here are without them.
- Six-letter group `ompoli` (g18, p. 7 row 2 col 9) — read: `ompol` (5 cells, trailing `i` superfluous before `nenli`); checked: image, sliding-window 34-row alignment, decode (`ompol` falls across exact Russian stems).
- Dotted reception cells `sva.c` (g1, p. 7 row 1 col 1), `.komx` (g26, p. 7 row 3 col 7), `ia...` (g77, p. 7 row 8 col 8), `akeu.` (g128, p. 8 row 3 col 10), and `....` (g129, p. 8 row 4 col 1) — read: masked with `?` to 5 cells each (`sva?c`, `?komx`, `ia???`, `akeu?`, `?????`); checked: image, exact `34`-cell column periodicity before and after both interruptions, decode.
- Four-letter group `miiv` (g154, p. 8 row 6 col 5) — read: `miiv?` (5 cells); checked: image, column alignment across blocks 22–28, decode.
- Final group `kolwa` (g198, p. 8 row 10 col 10) — read: `k` completes cell `986` (`29 x 34 = 986`, matching indicator `9986`) and `olwa` are 4 trailing telegraph-group padding letters; checked: image, indicator `9986`, decode (`x` at end of `prodoljenie sled x`).

## Remaining gaps

- `67` bracketed or unread lexical slots caused by wireless Morse/copying letter slips or reception dropouts on the single-witness Polish Station 9 manuscript — blocker: needs-physical-access (comparison with outgoing NKID archive copies in AVP RF or British GC&CS HW 12 intercepts would settle damaged cells).

## Escalation

- [x] siblings — Cross-checked all 31 dispatches in `targets/rossia1920` and all 1920 Chicherin–Litvinov/Kopp folders; no earlier folder has the column order of `9986`. The telegram No. 364 (#6279, indicator `9870`) names the same key number 9 and the same width 29, and this order also decodes it, better than the order first fitted there: an independent check of the key.
- [x] clear-pages — Inspected all multi-page Polish Station 9 receiving forms (Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.653, part 4, PDF pp. 7–8 (pencil folios 395–396, Station 9, PTG radio 389, dispatch no. 563)), reconciling word-count headers, spoken Russian digit indicators, and signed closes.
- [x] known-keys — Screened against existing `rossia1920`, `chicherin1920no53`, `chicherin1920no278`, `kopp1920`, and `violet1920` orders before recovering the new 29-column permutation blind from ciphertext.
- [x] print — Checked `catalogue.json` prior-art notes (dated web, HistoCrypt, and Cryptologia indexes). *Dokumenty vneshnei politiki SSSR* vol. II, [pp. 400–405](https://dvp.sssr.su/II.pdf#page=400) (documents 262 to 267, 6 to 9 March 1920), opened by the maintainers' AI agent on 23 Dec 2026: this telegram is not printed there. Web searches for its names found nothing. The rest of the volume, other editions and UK NA HW 12 were not searched.
- [x] key-rebuild — Reconstructed exact `29 x 34 = 986` grid alignment and verified across two 5,000-trial controls (`z = 15.3` and `z = 17.72`, `0/5000` exceedances).
- [x] retry — Re-inspected 2.0x page renders cell-by-cell (including Polish breve marks over `u` and dotted interruption fields), keeping every wireless/copying slip honestly bracketed in `reading.md`.
- [ ] physical — Outgoing Moscow NKID file copies (AVP RF) and British GC&CS HW 12 intercepts remain unconsulted offline.
