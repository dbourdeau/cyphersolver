# Catalogue #12104 — RAION Radiogram 83 (6 July 1921): Red Cross Steamship *Transbalt* Return-Cargo Order

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no copyrighted archival scans redistributed)
- **Catalogue ID:** `#12104` (Cyphersolver)
- **Archive Witness:** Central Military Archive (CAW-WBH), NDWP Division II, `I.301.8.660`, part 2, PDF pp. 21–22 (ff. 160–161)
- **System:** Soviet 1921 `RAION` — single irregular columnar transposition (`w = 19`) of Latin-transliterated Russian
- **Indicator:** `01322 - 43792` (system word `ragon` = garbled `RAION`)
- **Completeness:** **57 / 57 Russian words (`100.0%` read, `379 / 379` letters, zero holes)**
- **Method:** Strictly **ciphertext-only** recovery via 24-core Numba simulated annealing scored exclusively against the frozen external Russian 4-gram model (`targets/swet1921/dvp.u32.gz`)

## Recovered Column Readout Order (`w = 19`, 0-based `block -> col`)

```text
[9, 15, 8, 2, 4, 11, 13, 17, 18, 7, 14, 10, 5, 3, 0, 1, 12, 16, 6]
```
Grid shape: 18 columns of 20 rows + 1 column (col 18) of 19 rows = **379 letters** (`75 × 5 + 4`, confirming `iurud` on p. 21 row 4 group 1 directly from the primary archival scan).

## Decrypted Plaintext & English Translation

> **Russian:** *Десятого июля выходит [из] Петрограда в Ревель пароход Красного Креста «Трансбалт» стоп. [По] соглашению Сарага подготовьте обратного рейса груз стоп. Желательно отправить лекарства, химикалии и вообще грузы, имеющие хоть отдаленное отношение к деятельности Красного Креста стоп. Если таковых недостаточно, попробуйте отправить и другие грузы, предварительно переговорив [с] Бродовским и Сарагой, изучив вопрос, однако не делая шума стоп.*

> **English:** *"On 10 July the Red Cross steamship 'Transbalt' departs [from] Petrograd for Reval [Tallinn]. STOP. By agreement with Saraga, prepare a return-voyage cargo. STOP. It is desirable to send medicines, chemicals, and in general cargoes having even a remote connection to the activities of the Red Cross. STOP. If there are not enough of these, try to send other cargoes as well, after first conferring with Brodovsky and Saraga and studying the question, however without making any noise [quietly/discreetly]. STOP."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`)

| Evaluation | Length | Score | Ctrl 1a (5,000 Random Keys) | Ctrl 1b (5,000 Shuffled CTs) | Ctrl 2 (20 SA Refits on Shuffled CTs) |
|---|---:|---:|---:|---:|---:|
| **Raw blind (`r19.passA`)** | 378 | `-3.544677` | `0 / 5,000` (`z = +11.28`) | `0 / 5,000` (`z = +11.45`) | `0 / 20` (`z = +10.44`) |
| **Scan-verified (`iurud`)** | 379 | `-3.205562` | `0 / 5,000` (`z = +13.44`) | `0 / 5,000` (`z = +14.06`) | `0 / 20` (`z = +22.08`) |

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921/dvp.u32.gz
```
