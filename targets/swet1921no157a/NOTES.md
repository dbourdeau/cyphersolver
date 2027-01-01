# SWET radiogram no. 547 (internal nos. 157a & 156a), Boris Stomonyakov via Yuri Lutovinov (Berlin/Nauen) to Andrei Lezhava via Georgy Chicherin (Moscow), 20 June 1921 (catalogue 9171)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of `targets/swet1921`). Read in part (**72 of 85 Russian cipher words stand whole verbatim, 84.7%**; `331 / 334` two-digit pairs mapped, `3` unmapped from `?` slots). **First break (`first_break: true`, `method: "key recovered from ciphertext-only"`):** first reading, with the **19-column SWET Order `083`**, found by the contributor from the ciphertext; the same order stands in a result file that David Oranchak published on 21 December 2026 without reading the message (see the last section). It is absent from `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, and every existing `targets/swet*` file.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF p. 94`: purple-ribbon typed Polish Cipher Bureau intercept (`nr. 239 Naeun do Moskwy dnia 2[1]/6 / w 155 21/6 12 20 tschitcherin moskau .- / Funkspruch n 547 20 juns 1911 (swet) .-`, closing `92763 24588 11900 .0 Lutowinow .-`). Catalogue 9171 (`D = 3, S = 2`, vetted open). The inner date `20 juns 1911` is a clear typist slip for **20 June 1921** (confirmed by relay date `21/6` and the internal reference to Lezhava's `2222/356` of `17 June`).

- **Scan-direct transcription:** Every line and anomaly was verified directly on zoomed high-resolution crops of `I_301_8_660_1.pdf` p. 94. No archival scans are redistributed in this package.

## Key (Novel 19-Column Order `083`)

**Transposition order** (`w = 19`), absent from `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, and all existing `targets/swet*` permutations, recovered strictly ciphertext-only via simulated annealing + deterministic polish scored against frozen external `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}` (letter table unchanged):

```text
[1, 7, 15, 17, 12, 0, 5, 8, 11, 14, 16, 13, 3, 6, 9, 10, 2, 18, 4]
```

- **Opener:** `60608` (all-even -> `SWET-RU`).
- **Indicators:** Late quintets `92763 24588` decode in order-then-length sequence to **`083`** and **`668`**. Early middle digits `78?33 14538` (with `?` at the dropped middle digit of short 4-digit `L01 g4 = 1546`) confirm length **`c = 668`** and order pattern `0?3` matching `083`.
- **Shape:** `139` clean groups (`1` opener + `138` body groups) -> `670` raw digits ending in `11900` (`2` trailing fill zeros -> exact `668` payload digits = `3` columns of length 36 and `16` columns of length 35 = `334` pairs).

## Tests

- `python replay.py <path/to/targets/swet1921>` verifies novelty against `pool.tsv` and `swet1921_latin/orders.tsv`, checks indicators, reproduces `decryption.txt` identically, and confirms DVP score `+0.886869`, exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription (`?` slots masked as unmapped `00`, zero sense back-filling) against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`334` pairs, `3` unmapped):** **`+0.886869`**
  - **Ctrl 1a (`5,000` random `w = 19` orders):** `0 / 5,000` (mean `-1.860696`, std `0.108395`, max `-1.417882`, **`z = +25.35`**).
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.858224`, std `0.108733`, max `-1.364456`, **`z = +25.25`**).
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-1.101838`, std `0.025884`, max `-1.022352`, **`z = +76.83`**).

## Transcription doubts

Every physical anomaly on `CAW-WBH I.301.8.660/1 p. 94` was verified visually on high-resolution crops and kept faithful in `transcription.txt` (zero sense-based digit guesses):

- **`L01 g4 = 1546`** (4 digits): Missing one digit; alignment places `?` at the middle slot `15?46`, simultaneously explaining why early indicator `a` missed its middle digit (`78?33`) and producing one unmapped pair `p[118] = ?4` in `[?4]ридцадо` (*тридцати*). Checked: image, decode, transcription.
- **`L01 g7 = 11161[5/]`**: Typed `11161` followed by a diagonal-slashed `5`; read as 5-digit `11161`. Checked: image, transcription.
- **`L04 g8 = 755531`** (6 digits): Clear typewriter double-strike of `5`; normalized to `75531` in `replay.py`/`control.py` (preserved as `755531` in `transcription.txt`). Checked: image, decode, transcription.
- **`L05 g12 = 0541?`**: Fifth digit is heavily overstruck (`1` over another figure); kept masked as `?`, producing unmapped `p[166] = 9?` (stop `.` between `здешних` and `нр`). Checked: image, decode, transcription.
- **`L06 g1 = 00409`**: Crisp typed `9` verified directly on `crop_9171_bot.png` (matching `9` in `10049` and `63914` directly above). Checked: image, decode, transcription.
- **`L06 g4 = 4664`** (4 digits): Missing one digit; alignment places `?` at slot `46?64`, producing unmapped `p[289] = ?5` in `дос[?5]вка` (*доставка*). Checked: image, decode, transcription.
- **`L08 g4 = 3566392321`** (10 digits) and **`L11 g13 = 9574 9`**: Two groups typed with no intervening space (`35663 92321`), and one group typed with an internal space (`95749`). Preserved as printed in `transcription.txt` and normalized in `replay.py`/`control.py`. Checked: image, transcription.
- **`L08 g11–g12 = 81140[3/] 81140`**: First `81140` has a slashed trailing `3`, followed immediately by a clean retype `81140`. Removing one duplicate restores exact 25-group count between `00075` and `00100`. Checked: image, decode, transcription.
- **`L10 g12 = 4125?`**: Fifth digit is a dark overstrike blot over `8`; kept masked as `?` (note: in `raw_digits` this position lands on the second trailing fill zero at index 669, outside the 668-digit payload!). Checked: image, transcription.

## Remaining gaps

- 13 of 85 words contain single-digit transmission/typing slips or the two 4-digit `?` slots (*июня*, *процентов*, *от*, *тридцати*, *финляндских*, *доставки*, *количества*, *германской*, *контрабандируется*, *Петроград*, *доставка*, *шесть*, *Стомоняков*) — blocker: illegible/source-copy slip (would require a second reception copy to resolve the original digits).

## Escalation

- [x] siblings: checked `ww1_soviet.json` and CAW-WBH `660/1–660/2`; no second copy of Funkspruch 547 identified yet.
- [x] known keys: checked `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, and all `targets/swet*` — Order `083` (`w = 19`) is in none of them.
- [x] prior art: Catalogue `#9171` vetted open (`D = 3, S = 2`), no earlier reading; the order is in a public result file of David Oranchak (last section).
- [x] scan check: all 13 lines verified directly on zoomed high-resolution crops of `CAW-WBH I.301.8.660/1 p. 94`.

## Earlier publication and review (28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) lists this message as not read, and the list of new orders there does not have `083`. But one result file, [s_9171.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/joint/s_9171.json), has an order of 19 columns for it that is the same as the one here in every column. Its output is damaged, because the short groups and the group sent twice were not put right. So the order was public before this work; the reading is new.

The review repeated the search on this message alone, from random starts: 4 of 16 reached the same 19 columns (+0.9093), and shuffled texts reached at most -1.02. The order can be found from this ciphertext alone.

Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in 12 of the 20 runs, so this control is a fair one.
