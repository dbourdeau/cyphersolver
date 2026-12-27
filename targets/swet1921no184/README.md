# Catalogue #12683 — SWET-RU Radiogram Nr. 184 (8 May 1921, Known Order `059`, `w = 23`): Comintern Payment Order for "Thomas" (Jakob Reich)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#12683` (Cyphersolver; GH=0 prior art)
- **Archive Witness:** NARA, RG 59, M316, roll 42, frame 0611 (sheet dated 11 May 1921; message dated 8 May 1921, Nr. 2188/S; WWI Cipher Repository: `https://www.ww1ciphers.com/message/nara-rg59-m316-r42-0611-4-unidentified`)
- **System:** Soviet 1921 `SWET-RU` — Russian two-digit substitution (`targets/swet1921/key.tsv`, unchanged) + **existing Order `059` columnar transposition (`targets/swet1921/pool.tsv`, `w = 23`, 180 payload digits)**
- **Method & Honesty Note:** **Read with known key (`first_break: false`)** — both the Russian letter table and Order `059` (`M42-0869_02`) were already held in `targets/swet1921/` (Craig Vander Galien). All 42 five-digit groups were visually verified against NARA `M316-042-0611.jpg`.
- **Indicators:** Opener `20068` (all-even = `SWET-RU`); early `15009 06160` (`059`, `180`); late `19099 23330` (`059`, `180`, late quintets in order-then-length sequence); count marker `00025` exact.
- **Completeness:** **90 / 90 pairs mapped (`0` unmapped)**; **17 / 20 Russian cipher words stand whole verbatim (`85.0%`, 3 holes)** — all 3 slips (`35742`, `03855`) verified as typed on the NARA microfilm.

## Applied Known Order `059` (`w = 23`, 0-based `block -> col`, from `targets/swet1921/pool.tsv`)

```text
[0, 19, 2, 10, 11, 14, 22, 7, 17, 12, 20, 5, 8, 13, 16, 18, 21, 3, 4, 1, 9, 15, 6]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Для "Томаса" от "Кобецкого": прошу выдать четыре тысячи марок фрау "[Рейхенбах]" Берлин [Лихтерфельде] Вест Карлштрассе один " нр сто пятьдесят [один].*

> **English:** *"For 'Thomas' from 'Kobetsky': Please pay four thousand marks to Frau '[Reichenbach]', Berlin-[Lichterfelde] West, Karlstrasse 1. Nr. 15[1]."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`)

- **Observed score (`90` pairs, `0` unmapped):** **`-0.039092`**
- **Ctrl 1a (`5,000` random `w = 23` keys):** `0 / 5,000` (mean `-1.849440`, sd `0.210716`, max `-0.995851`, **`z = +8.59`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.843550`, sd `0.207209`, max `-0.987350`, **`z = +8.71`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-0.225666`, sd `0.059592`, max `-0.100609`, **`z = +3.13`**)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
