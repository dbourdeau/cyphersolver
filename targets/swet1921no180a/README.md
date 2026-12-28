# Catalogue #6672 (`D=4`) — Soviet SWET-RU Radiogram Relay No. 180 (16 June 1921, 29-Column Order `020`): Iordansky in Helsingfors, Krichevsky for *Novy Mir*, and Dr. Kern / Rakovsky Inquiry (Lutovinov → Litvinov)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#6672` (Cyphersolver, `D = 4, S = 2`)
- **Archive Witness:** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 5, PDF pp. 67–68` (WBH ff. `626–627`; verbatim published transcript by David Oranchak `swet_open/transcripts/6672.txt` used unchanged, credited to `oranchak`)
- **System:** Soviet 1921 `SWET-RU` — frozen Russian table (`targets/swet1921/key.tsv`, unchanged) + **29-column Order `020`** (`a = b = 020`, `c = e = 644` digits = `322` pairs; absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`), confirmed blind on scan-verified companion **`targets/swet1921no400` (`#9214`, `z = +31.00`)** and **`#9069` (`z = +31.07`)**
- **Prior-Art Disclosure (`first_break: false`):** David Oranchak's Dec 21, 2026 blog page listed `#6672`, `#9214`, and `#9069` with English summaries noting `new 020 (9069)`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR. This package supplies the published Order `020` permutation, full Russian reading, English translation, and zero-leakage external controls.
- **Completeness:** **65 / 77 Russian cipher words verbatim (`84.42%`, `12` holes)** (`64 / 76 = 84.21%` counting *заграницу* as one word); `321 / 322` pairs mapped (`99.69%`).

## Order `020` (`w = 29`, 0-based `block -> col`)

```text
[1, 6, 24, 2, 5, 8, 13, 0, 10, 17, 23, 9, 18, 28, 21, 22, 20, 25, 7, 12, 3, 11, 14, 16, 15, 4, 19, 27, 26]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *"Лит[в]инову". "Ио[р]данскии" не может прив[ыкну]ть и желает повести борьбу с финпра за оставление его в "Гельсингфорсе"[.] Ввиду [этого] нам к[ра]ине необходим "Кричевскии". Убедительно просим откомандировать его в наше распоряжение в качестве редактора "Нового [Мира]". Абзац. Ваш номер два пять пять. Дополнение к нашеи четыре семь девять. Доктор "Керн", он же "Янус", "Клеин", был по его с[ло]вам командирован за гра[ни]цу "Раковским" с секретным поручением и сеи[ча]с после его исполнения возвраща[ет]ся обратно. Доказательств [от] него никаких нет, поетому запрашиваем.*

> **English:** *"To 'Lit[v]inov'. 'Io[r]dansky' cannot get [used to it] and wishes to wage a struggle with the Finnish government to remain in 'Helsingfors'. In view of [this], we u[rg]ently need 'Krichevsky'. We earnestly request that he be seconded to our disposal as editor of 'Novy [Mir]'. Paragraph. Your number two five five. Supplement to our four seven nine. Doctor 'Kern', alias 'Janus', 'Klein', was, according to his own w[or]ds, sent a[br]oad by 'Rakovsky' on a secret mission and is n[o]w returning back after carrying it out. We have no proof [from] him whatsoever, therefore we are inquiring."*

## Zero-Leakage External Controls (`targets/swet1921/dvp.u32.gz`)

- **Observed `#6672` (`322` pairs, `1` unmapped):** **`+0.922617`** (`0 / 406` improving 2-opt swaps)
- **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (`mean = -1.862281`, `sd = 0.113417`, `max = -1.444331`, **`z = +24.55`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.859678`, `sd = 0.112386`, `max = -1.475770`, **`z = +24.76`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -0.905024`, `sd = 0.040907`, `max = -0.825897`, **`z = +44.68`**)
- **Blind confirmation `#9214` (`swet1921no400`, `956` digits):** **`+1.022608`**, Ctrl 1a `0/5,000` **`z = +31.00`**, Ctrl 1b `0/5,000` **`z = +31.13`**
- **Blind confirmation `#9069` (Nr. 265, `998` digits):** **`+0.947342`**, Ctrl 1a `0/5,000` **`z = +31.07`**, Ctrl 1b `0/5,000` **`z = +31.32`**

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
