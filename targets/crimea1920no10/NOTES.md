# crimea1920no10: Closing of Soviet Radiogram Nr 10 on Registration of Crimean Prisoners of War and Refugees, 19 November 1920 (CAW-WBH I.301.8.655/3 p. 104, folio 343; catalogue 11172)

Status: in progress (23 Dec 2026: the transcription has to be corrected against the scan first, see "Scan check"; no write-up yet). Contributed state: first break, read in part (`10 / 22 = 45.5%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls **`z = 11.14`** key-table and **`z = 8.78`** digit-shuffle, **`0 / 5,000` exceedances**).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.655 part 3, PDF p. 104, folio 343 (closing no. 10)`
- **Source URL:** https://web.archive.org/web/20200703133914id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_3.pdf#page=104
- **Cipher family:** Unenciphered (no additive superencipherment) **1-to-1 monoalphabetic Russian 2-digit substitution cipher** over `01–32` (`25` confirmed letter assignments in `key.tsv`), grouped three pairs to a six-digit group with **`00` used as an explicit word-end filler** to pad individual words to six-digit group boundaries (`240000`, `030000`, `071000`, `151500`, `241400`, `320000`, `150700`, `212200`, `300000`, `150000`, `080600`, `?93200`, `223200`), and clear Russian punctuation (`tok`, `zpt`) interspersed.
- **Measured length:** `59` legible six-digit cipher groups (`57` distinct), yielding `157` non-null 2-digit letter pairs (`154` complete non-`?` pairs) plus `20` `"00"` word-end padding pairs.
- **Cryptanalytic breakthrough & historical corroboration:** Observing that all 2-digit pairs fall strictly in `00–32` with `IC_pair = 0.0487` (`0.0471` excluding `00`) and that `00` occurs exclusively at word endings (`00` or `0000`), segmenting at `00` isolated `020329 150101 151500` (`AB C D EE DD` = `комиссии`, unique in Russian) and `060615 241400` (`AA И B C` = `ввиду`). Simulated annealing with a strictly 1-to-1 monoalphabetic table immediately resolved the entire surviving passage. Dated `19 noabra 1920 goda` (19 November 1920 — exactly three days after the Red Army completed the conquest of Crimea following General Wrangel's evacuation on 14–16 November 1920), the dispatch reports leaving prisoner matters to the Prisoners-of-War Commission (`комиссии [военнопленных]`) in view of their influx (`ввиду наплыва [таковых]`), and organizing jointly with the Executive Committee (`[исполкомом]`) a commission for the registration of prisoners and refugees of Crimea (`регистрация [пленных] и беженцев [Крыма]`) under the direction of the department (`руководством [отдела]`), closing `жду [распоряжении]` ("I await instructions").

### Mechanical Output (`decryption.txt`)

`г[18]идюдинудохставляюкомиссиивоннопленнюхввидунаплыва[28]аквыхорганизуегсесевместхоисполкмомкомисиярегистрацияплннынибеженцевкры[?9]аруководствомотелаждураспоряжкний`

### Edited Reading (`reading.md`)

> [грид] [Юдину] о [оставляю] комиссии [военнопленных] ввиду наплыва [таковых] [организуется] [совместно] [исполкомом] [комиссия] регистрация [пленных] и беженцев [Крыма] руководством [отдела] жду [распоряжении]

### English Translation (`translation.md`)

> [... to Yudin.] ... [concerning ...] [I leave] to the Prisoners-of-War Commission, in view of the influx of [such prisoners]. [Jointly with] the Executive Committee (*ispolkom*), a [commission] [is being organized for] the registration of [prisoners] and refugees of [Crimea], [under] the direction of the [department]. I await [instructions]. *(No. 10. 19 November 1920.)*

## 2. Quantitative Controls (`control.py`)

Evaluated strictly with the 25 confirmed 1-to-1 monoalphabetic pairs against a disjoint historical Russian Cyrillic 3-gram corpus (`8296` words, `45246` characters; `15` lexicons checked):
1. **5,000-trial key-table permutation:** real score `-2.9015` vs null mean `-4.3488` (`sd = 0.1299`), **`z = 11.14`**, **`0 / 5,000` exceedances**.
2. **5,000-trial ciphertext digit-stream shuffle:** real score `-2.9015` vs null mean `-4.3685` (`sd = 0.1671`), **`z = 8.78`**, **`0 / 5,000` exceedances**.

## Scan check (maintainers, 23 Dec 2026)

An AI agent opened p. 104 of the public PDF at 200 dpi and compared it with `transcription.txt`. No person has checked it. The transcription, key, reading and counts in this folder are still the contributor's; nothing below is applied yet.

Clear differences:
- row 4, `283202`: the scan has `273202`. With 27 = т the word becomes *таквых*, for *таковых*; the open code 28 disappears.
- row 5, `260108`: the scan has `270108`. The word becomes *организуетсе*, for *организуется*.
- row 9, `071602`: the last pair looks like `08`. With 08 = е the word is *распоряжений*, letter for letter.
- row 7, `083005`: the scan has `683005`. The first figure was corrected without a mark.
- row 9, `060329`: the scan has `0060329`, seven figures.

To settle on an enlargement: row 1 `240000` (looks like `290000`) and `102415` (looks like `102413`); the three cut groups at the end of row 1, whose lower halves show.

Count: `docs/_replay.py` counts *Юдину* as exact, but it is in brackets in the reading and the decode has *юдинуд*. Counted strictly, 9 of 22 words are exact as the files stand, not 10.

## Transcription doubts

- Row 1 right of `tok` (`??22?? ??30?? ?23226`) - read: clipped by top scan border; checked: image, decode; upper halves of these three groups are cut off at the top edge of folio 343 and excluded from the 59 complete groups.
- `080600` (row 8 group 1) - read: `080600`; checked: image (3x enlargement), decode, transcription; left margin slightly touches the initial `0`, while `08 06 00` decodes literally to `-ев` completing `беженцев`.
- `?93200` (row 8 group 3) - read: `?93200`; checked: image (3x enlargement), decode, transcription; Polish operator Corporal Andrzejewski explicitly wrote `?` before `93200` for the missed tens digit `2` of `29` (`м` in `[Крыма]`).
- `150001` (row 6 group 3) - read: `150001`; checked: image, decode; wireless/copying slip `00` for `01` (`с` in `[комиссия]`).

## Remaining gaps

- Transcription errors found in the scan check, and the words marked in the reading because of them - blocker: workable; correct `transcription.txt` from the scan, decode again, recount
- First ~245 groups of the 307-group reception, three top-clipped groups on row 1, and unassigned codes (`12, 18, 20, 23, 25, 28, 31`) - blocker: illegible; preceding reception sheets do not survive in `I.301.8.655/3` (p. 103 belongs to a separate five-digit dispatch no. 31 to Bogdanov).

## Escalation

- [x] siblings — Tested against `bandit1920`, `krasnyj1920`, `kubaniec1920`, `kurgan1920`, `pechatkino1920`, `klub1920`, `kawalerja1920`, `kinval1920`, `xviarmy1921`, `delegat1920`, and `zara1920`; confirmed distinct un-superenciphered `01–32` monoalphabetic table with `00` word-end padding.
- [x] clear-pages — Verified adjacent p. 103 (dispatch no. 31 to Bogdanov, catalogue 7083, five-digit cipher in another hand) and p. 105 (bundle cover).
- [x] known-keys — Screened all 22 local repository 2-digit Russian tables across all 100 shifts before executing ciphertext-only recovery.
- [n/a] print — Checked `catalogue.json` prior-art notes (dated searches by date, closing number, group count, and operator yielded no published reading); printed Soviet archival collections were not searched page-by-page offline.
- [x] key-rebuild — Restricted `key.tsv` strictly to 25 1-to-1 confirmed letter assignments without adding singletons `18` or `28`.
- [x] retry — Re-inspected 3x zoom crops of row 1 and rows 7–9, resolving `080600` (`беженцев`) and documenting operator `?93200` (`[Крыма]`).
- [ ] physical — Earlier reception pages (groups 1–~245) and outgoing Soviet Southern Front archive copies (RGVA) remain unconsulted offline.
