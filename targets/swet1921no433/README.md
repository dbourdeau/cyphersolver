# Catalogue #12687 — SWET-RU Radiogram 433 (26 May 1921, indicator `046`, `w = 26`): Red Army & Naval Uniform Procurement in Germany

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no copyrighted archival scans redistributed)
- **Catalogue ID:** `#12687` (Cyphersolver)
- **Archive Witness:** NARA, RG 59, M316, roll 42, frame 0961 (28 May 1921 intercept sheet; WWI Cipher Repository: `nara-rg59-m316-r42-0961-1-unidentified`)
- **System:** Soviet 1921 `SWET-RU` — Russian two-digit substitution (`targets/swet1921/key.tsv`) + **columnar transposition, indicator `046`, the same order as `045` of `targets/swet1921/pool.tsv` (`w = 26`, `26 × 34 = 884` digits)**
- **Indicators:** Opener `40086` (all-even = `SWET-RU`); `a = b = 046`, `c = e = 884` (all 7 count markers `00025..00175` exact)
- **Completeness:** **442 / 442 pairs mapped (`0` unmapped), 94 of 103 Russian words stand whole (91.3%, count of the review)**
- **Method:** Strictly **ciphertext-only** recovery via 24-core Numba simulated annealing + deterministic swap/relocate/block polish scored exclusively against frozen external `targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}`

## Recovered order (indicator `046`) (`w = 26`, 0-based `block -> col`)

```text
[18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]
```

## Decrypted Plaintext & English Translation

> **Russian:** *Ваша 714: летнее обмундирование можно получить частью русского, частью германского образца немедленно около 150 тысяч комплектов ценой около 80 марок комплект, остальное количество частями [в] течение двух с половиной месяцев. Ваша 929: морское шерстяное обмундирование в течение шести недель по цене около 235 марок комплект из рубахи и брюк. Предложенное Литвинову германским министерством обмундирование, сапоги, ботинки можно получить [в] указанные сроки [по] значительно более дешевой цене: шнуровые ботинки от 100 до 120 марок, сапоги приблизительно 150 марок, костюмы 217 марок. Ваша 950 о фламском полотне не получена, повторите. Номер 115а. Стомоняков.*

> **English:** *"Re your 714: Summer military uniforms can be obtained—partly Russian pattern, partly German pattern—immediately, about 150,000 sets at a price of about 80 marks per set; the remaining quantity in installments over two and a half months. Re your 929: Naval woolen uniforms within six weeks at a price of about 235 marks per set of shirt/tunic and trousers. The uniforms, high boots, and shoes offered to Litvinov by the German Ministry can be obtained within the stated timeframe at a considerably cheaper price: lace-up boots from 100 to 120 marks, high boots approximately 150 marks, suits 217 marks. Your 950 regarding Flemish linen has not been received; repeat. Number 115a. Stomonyakov."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`)

- **Observed score (`442` pairs, `0` unmapped):** **`+0.690773`**
- **Ctrl 1a (`5,000` random `w = 26` keys):** `0 / 5,000` (mean `-1.883245`, sd `0.097854`, max `-1.485832`, **`z = +26.30`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.882200`, sd `0.095760`, max `-1.484612`, **`z = +26.87`**)
- **Ctrl 2 (`20` search-matched SA refits):** `0 / 20` (mean `-1.041790`, sd `0.039769`, max `-0.935385`, **`z = +43.57`**)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
```
