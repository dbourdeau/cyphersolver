# Catalogue #9154 — Soviet SWET-RU Funkspruch Nr. 555 (22 June 1921, Unpublished 28-Column Order `021`): Michalski Report No. 110 on Western Press Rumors of Soviet Aid to Kemalists (Lutovinov → Chicherin)

- **Author:** João Costa (`joaocpst-code`, Independent Researcher)
- **AI Disclosure:** Antigravity (Gemini Neon)
- **License:** CC BY 4.0 (no archival scans redistributed)
- **Catalogue ID:** `#9154` (Cyphersolver, `D = 3, S = 2`)
- **Archive Witnesses:** `CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 2, PDF pp. 94–95` (primary copy, ff. 233–234) and `pp. 99–100` (second copy, ff. 238–239), visually verified directly on native scans with zero sense edits
- **System:** Soviet 1921 `SWET-RU` — frozen Russian table (`targets/swet1921/key.tsv`, unchanged) + **unpublished 28-column Order `021`** (`a = b = 021`, `c = e = 796` digits = `398` pairs; absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`), confirmed blind on companions **`#9008`** (`z = +22.21`) and **`#9098`** (`z = +18.33`)
- **Prior-Art Disclosure (`first_break: false`):** David Oranchak's Dec 21, 2026 blog page listed `#9154`, `#9008`, and `#9098` with English summaries noting `new 021 (9154)` without publishing the 28-column permutation, Russian reading, controls, or a Cyphersolver PR. This package provides the first published permutation for Order `021`, full scan-direct verification on both copies, Russian reading, English translation, zero-leakage controls, and blind confirmations on `#9008` and `#9098`.
- **Completeness:** **90 / 99 Russian cipher words verbatim (`90.91%`, `9` holes)** on unmodified primary witness `pp. 94–95` (**94 / 99 = `94.95%`, `5` holes** under transparent two-witness collation with `p. 100`); `396 / 398` pairs mapped (`99.50%`).

## Recovered Unpublished Order `021` (`w = 28`, 0-based `block -> col`)

```text
[13, 20, 27, 14, 2, 7, 3, 17, 19, 0, 26, 12, 23, 6, 16, 15, 4, 10, 18, 22, 25, 9, 11, 5, 21, 24, 1, 8]
```

## Decrypted Plaintext & English Translation

> **Russian (reading):** *Номер сто десять от Миха[ль]ского. В послед[нее] время советская [пресса] изобилует всевозможными фантастическими сведениями об активнои помощи, оказываемои Совроссиеи кемалистам. Самое малое, что сообщается — ето снабжение нами турок оружием и амуниц[и]еи. Корреспондент Таимса из Смирны называ[ет] порты Сино[п и] Инеболи. Но целыи р[я]д агентов и газет, как ["Ест]-тире-Еуропе", "Централь-тире-Невс", "Морнинг-тире-Пост", идут дальше, сообщая как о якобы вновь заключенном в Баку договоре с турками, согласно которому Россия обязалась послать в Турцию и Мессопотамию значительные силы, так даже и о том, будто значительные русские силы, в том числе козацкие отряды, уже пр[и]были в Турцию. Прод. след.*

> **English:** *"Number one hundred and ten from Micha[l]ski. Lately the Soviet [Allied/foreign?] [press] has been teeming with all sorts of fantastic reports about active assistance rendered by Soviet Russia to the Kemalists. The very least that is reported is our supplying the Turks with arms and ammun[i]tion. The Times correspondent from Smyrna nam[es] the ports of Sino[p and] Inebolu. But a whole se[r]ies of agents [agencies] and newspapers, such as ['East]-Europe', 'Central-News', and 'Morning-Post', go further, reporting both about a treaty allegedly newly concluded in Baku with the Turks under which Russia undertook to send considerable forces to Turkey and Mesopotamia, and even that considerable Russian forces, including Cossack detachments, have already arr[i]ved in Turkey. To be continued."*

## Zero-Leakage External Controls (`targets/swet1921/dvp.u32.gz`, Unmodified Primary Witness)

- **Observed score (`398` pairs, `2` unmapped):** **`+0.959103`** (`0 / 378` improving 2-opt swaps; two-witness collation: `+0.988154`, `1` unmapped)
- **Ctrl 1a (`5,000` random `w = 28` orders):** `0 / 5,000` (`mean = -1.862185`, `sd = 0.101202`, `max = -1.488743`, **`z = +27.88`**)
- **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.866528`, `sd = 0.099406`, `max = -1.551302`, **`z = +28.43`**)
- **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -1.042514`, `sd = 0.032375`, `max = -0.994471`, **`z = +61.83`**)
- **Blind confirmation `#9008` (Nr. 642, `798` digits):** **`+0.509132`**, Ctrl 1a `0/5,000` **`z = +22.21`**, Ctrl 1b `0/5,000` **`z = +21.90`**
- **Blind confirmation `#9098` (Nr. 179, `402` digits):** **`+0.773311`**, Ctrl 1a `0/5,000` **`z = +18.33`**, Ctrl 1b `0/5,000` **`z = +18.43`**

## Standalone Verification

```bash
python replay.py /path/to/targets/swet1921
python control.py /path/to/targets/swet1921
```
