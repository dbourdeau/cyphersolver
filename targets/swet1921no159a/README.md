# Catalogue #9152 — SWET-RU Funkspruch Nr. 552 / Internal Nos. 159a & 160a (21 June 1921, Novel Order `056`, `w = 21`): Urgent Travel Request & German Visa Demand (Stomonyakov → Moscow, Two Archival Witnesses)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#9152` (Cyphersolver, `D = 3, S = 2`; first break)
- **Archive Witnesses (both directly verified on native scans):**
  - Witness 1: `CAW-WBH I.301.8.660 part 2, PDF pp. 87–88` (folios 226–227, `transcription_p87.txt`)
  - Witness 2: `CAW-WBH I.301.8.660 part 2, PDF p. 101` (folio 240, `transcription_p101.txt`)
- **System:** Soviet 1921 `SWET-RU` — frozen Russian two-digit table (`targets/swet1921/key.tsv`, unchanged) + **genuinely novel 21-column Order `056`** (`444` payload digits = `222` pairs), **absent from `pool.tsv`, `orders.tsv`, and all `targets/swet*`**
- **Method:** Strictly **ciphertext-only** recovery (`first_break: true`), independently confirmed on **both** unmodified single witnesses (`z = +15.61` on p. 87–88; `z = +19.16` on p. 101; `0 / 5,000` on both)
- **Completeness (zero sense back-filling):**
  - Witness 1 alone (`pp. 87–88`, `body[20]` masked): **28 / 54 words verbatim (`51.9%`, 26 holes)**; `216 / 222` pairs mapped.
  - Witness 2 alone (`p. 101`, `body[41..42]` & 4-digit slots masked): **37 / 54 words verbatim (`68.5%`, 17 holes)**; `209 / 222` pairs mapped.
  - Transparent two-witness archival collation (`decryption.txt`): **48 / 54 words verbatim (`88.9%`, 6 holes)**; **`222 / 222` pairs mapped (`0` unmapped)**.

## Recovered Novel Order `056` (`w = 21`, 0-based `block -> col`)

```text
[4, 15, 11, 0, 10, 6, 13, 18, 12, 19, 3, 8, 5, 9, 2, 17, 7, 1, 14, 20, 16]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Ваше личное письмо девятого получил. Ряд важных вопросов требует немедленной [встречи] с вами. Прошу срочно телеграфировать, могу ли приехать для личного доклада до вашего отъезда. Готов выехать немедленно. [Стомоняков.] Номер 159а. Абзац. [Приезд] [?Олигвира] [очень] желателен. Виза запрошена здесь давно. Требуйте у немцев в Москве. Стомоняков. Номер 16[0]а.*

> **English:** *"I received your personal letter of the 9th. A number of important questions require an immediate [meeting] with you. Please telegraph urgently whether I may come for a personal report before your departure. I am ready to leave immediately. [Stomonyakov.] Number 159a. [New paragraph.] The [arrival] of [?Oligvir] is [very] desirable. A visa was requested here long ago. Demand [it] from the Germans in Moscow. Stomonyakov. Number 16[0]a."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`, Unmodified Single Witnesses)

- **Witness 1 (`pp. 87–88`, unmodified, score `+0.211252`):**
  - Ctrl 1a (`5,000` random `w=21` orders): `0 / 5,000` (**`z = +15.61`**)
  - Ctrl 1b (`5,000` shuffled CTs): `0 / 5,000` (**`z = +15.51`**)
  - Ctrl 2 (`20` SA refits, `48 × 25,000` steps): `0 / 20` (**`z = +35.94`**)
- **Witness 2 (`p. 101`, unmodified, score `+0.626854`):**
  - Ctrl 1a (`5,000` random `w=21` orders): `0 / 5,000` (**`z = +19.16`**)
  - Ctrl 1b (`5,000` shuffled CTs): `0 / 5,000` (**`z = +19.36`**)
  - Ctrl 2 (`20` SA refits, `48 × 25,000` steps): `0 / 20` (**`z = +38.84`**)
- **Two-witness archival collation score:** **`+1.050866`** (`0 / 222` unmapped)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
