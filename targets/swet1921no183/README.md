# Catalogue #6455 — SWET-RU Funkspruch Nr. 183 (5 April 1921, Novel Order `014`, `w = 29`): Alleged Secret Anglo-French Alliance Against the United States (Kopp → Chicherin)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#6455` (Cyphersolver, `D = 4, S = 3`; first break)
- **Archive Witnesses:**
  - Primary (complete typed copy, 139 clean groups): `CAW-WBH I.301.8.660 part 4, PDF p. 65` (folio 484; published transcript by David Oranchak, `oranchak`, used verbatim for primary scoring)
  - Secondary (directly verified on native archival scans): `CAW-WBH I.301.8.660 part 1, PDF pp. 66–67` (folios 65–66, handwritten; verifies 124 overlapping groups, exact 18-group operator repeat, and indicator `00510` -> `a = 014`)
- **System:** Soviet 1921 `SWET-RU` — frozen Russian two-digit table (`targets/swet1921/key.tsv`, unchanged) + **genuinely novel 29-column Order `014`** (`668` payload digits = `334` pairs), **absent from `pool.tsv` and `orders.tsv`** (a partial form, found on no. 614, was published by David Oranchak on 21 December 2026; see NOTES.md)
- **Method:** Strictly **ciphertext-only** recovery (`first_break: true`), independently confirmed **100% blind** on companion Catalogue **`#9176` (`swet1921no614`, `z = +24.40`, `0 / 5,000`)**
- **Completeness:**
  - Unmodified primary typed witness (`660/4 p. 65`): **55 / 71 Russian cipher words verbatim (`77.5%`, 16 holes)**; `332 / 334` pairs mapped (`2` unmapped).
  - Transparent two-witness archival collation (`660/4 p. 65` + scan-verified `660/1 pp. 66–67`, zero sense edits): **64 / 71 words verbatim (`90.1%`, 7 holes)** (or **65 / 71 = 91.5%** counting *Аусамта*); `333 / 334` pairs mapped (`1` unmapped).

## Recovered Novel Order `014` (`w = 29`, 0-based `block -> col`)

```text
[10, 22, 14, 1, 7, 18, 26, 2, 19, 27, 21, 0, 16, 8, 13, 17, 28, 5, 24, 9, 11, 12, 20, 3, 23, 4, 6, 25, 15]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Из [кругов] [Аусамта] имею [следующие] сведения [:] в [бытность] Бриана в [Лондоне] [перед] конференцией им был заключен оборонительный [англо-французский] союз, направленный [против] Соединенных Штатов, обгоняющих Англию в морских вооружениях. По договору Франция получает свободные руки в [Германии], а Англия — в России и Передней Азии. Уступка [Ллойд-Джорджа] Бриану по вопросу [о] контрибуции, [запятая] [согласие] Франции на подписание русско-английского торгового договора и ее политика по [отношению] к Врангелю считаются [фактами], [подтверждающими] сообщение. Прод. след.*

> **English:** *"From [Auswärtiges Amt (AusAmt)] circles I have the [following] intelligence: during Briand's [stay] in [London] [before] the conference, he concluded a defensive [Anglo-French] alliance directed [against] the United States, which is overtaking Britain in naval armaments. Under the treaty, France receives a free hand in [Germany], and Britain in Russia and the Near East. [Lloyd George's] concession to Briand on the question [of] reparations, France's [consent] to the signing of the Anglo-Soviet Trade Agreement, and its policy [toward] Wrangel are considered [facts] [confirming] this report. To be continued."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`, Unmodified Primary Witness)

- **Observed score (`334` pairs, `2` unmapped):** **`+1.281383`** (two-witness collation: `+1.506563`)
- **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (mean `-1.863310`, sd `0.108166`, max `-1.492973`, **`z = +29.07`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.860263`, sd `0.106978`, max `-1.503722`, **`z = +29.37`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-0.926957`, sd `0.026429`, max `-0.882435`, **`z = +83.56`**)
- **Blind confirmation on Catalogue `#9176` (`swet1921no614`, scan-direct `660/2 pp. 120–121`):** **`+0.921417`**, `0 / 5,000` random `w = 29` orders (**`z = +24.40`**)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
