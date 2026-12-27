# Catalogue #12688 — SWET-RU Radiogram 448 (28 May 1921, order `003`, `w = 28`): Plundering of 360 Crates of Scientific Books (Fyodorovsky → Rykov)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no copyrighted archival scans redistributed)
- **Catalogue ID:** `#12688` (Cyphersolver)
- **Archive Witness:** NARA, RG 59, M316, roll 42, frame 1260 (31 May 1921 intercept sheet; WWI Cipher Repository: `nara-rg59-m316-r42-1260-1-unidentified`)
- **System:** Soviet 1921 `SWET-RU` — Russian two-digit substitution (`targets/swet1921/key.tsv`) + **columnar transposition, order `003`, the same as `003r` of `targets/swet1921_latin/orders.tsv` (`w = 28`, `28 × 28 = 784` digits)**
- **Indicators:** Opener `86402` (all-even = `SWET-RU`); `a = b = 003`, `c = e = 784` (single dropped 5-digit group inside `00100..00125` localized at body index 101; `779 / 784` digits = `99.36%` intact)
- **Completeness:** **392 / 392 pairs mapped (`0` unmapped), 86 of 95 Russian words stand whole (90.5%, count of the review)**
- **Method:** Strictly **ciphertext-only** recovery via 24-core Numba simulated annealing + deterministic polish scored exclusively against frozen external `targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}`

## Recovered order `003` (`w = 28`, 0-based `block -> col`)

```text
[8, 19, 27, 20, 0, 22, 11, 21, 25, 3, 7, 26, 18, 6, 9, 12, 4, 10, 16, 23, 1, 13, 2, 14, 17, 15, 5, 24]
```

## Decrypted Plaintext & English Translation

> **Russian:** *Выссовнархоз "Рыкову". По полученным сведениям из отправленных нами трехсот шестидесяти ящиков с книгами по вопросам химии зпт физики зпт техники зпт общественным наукам и другим зпт всего более десяти тысяч названий зпт в научно-технический отдел поступило лишь несколько самых незначительных ящиков и то в раскрытом виде. Все ящики при попустительстве "Внешторга" разграблены всевозможными учреждениями и вся наша работа сводится на нет. Прошу принять энергичные меры для прекращения этих безобразий зпт а также подать жалобу в Совнарком. О результатах прошу поставить меня в известность. "Федоровский". 1656. 28 мая 120а.*

> **English:** *"Supreme Council of National Economy — to 'Rykov'. According to information received, out of the 360 crates of books sent by us on chemistry, physics, engineering, the social sciences, and other fields—in all more than 10,000 titles—only a few of the most insignificant crates reached the Scientific-Technical Department, and even those arrived opened. All the crates, through the connivance/negligence of 'Vneshtorg', have been plundered by all sorts of institutions, and all our work is being reduced to nothing. I ask that you take energetic measures to stop these outrages, and also lodge a complaint with Sovnarkom [the Council of People's Commissars]. Please inform me of the results. 'Fyodorovsky'. 1656. 28 May, 120a."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`)

- **Observed score (`392` pairs, `0` unmapped):** **`+0.991079`**
- **Ctrl 1a (`5,000` random `w = 28` keys):** `0 / 5,000` (`z = +27.44`)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`z = +27.51`)
- **Ctrl 2 (`20` search-matched SA refits):** `0 / 20` (`z = +56.01`)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
```
