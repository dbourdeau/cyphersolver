# Catalogue #9173 — Soviet SWET-RU Funkspruch Nr. 593 (1 July 1921, 29-Column Order `028` Tail `..., 2, 5`): Michalski Report on Skirmunt & Polish Intelligence in Kharkiv (Brodowski → Chicherin)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#9173` (Cyphersolver, `D = 3, S = 2`)
- **Archive Witness:** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF p. 34` (folio `33`, `l. 78.-`), visually verified directly on zoomed native scan crops (`2508×2410`), correcting `L04 g10` (`71178` → printed `71173`, restoring `принять`) while preserving all 21 faint/bowl-only/overstruck digits strictly as `?`
- **System:** Soviet 1921 `SWET-RU` — frozen Russian table (`targets/swet1921/key.tsv`, unchanged) + 29-column Order `028` tail `(..., 2, 5)` (`a = b = 028`, `c = e = 898` digits = `449` pairs; absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`), shared with companion `targets/swet1921no725` (`#12697` / `#9187`) and contrasted with `targets/brodowski1921no582` (`..., 5, 2` variant)
- **Prior-Art Disclosure (`first_break: false`):** David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#9173` as `read` under `new 028 (9173)` with an English summary and raw transcript `9173.txt`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR. This package supplies the scan-verified transcription, full Russian reading, English translation, head-to-head `(..., 2, 5)` vs `(..., 5, 2)` verification, and zero-leakage external controls.
- **Completeness:** **71 / 103 Russian cipher words verbatim (`68.93%`, `32` holes)** (`72 / 103 = 69.90%` counting 1921 *аггресивных*); `428 / 449` pairs mapped (`95.32%`).

## Order `028` (`w = 29`, Tail `..., 2, 5`, 0-based `block -> col`)

```text
[12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 2, 5]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *[Прод.] нр. [п]ять девять два. Скирмунт [от]ветил, что ввиду своего внутреннего положения [По]льша решительно не желает никаких конфли[к]тов с Совроссиеи. Не[смо]тря на несомненное уси[ле]ние во Франци[и] интереса к кавказским со[бы]ти[ям] в связи с турецкими делегатами, счита[ю] сведение в [э]т[о]и форме вздорным[.] [Скирмунт] пускает в [хо]д подо[б]ные сведения для [де]популяризации Франции. [Ко]нсу[ло]м в Харькове и главою местного [дефензивы] [польправ] наз[на]чило бывшаго кон[су]ла в Берлине и Гамбурге и [гла]ву дефензивы в Германии Харварта. Сотрудники консульства будут назна[че]ны по соглашени[ю] с "Петл[ю]ро[ю]". Нужно принять меры, но ни[ско]ль[ко] не усматривать в [этих] спо[ра]дичес[ки]х проя[в]лени[я]х прежних [те]нденции признака каких бы то ни было [агрессивных] намерении реша[ю][щ]их фа[к]тов. Михальскии.*

> **English:** *"[Continuation] of no. [five] nine two. Skirmunt [re]plied that, in view of its internal situation, [Po]land resolutely desires no confli[c]ts with Soviet Russia. De[spi]te the undoubted intensi[fi]cation in Franc[e] of interest in Caucasian ev[en]ts in connection with the Turkish delegates, [I] consider the report in [th]is form absurd[.] [Skirmunt] puts such reports into [circ]ulation in order to [de]popularize [discredit] France. As [co]nsu[l] in Kharkiv and head of the local [Defensywa], the [Polish government] appo[in]ted Harwart, former con[su]l in Berlin and Hamburg and [he]ad of the Defensywa in Germany. The consulate staff will be appoin[te]d in agreemen[t] with 'Petl[iu]r[a]'. Measures must be taken, but one must [not in the least] see in [these] spo[ra]d[ic] manifes[ta]tions of former [te]ndencies a sign of any [aggressive] intentions on the part of deci[si]ve fa[c]ts [factors]. Michalski."*

## Zero-Leakage External Controls (`targets/swet1921/dvp.u32.gz`)

- **Observed score (`449` pairs, `21` unmapped):** **`+0.901359`** (`0 / 406` improving 2-opt swaps)
- **Swapped-tail `(..., 5, 2)` comparison (`brodowski1921no582`):** `+0.315664` (`22` unmapped; margin **`+0.585696`** in favor of `..., 2, 5`)
- **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (`mean = -1.694579`, `sd = 0.090435`, `max = -1.341209`, **`z = +28.70`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.693286`, `sd = 0.090914`, `max = -1.352247`, **`z = +28.54`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -0.919520`, `sd = 0.023289`, `max = -0.879325`, **`z = +78.18`**)

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
