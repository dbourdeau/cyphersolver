# Catalogue #9176 — SWET-RU Funkspruch Nr. 614 (7 July 1921, Novel Order `014`, `w = 29` — Blind Confirmation): Steamer *Transbalt* & Berlin Polpred Visa Authority (Kopp / Zarkh → Chicherin)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#9176` (Cyphersolver, `D = 3, S = 2`; David Oranchak published a partial order and a partial reading on 21 December 2026, see NOTES.md)
- **Archive Witness (directly verified on native scans):** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 2, PDF pp. 120–121` (folios 259–260, handwritten Polish intercept signed `Przyjął sierż. Wierzcholski`)
- **System:** Soviet 1921 `SWET-RU` — frozen Russian two-digit table (`targets/swet1921/key.tsv`, unchanged) + **novel 29-column Order `014`** (`622` payload digits = `311` pairs)
- **Role:** **100% blind independent holdout confirmation** of the novel 29-column Order `014` recovered ciphertext-only on companion Catalogue **`#6455` (`swet1921no183`)**.
- **Indicators:** Opener `2648:` (short 4-digit all-even opener on sheet); `a = b = 014`, `c = e = 622` (exact match; all five count markers `00025..00125` exact).
- **Completeness (unmodified scan-direct transcription, zero sense edits):** `310 / 311` pairs mapped (`1` unmapped pair `9?` from `.9719`); **46 / 65 Russian cipher words stand whole verbatim (`70.8%`, 19 holes)** (or **44 / 65 = `67.7%`, 21 holes** under the strictest grammatical/orthographic audit). Eight of the damaged words trace to just two single-group copyist slips verified on p. 121 (`.9719` left-dot placement for `97195` -> 5 words; `74014` transposition of `71404` -> 3 words).

## Applied Novel Order `014` (`w = 29`, 0-based `block -> col`, recovered on `#6455`)

```text
[10, 22, 14, 1, 7, 18, 26, 2, 19, 27, 21, 0, 16, 8, 13, 17, 28, 5, 24, 9, 11, 12, 20, 3, 23, 4, 6, 25, 15]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Для "[Литвинова]". [Отправка] "[Трансбалта]" в "[Германию]" за [интернированными] нецелесообразна, ибо [последних] здесь больше не имеется. "Трансбалт" может быть [применен] только как грузовое судно. [Абзац.] Для "Лежавы", "[Стомонякову]" от "Зарха". Прошу принять меры, чтобы здешний [полпред] получил право [выдавать] визы без [предварительного] [запроса] "Москвы" [лицам], командируемым нами [для] сопровождения [грузов] и других [поручений], [связанных] с [транспортом], запятая, иначе бывают задержки. Один девять восемь [два]. Седьмого [июля].*

> **English:** *"For '[Litvinov]': [Dispatching] the '[Transbalt]' to '[Germany]' for [repatriating internees] is inexpedient, since there are no longer any of the [latter] here. 'Transbalt' can only be [used] as a cargo vessel. [New paragraph.] For 'Lezhava' [and] '[Stomonyakov]', from 'Zarkh': Please take measures so that the local [Polpred] receives the right to [issue] visas without [prior] [inquiry] to 'Moscow' to [persons] dispatched by us [for] escorting [cargoes] and other [assignments] [connected] with [transport], [comma,] otherwise delays occur. [Nr.] 198[2]. 7 [July]."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`, Unmodified Scan-Direct)

- **Observed score (`311` pairs, `1` unmapped `9?`):** **`+0.921417`**
- **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (mean `-1.872929`, sd `0.113319`, max `-1.471899`, **`z = +24.66`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.881623`, sd `0.113294`, max `-1.466572`, **`z = +24.74`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-0.941825`, sd `0.031097`, max `-0.888553`, **`z = +59.92`**)
- **Companion `#6455` (`swet1921no183`) cross-check:** **`+1.281383`**, `0 / 5,000` (`z = +29.40`)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
