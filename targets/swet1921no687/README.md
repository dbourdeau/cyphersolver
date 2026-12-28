# Catalogue #9167 — SWET-RU Funkspruch Nr. 687 (21 July 1921, 22-Column Order `087`): Żeligowski, Petliura & Bucharest Intelligence Report (Kopp → Chicherin)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#9167` (Cyphersolver, `D = 3, S = 2`; `first_break: false` — David Oranchak's Dec 21, 2026 blog page posted an English summary noting `new 087 (9167)` together with the complete order (`new_orders.tsv`) and the literal Russian output, not divided into words (`results/summary.json`), but no divided Russian reading and no pull request; Order `087` is absent from `pool.tsv` and `orders.tsv` and was found again from the ciphertext by the contributor)
- **Archive Witness (directly verified on native scan):** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF p. 118` (folio 117, upper message: typed Polish intercept `Poz do Msp dnia 23/7 g odz 20.15 / tschitscherin moskau . / funksoruch numero 687 von 21 juli swet .-`, signed `kopp .-`)
- **System:** Soviet 1921 `SWET-RU` — frozen Russian two-digit table (`targets/swet1921/key.tsv`, unchanged) + **22-column Order `087`** (`836` payload digits = `22 × 38` rectangle = `418` pairs, `fill = 4`)
- **Indicators:** Opener `26480` (all-even → `SWET-RU`); `a = b = 087`, `c = e = 836` (exact; all six count markers `00025..00150` exact).
- **Completeness (unmodified scan-direct transcription, short field `3312` masked in full as `?????`):** `405 / 418` pairs mapped (`13` unmapped `?` pairs: `8` from 7 overstruck scan digits + `5` from `3312 -> ?????`; `0` unassigned `00`/`61` cells); **70 / 86 Russian cipher words stand whole verbatim (`81.4%`, 16 holes)** (or **69 / 86 = `80.2%`, 17 holes** counting 1921 *"Букарест"* against modern *"Бухарест"*).

## Recovered 22-Column Order `087` (`w = 22`, 0-based `block -> col`)

```text
[18, 12, 0, 8, 6, 9, 11, 16, 17, 14, 20, 21, 3, 7, 15, 13, 1, 2, 4, 10, 5, 19]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Прод. [номера] шесть восемь шесть. Кроме того, нет [сомнений], [что] лондонское правительство не оказало бы "Польше" поддержки против "[Совроссии]" и "Ковенской Литвы". В связи с [этими] фактами [польвоенмин] производит реорганизацию армии "Желиговского["], подкрепляя её элементами, пользующимися лучшим мнением в польармии. Все солдаты армии "Желиговского["] получат [паспорты] "Средней Литвы". Румынское пра. очень интересуется [повстанческим] движением, распространяющимся в "[Украине]" в [связи] с голодом. [Румынпосол] в "[Варшаве]" [конферировал] о [значении] повстанческого [украинского] [движения] с атаманом "Петлюрою". Существует предположение, что штаб "Петлюры" и "Перемыкина" будут перенесены в "Букарест"[.] Прод. след.*

> **English:** *"Continuation of [no.] 686. Besides, there is no [doubt] [that] the London government would not lend 'Poland' support against '[Soviet] Russia' and 'Kovno Lithuania'. In connection with [these] facts, the Polish [War Ministry] is carrying out a reorganization of the army of 'Zeligowski', reinforcing it with elements enjoying a better reputation in the Polish army. All soldiers of 'Zeligowski's' army will receive [passports] of 'Central Lithuania'. The Romanian government is very interested in the [insurgent] movement spreading in '[Ukraine]' in [connection] with the famine. The Romanian [envoy] in '[Warsaw]' [conferred] on the [significance] of the [Ukrainian] insurgent [movement] with Ataman 'Petliura'. There is a supposition that the staffs of 'Petliura' and 'Peremykin' will be transferred to 'Bucharest'. To be continued."*

## Zero-Leakage Statistical Controls (`targets/swet1921/dvp.u32.gz`, Unmodified Scan-Direct)

- **Observed score (`418` pairs, `405` mapped, `13` unmapped):** **`+1.207825`** (`0 / 231` improving 2-opt swaps)
- **Ctrl 1a (`5,000` random `w = 22` orders):** `0 / 5,000` (mean `-1.745475`, sd `0.103281`, max `-1.354362`, **`z = +28.59`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.765671`, sd `0.095608`, max `-1.432396`, **`z = +31.10`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-1.029612`, sd `0.032567`, max `-0.935407`, **`z = +68.70`**)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
