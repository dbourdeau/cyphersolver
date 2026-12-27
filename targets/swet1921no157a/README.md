# Catalogue #9171 — SWET-RU Funkspruch Nr. 547 / Internal Nos. 157a & 156a (20 June 1921, Novel Order `083`, `w = 19`): Paper Prices vs. Finland & German Salt Contraband (Stomonyakov → Lezhava)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#9171` (Cyphersolver, `D = 3, S = 2`; first break)
- **Archive Witness (directly verified on native scan):** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF p. 94` (purple-ribbon typed Polish intercept)
- **System:** Soviet 1921 `SWET-RU` — frozen Russian two-digit table (`targets/swet1921/key.tsv`, unchanged) + **genuinely novel 19-column Order `083`** (`668` payload digits = `334` pairs), **absent from `pool.tsv`, `orders.tsv`, and all `targets/swet*`**
- **Method:** Strictly **ciphertext-only** recovery (`first_break: true`) scored against frozen external `targets/swet1921/dvp.u32.gz`
- **Completeness (scan-direct, zero sense edits):** **`331 / 334` pairs mapped (`3` unmapped from `?` slots)**; **72 / 85 Russian cipher words stand whole verbatim (`84.7%`, 13 holes)**

## Recovered Novel Order `083` (`w = 19`, 0-based `block -> col`)

```text
[1, 7, 15, 17, 12, 0, 5, 8, 11, 14, 16, 13, 3, 6, 9, 10, 2, 18, 4]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Для Лежавы. Ваша 2222/356 от 17 [июня]. Неоднократно сообщал вам, что никакой бумаги здесь не покупаю и покупать не могу, ибо здешние цены [процентов] [от] двадцать пять до [тридцати] выше [финляндских], сроки [доставки] Финляндии тоже выгоднее здешних[.] Нр 157а. Стомоняков. Абзац. Ряд сообщений гласит, что большие [количества] [германской] соли [контрабандируется] из Естонии и Латвии в [Петроград] и пограничные губернии. Телеграфируйте, интересует ли вас [доставка] германской соли циф Петроград. Нр 15[6]а. [Стомоняков].*

> **English:** *"For Lezhava. Re your 2222/356 of 17 [June]: I have repeatedly informed you that I am not buying any paper here and cannot buy any, because local prices are [from] 25 to [30] [percent] higher than [Finnish] prices, and Finnish [delivery] terms are also more favorable than local ones[.] Nr. 157a. Stomonyakov. [New paragraph.] A number of reports state that large [quantities] of [German] salt are being [smuggled] from Estonia and Latvia into [Petrograd] and the border provinces. Telegraph whether you are interested in [delivery] of German salt CIF Petrograd. Nr. 15[6]a. [Stomonyakov]."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`, Unmodified Scan-Direct)

- **Observed score (`334` pairs, `3` unmapped):** **`+0.886869`**
- **Ctrl 1a (`5,000` random `w = 19` orders):** `0 / 5,000` (mean `-1.860696`, sd `0.108395`, max `-1.417882`, **`z = +25.35`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.858224`, sd `0.108733`, max `-1.364456`, **`z = +25.25`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-1.101838`, sd `0.025884`, max `-1.022352`, **`z = +76.83`**)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
