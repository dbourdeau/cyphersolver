# Catalogues #12682 + #12684 (`D=4, S=4`) & #6622 (`D=4, S=2`) — First Decipherment of SWET-RU Funkspruch Nr. 315 (29 April 1921, Order `021`, `w = 28`): Polish MFA/MVD May Day Bulletin & Warsaw Delegation Isolation (Lutovinov / Michalski → Chicherin)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue IDs:** **`#12682`** + **`#12684`** (`D = 4, S = 4`, NARA M316) and Polish sibling **`#6622`** (`D = 4, S = 2`, CAW-WBH) — **100% First Break (`first_break: true`)**
- **Archive Witness:** `NARA RG 59, Central Decimal File 861.00, M316, roll 42, frames 0615–0616` (12 May 1921 *Wiederholung* of Nr. 315 of 29 April 1921), visually verified digit-for-digit on native scans (`3048×5032` & `3064×5024`) with zero sense edits
- **System:** Soviet 1921 `SWET-RU` — frozen Russian table (`targets/swet1921/key.tsv`, unchanged) + 28-column Order `021` (published by David Oranchak on 21 December 2026, see NOTES.md) (`a = b = 021`, `c = e = 808` digits = `404` pairs; absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`, shared with companion `targets/swet1921no555`) applied with **0 DOF**
- **Completeness:** 70 of 88 words on the two copies together (79.5%, see NOTES.md); on the American copy alone **65 / 88 Russian cipher words verbatim (`73.86%`, `23` holes)**; **`403 / 404` pairs mapped (`99.75%`)**

## Order `021` (`w = 28`, 0-based `block -> col`)

```text
[13, 20, 27, 14, 2, 7, 3, 17, 19, 0, 26, 12, 23, 6, 16, 15, 4, 10, 18, 22, 25, 9, 11, 5, 21, 24, 1, 8]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Из бюл[летеня] польминодел от дв[а]дцать седьмого["] двад[ца]ть восьмого а[п]реля до[с]ловно[:] В связи с приготовлениями рабо[ч]их орга[ни]зации к праз[д]нованию первого мая мин[в]нудел констатирует, что на почве растущаго еко[номи]ческого кризиса в западнои части б. Царства Польского коммунистическое движение разрастается вызывающим [бе]зпокоиствие способом. [Мин]внудел полагает, что присутствие совделегации в Варшаве поднимет среди несо[з]натель[н]ых рабочих масс авторитет Советов, что может иметь весьм[а] нежелательное для Польши [в]лияние. [По]льпра приняло са[мы]е серьезные меры, чтобы совделег[а]ция в Варшаве и вне ея не могла сноситься с неофициальными лицами по[ль]скои национальности. [Номе]р [сотыи] от Михальского. Пр[о]д. с[ле]д.*

> **English:** *"From the bul[letin] of the Polish Ministry of Foreign Affairs of April tw[e]nty-seventh [and] twen[ty]-eighth, ver[ba]tim[:] In connection with the preparations of work[er]s' organ[iz]ations for the cele[b]ration of May Day, the Ministry of Internal Affairs states that, on the soil of the growing eco[nom]ic crisis in the western part of the former Kingdom of Poland, the Communist movement is expanding in a manner causing [anx]iety. The [Ministry of] Internal Affairs believes that the presence of the Soviet delegation in Warsaw will raise the authority of the Soviets among the politically un[co]nsci[ou]s working masses, which could have an extrem[ely] undesirable [in]fluence for Poland. The [Po]lish government has taken the m[o]st serious measures so that the Soviet deleg[a]tion in Warsaw and outside it cannot communicate with unofficial persons of Po[li]sh nationality. [Num]ber [100] from Michalski. To be con[t.]"*
>
> *(Plus clear-text Lutovinov addendum on `M316-042-0616`: "TO AVOID MISUNDERSTANDING INTRODUCED NEW NUMERATION OF NUMBERS (means messages) OF POLITICAL REPRESENTATIVE ADDING TO THE ORDINARY NUMBER LETTER 'K' STOP CODE DEPARTMENT--- LUTOVINOW")*

## Zero-Leakage External Controls (`targets/swet1921/dvp.u32.gz`)

- **Observed score (`404` pairs, `1` unmapped):** **`+0.945634`** (`0 / 378` improving 2-opt swaps)
- **Ctrl 1a (`5,000` random `w = 28` orders):** `0 / 5,000` (`mean = -1.885903`, `sd = 0.099949`, `max = -1.476564`, **`z = +28.33`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.884489`, `sd = 0.099287`, `max = -1.498886`, **`z = +28.50`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -1.059314`, `sd = 0.035821`, `max = -0.984588`, **`z = +55.97`**)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
