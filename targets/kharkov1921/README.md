# kharkov1921 — Polish Reception of Catalogue 9594 and Catalogue 9593, Fuller Collated Text of 9594, and Companions `657_1_p117` and `10644`

Both telegrams (`9594` and `9593`) were read before us from the American NARA M316 roll 47 intercepts and the full 29-row key was published by **George Lasry** (December 2026, `ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`), with a partial reading of frame `0185` published by **Mark Vladimir Prizmic** (28 December 2026, `doi:10.5281/zenodo.25707517`); what this folder adds is the Polish (`CAW-WBH I.301.8.657/1`) reception of both telegrams, a fuller collated text of `9594` (while for `9593` our text is not fuller than Lasry's and adopts Lasry's signature division `наштаукркрыма Сологуб, военком Шле[…]`), and two Polish-only companions (`657_1_p117` and `10644`).

## Summary of telegrams (strict exact words)

| Document | Polish alone (`CAW 657/1`) | American alone (`M316 r47`, blind / 3x zoom) | Both collated (`A + B`) | State |
|---|---|---|---|---|
| [`9594`](texts/9594/reading.md) | `93 / 136` (`68.38%`) | `180 / 253` (`71.15%`) / `183 / 253` (`72.33%`) | **`198 / 253` (`78.26%`)** | `read` *(counted)* |
| [`9593`](texts/9593/reading.md) | `15 / 28` (`53.57%`) | `28 / 43` (`65.12%`) | **`31 / 43` (`72.09%`)** | `read in part` *(counted)* |
| **Total of `9594` and `9593`** | `93 / 136` *(9594 only)* | `208 / 296` (`70.27%`) / `211 / 296` (`71.28%`) | **`229 / 296` (`77.36%`)** | **`read in part`** |
| [`657_1_p117`](texts/657_1_p117/reading.md) | `50 / 97` (`51.55%`) | None in M316 rolls 46–47 | **`56 / 96` (`58.33%`, both Polish sheets)** | `read in part` *(counted)* |
| **Counted total (three telegrams)** | | | **`285 / 392` (`72.70%`)** | **`read in part`** |
| [`10644`](texts/10644/reading.md) | `10 / 38` (`26.32%`) | None in M316 rolls 46–47 | `10 / 38` (`26.32%`) | `decoded, not read` *(not counted)* |

## Files

- [`collation.tsv`](collation.tsv): Group-by-group collation of Polish (`A`) and American (`B`) receptions for `9594` (`597` groups) and `9593` (`101` groups); every chosen group comes strictly from `A` or `B` (`20` of `52` differing overlap groups decided on paper by physical defect/length, `32` of `52` resolved between intact 6-figure groups by the key/word).
- [`key.tsv`](key.tsv) and [`key.json`](key.json): Full 29-row sliding-strip key with supporting run counts across all 1,008 collated groups. Previously weak markers **`61` (`r = 12`)** and **`04` (`r = 14`)** are newly fixed (`4` full + `1` partial, and `3` full + `1` stub); **`35` (`r = 13`)** (`2` full clean runs + `1` partial) and alphabet places **`ф` (`19`)** and **`щ` (`24`)** (`2` exact words each) remain **`weak`**.
- [`words.tsv`](words.tsv): Contiguous `430`-word audit across all four telegrams (`zero` repaired letters counted).
- [`gaps.tsv`](gaps.tsv): Audit of all `67` remaining holes in `9594` (`55`) and `9593` (`12`).
- [`replay.py`](replay.py), [`controls.py`](controls.py), [`ru_validate.py`](ru_validate.py): Deterministic replay, standalone random-key / shuffled-pair controls (`controls.tsv`), and `docs/_validate.py` adapter (`validation.tsv`).
- [`NOTES.md`](NOTES.md), [`PRIOR_ART.md`](PRIOR_ART.md), [`profile.json`](profile.json), [`SHA256SUMS.txt`](SHA256SUMS.txt).

## Verification

```sh
PYTHONDONTWRITEBYTECODE=1 python3 replay.py --check
PYTHONDONTWRITEBYTECODE=1 python3 controls.py --check
```

## Credits and disclosure

- **Prior solutions:** George Lasry (December 2026, full 29-row key and both telegrams on NARA M316 roll 47 frames `0185–0189` and `0191`, `ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`, including the `9593` signature division `наштаукркрыма Сологуб, военком Шле[…]` and `9594` `Наштаорво`/`Пет[р]енко`); Mark Vladimir Prizmic (28 December 2026, partial frame `0185`, `doi:10.5281/zenodo.25707517`).
- **Base system and first ten rows:** Tarruck Wheeler ([issue #4516](https://github.com/dbourdeau/cyphersolver/issues/4516)).
- **Receptions and archival preservation:** Polish radio monitoring stations (`CAW-WBH I.301.8.657/1`), Polish Cipher Bureau (four-figure address gloss on `p. 119`), and US National Archives (`NARA RG 59, M316 roll 47`, [NAID 604709981](https://catalog.archives.gov/id/604709981)).
- **Polish reception, collation, fuller 9594 text, and companions:** Craig Vander Galien.
- **Second sheet of `657_1_p117` and restored stretches of both companions (issues #5830 and #5974):** Tarruck Wheeler, with Claude.
- **AI disclosure:** AI models (Google Gemini, Anthropic Claude) performed the blind transcriptions, collation, key extension, statistical controls, internal review, and packaging under Craig Vander Galien's direction. All model reviews are internal; no person has checked the readings.
