# crimea1920no10: Closing of Soviet Radiogram Nr 10 on Registration of Crimean Prisoners of War and Refugees, 19 November 1920 (CAW-WBH I.301.8.655/3 p. 104, folio 343; catalogue 11172)

Status: in progress (29 Dec 2026: all five scan-check items from PR #3367 resolved against 300-dpi enlargements of p. 104; strict exact count is `8 / 22 = 36.4%` cipher words, with `146 / 153 = 95.4%` exact units and `0.0%` unmarked differences on `docs/_replay.py --check`, which reports `9 / 22 = 40.9%` exact words because its undivided aligner does not attach the trailing deleted `24 = д` of `юдинуд` to bracketed `[Юдину]`; 5,000-trial random permutation controls **`z = 11.85`** key-table and **`z = 8.70`** digit-shuffle, **`0 / 5,000` exceedances**; no write-up yet).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.655 part 3, PDF p. 104, folio 343 (closing no. 10)`
- **Source URL:** https://web.archive.org/web/20200703133914id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_3.pdf#page=104
- **Cipher family:** Unenciphered (no additive superencipherment) **1-to-1 monoalphabetic Russian 2-digit substitution cipher** over `01–32` (`25` confirmed letter assignments in `key.tsv`), grouped three pairs to a six-digit group (with one seven-digit operator slip `0060329` on row 9) with **`00` used as an explicit word-end filler** to pad individual words to six-digit group boundaries (`240000`, `030000`, `071000`, `151500`, `241400`, `320000`, `150700`, `212200`, `300000`, `150000`, `080600`, `?93200`, `223200`), and clear Russian punctuation (`tok`, `zpt`) interspersed.
- **Measured length:** `59` legible cipher groups (`57` distinct), yielding `157` non-null tokens (`153` mapped 2-digit pairs + `4` unmapped tokens `[18]`, `[68]`, `[?9]`, `[006]`) plus `20` `"00"` word-end padding pairs.
- **Cryptanalytic breakthrough & historical corroboration:** Observing that all valid 2-digit pairs fall strictly in `00–32` with `IC_pair = 0.0487` (`0.0471` excluding `00`) and that `00` occurs predominantly at word endings (`00` or `0000`), segmenting at `00` isolated `020329 150101 151500` (`AB C D EE DD` = `комиссии`, unique in Russian) and `060615 241400` (`AA И B C` = `ввиду`). Simulated annealing with a strictly 1-to-1 monoalphabetic table immediately resolved the entire surviving passage. Dated `19 noabra 1920 goda` (19 November 1920 — exactly three days after the Red Army completed the conquest of Crimea following General Wrangel's evacuation on 14–16 November 1920), the dispatch reports leaving prisoner matters to the Prisoners-of-War Commission (`комиссии [военнопленных]`) in view of their influx (`ввиду наплыва [таковых]`), and organizing jointly with the Executive Committee (`[исполкомом]`) a commission for the registration of prisoners and refugees of Crimea (`регистрация [пленных] и [беженцев] [Крыма]`) under the direction of the department (`[руководством] [отдела]`), closing `жду распоряжений` ("I await instructions", decoded letter for letter after fixing row 9 `071608`).

### Mechanical Output (`decryption.txt`)

`г[18]идюдинудохставляюкомиссиивоннопленнюхввидунаплыватаквыхорганизуетсесевместхоисполкмомкомисиярегистрацияплннынибеж[68]нцевкры[?9]аруководст[006]омотелаждураспоряжений`

### Edited Reading (`reading.md`)

> [грид] [Юдину] о [оставляю] комиссии [военнопленных] ввиду наплыва [таковых] [организуется] [совместно] [исполкомом] [комиссия] регистрация [пленных] и [беженцев] [Крыма] [руководством] [отдела] жду распоряжений

### English Translation (`translation.md`)

> [... to Yudin.] ... [concerning ...] [I leave] to the Prisoners-of-War Commission, in view of the influx of [such prisoners]. [Jointly with] the Executive Committee (*ispolkom*), a [commission] [is being organized for] the registration of [prisoners] and [refugees] of [Crimea], [under the direction] of the [department]. I await instructions. *(No. 10. 19 November 1920.)*

## 2. Quantitative Controls (`control.py`)

Evaluated strictly with the 25 confirmed 1-to-1 monoalphabetic pairs against a disjoint historical Russian Cyrillic 3-gram corpus (`1832` words, `11409` characters; `153` decoded characters):
1. **5,000-trial key-table permutation:** real score `-2.9810` vs null mean `-4.0766` (`sd = 0.0925`), **`z = 11.85`**, **`0 / 5,000` exceedances**.
2. **5,000-trial ciphertext digit-stream shuffle:** real score `-2.9810` vs null mean `-4.0867` (`sd = 0.1270`), **`z = 8.70`**, **`0 / 5,000` exceedances**.

## Scan check resolution (29 Dec 2026)

All five items from the maintainers' scan check on PR #3367 were verified against 300-dpi enlargements of p. 104 and applied:
1. **Row 4 `273202`** (was `283202`): confirmed `273202` on the scan. With `27 = т`, the decode becomes `таквых` (for `[таковых]`), and the unassigned code `28` disappears.
2. **Row 5 `270108`** (was `260108`): confirmed `270108` on the scan. The decode becomes `организуетсе` (for `[организуется]`), eliminating the `26 = г` mismatch.
3. **Row 9 `071608`** (was `071602`): confirmed `071608` on the scan. With `08 = е`, the final word decodes to `распоряжений` letter for letter and is now unbracketed and exact.
4. **Row 7 `683005` and row 9 `0060329`** (previously silently corrected to `083005` and `060329`): restored verbatim in `transcription.txt`. `replay.py` preserves `68` and the 3-digit slip `006` (stray leading `0` before `060329`) as unmapped tokens `[68]` and `[006]`, and `reading.md` brackets `[беженцев]` and `[руководством]` accordingly.
5. **Word count (`[Юдину]`):** `[Юдину]` remains bracketed in `reading.md` because the mechanical decode is `юдинуд` (`10 24 15 30 14 24`). `docs/_replay.py --check` passes with `0.0%` unmarked differences and reports `9 / 22` (`40.9%`) exact words (`146 / 153 = 95.4%` exact units; signs with multiple read values reduced from 4 to 2) because its undivided aligner (`DIVIDED = False`) does not attach the trailing deleted `24 = д` to `[Юдину]` (though it counts `24` as a marked unit). Counted strictly without `[Юдину]`, **8 of 22 cipher words (`36.4%`)** are exact (`о`, `комиссии`, `ввиду`, `наплыва`, `регистрация`, `и`, `жду`, `распоряжений`), and 14 are marked.

Row 1 enlargements were also checked: `240000` shows the same open-top `4` as `102415` and `301424` (distinct from the closed-loop `9` in `020329`/`290329`), and `102415` ends in `5` (matching `261815`), not `3`; the three groups to the right of `tok` remain clipped off at the top scan border.

## Transcription doubts

- Row 1 right of `tok` (`??22?? ??30?? ?23226`) - read: clipped by top scan border; checked: image (300-dpi enlargement), decode; upper halves of these three groups are cut off at the top edge of folio 343 and excluded from the 59 complete groups.
- `683005` (row 7 group 7) - read: `683005`; checked: image (300-dpi enlargement), decode, transcription; operator slip `6` for `0` (`68` for `08 = е` in `[беженцев]`), preserved verbatim and bracketed in `reading.md`.
- `080600` (row 8 group 1) - read: `080600`; checked: image (300-dpi enlargement), decode, transcription; left margin slightly touches the initial `0`, while `08 06 00` decodes literally to `-ев` completing `[беженцев]`.
- `?93200` (row 8 group 3) - read: `?93200`; checked: image (300-dpi enlargement), decode, transcription; Polish operator Corporal Andrzejewski explicitly wrote `?` before `93200` for the missed tens digit `2` of `29` (`м` in `[Крыма]`).
- `0060329` (row 9 group 1) - read: `0060329`; checked: image (300-dpi enlargement), decode, transcription; seven-digit operator slip (stray leading `0` before `060329` = `вом` in `[руководством]`), preserved verbatim and bracketed in `reading.md`.
- `150001` (row 6 group 3) - read: `150001`; checked: image, decode; wireless/copying slip `00` for `01` (`с` in `[комиссия]`).

## Remaining gaps

- First ~245 groups of the 307-group reception, three top-clipped groups on row 1, singleton `18`, operator slips (`68`, `?9`, `006`), and unassigned codes (`12, 18, 20, 23, 25, 28, 31`) - blocker: illegible; preceding reception sheets do not survive in `I.301.8.655/3` (p. 103 belongs to a separate five-digit dispatch no. 31 to Bogdanov).

## Escalation

- [x] siblings — Tested against `bandit1920`, `krasnyj1920`, `kubaniec1920`, `kurgan1920`, `pechatkino1920`, `klub1920`, `kawalerja1920`, `kinval1920`, `xviarmy1921`, `delegat1920`, and `zara1920`; confirmed distinct un-superenciphered `01–32` monoalphabetic table with `00` word-end padding.
- [x] clear-pages — Verified adjacent p. 103 (dispatch no. 31 to Bogdanov, catalogue 7083, five-digit cipher in another hand) and p. 105 (bundle cover).
- [x] known-keys — Screened all 22 local repository 2-digit Russian tables across all 100 shifts before executing ciphertext-only recovery.
- [n/a] print — Checked `catalogue.json` prior-art notes (dated searches by date, closing number, group count, and operator yielded no published reading); printed Soviet archival collections were not searched page-by-page offline.
- [x] key-rebuild — Restricted `key.tsv` strictly to 25 1-to-1 confirmed letter assignments without adding singleton `18`.
- [x] retry — Re-inspected 300-dpi enlargements of rows 1, 4, 5, 7, 8, and 9, correcting `273202`, `270108`, `071608` and restoring verbatim `683005` and `0060329`.
- [ ] physical — Earlier reception pages (groups 1–~245) and outgoing Soviet Southern Front archive copies (RGVA) remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Centralne Archiwum Wojskowe – Wojskowe Biuro Histo, cat11172, 19 November 1920](https://www.ww1ciphers.com/m/4010). 36% of the words of his text stand without brackets. Our own key on our own transcription gives 36% letter for letter. State kept: no higher state by our count.
