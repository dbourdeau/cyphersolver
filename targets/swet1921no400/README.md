# Catalogue #9214 — Soviet SWET-RU Funkspruch Nr. 400 (19 May 1921, Unpublished 29-Column Order `020`): Michalski Report No. 105 on Third Silesian Uprising & Polish Cabinet Crisis (Lutovinov → Chicherin)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#9214` (Cyphersolver, `D = 3, S = 2`)
- **Archive Witness:** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF pp. 85–87` (folios `84–86`, reception `3492`), visually verified directly on native scans with zero sense edits
- **System:** Soviet 1921 `SWET-RU` — frozen Russian table (`targets/swet1921/key.tsv`, unchanged) + **unpublished 29-column Order `020`** (`a = b = 020`, `c = e = 956` digits = `478` pairs; absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`), confirmed blind on **`D=4` companion `#6672`** (`z = +24.70`, `84.42%` verbatim) and **`#9069`** (`z = +31.73`)
- **Prior-Art Disclosure (`first_break: false`):** David Oranchak's Dec 21, 2026 blog page listed `#9214`, `#6672`, and `#9069` with English summaries noting `new 020 (9069)` without publishing the 29-column permutation, Russian reading, controls, or a Cyphersolver PR. This package provides the first published permutation for Order `020`, scan-direct verification on `pp. 85–87`, counter-proved alignment, Russian reading, English translation, zero-leakage controls, and blind confirmations on `D=4` `#6672` and `#9069`.
- **Completeness:** **69 / 96 Russian cipher words verbatim (`71.88%`, `27` holes)**; `468 / 478` pairs mapped (`97.91%`).

## Recovered Unpublished Order `020` (`w = 29`, 0-based `block -> col`)

```text
[1, 6, 24, 2, 5, 8, 13, 0, 10, 17, 23, 9, 18, 28, 21, 22, 20, 25, 7, 12, 3, 11, 14, 16, 15, 4, 19, 27, 26]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Номер сто [п]ять от "Михальского". Си[ле]з[с]кии вопрос и отноше[ни]е к нему "Антанты" является сеичас центральным пунктом всеи по[ль]скои поли[ти]ки. Назревающи[и] за последнее врем[я] министерскии кризис сеичас, после единогласно принятого [се]имовои комис[си]еи инодел требования отставки "Сапег[и]", обострился до краиност[и], и падение кабинета "Витоса" является, быть может, вопросом б[ли]жаиших днеи. Соз[да]ние нового кабин[ет]а вызывает большие затруднения ввиду от[с]утствия опреде[ле]нного сеимового бо[ль]шинства, [зпт], неудач в иностраннои полити[к]е и перманентного финансового и економического кризиса. Образование кабинета, опирающегося [на] центролев, невозмож[но] вследствие отказа ["П.П.С."] вс[т]упить в министерство, зпт, об"ясняющегося разногласиями в [си]лезскои внутреннеи [по]литике между ["Корфанты"] и местными "П.П.С[.]" Продолжение след.*

> **English:** *"Number one hundred and [f]ive from 'Michalski'. The Si[le]s[i]an question and the 'Entente's' attitu[de] toward it are now the central point of all Po[li]sh poli[ti]cs. The ministerial crisis brewi[ng] lately has now, following the unanimous demand of the [Se]jm Foreign Affairs Commi[tt]ee for the resignation of 'Sapieh[a]', sharpened to the extrem[e], and the fall of the 'Witos' cabinet is perhaps a matter of the com[in]g days. The for[ma]tion of a new cabin[et] presents great difficulties owing to the a[bs]ence of a defi[ni]te Sejm ma[jo]rity, [comma], failures in foreign poli[cy], and the permanent financial and economic crisis. The formation of a cabinet resting [on] the Center-Left is impossi[ble] due to the refusal of the ['P.P.S.'] to en[t]er the ministry, comma, explained by disagreements in [Si]lesian internal [po]licy between ['Korfanty'] and the local 'P.P.S.[.]' To be continued."*

## Zero-Leakage External Controls (`targets/swet1921/dvp.u32.gz`)

- **Observed `#9214` (`478` pairs, `10` unmapped):** **`+1.022608`** (`0 / 406` improving 2-opt swaps)
- **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (`mean = -1.797340`, `sd = 0.090427`, `max = -1.484152`, **`z = +31.18`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.806536`, `sd = 0.090806`, `max = -1.484097`, **`z = +31.16`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -1.027771`, `sd = 0.030492`, `max = -0.956898`, **`z = +67.24`**)
- **Blind confirmation `D=4` `#6672` (relay 180, `644` digits):** **`+0.922617`**, Ctrl 1a `0/5,000` **`z = +24.70`**, Ctrl 1b `0/5,000` **`z = +24.63`**
- **Blind confirmation `#9069` (Nr. 265, `998` digits):** **`+0.947342`**, Ctrl 1a `0/5,000` **`z = +31.73`**, Ctrl 1b `0/5,000` **`z = +32.02`**

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
