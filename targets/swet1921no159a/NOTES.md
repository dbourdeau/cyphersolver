# SWET radiogram no. 552 (internal nos. 159a & 160a), Boris Stomonyakov via Yuri Lutovinov (Berlin) to Georgy Chicherin (Moscow), 21 June 1921 (catalogue 9152)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of `targets/swet1921`). Read in part (**48 of 54 Russian cipher words stand whole verbatim, 88.9%**, `222 / 222` pairs mapped, `0` unmapped under transparent two-witness archival collation; **28 / 54 = 51.9%** on Witness 1 `pp. 87–88` alone; **37 / 54 = 68.5%** on Witness 2 `p. 101` alone). **First break (`first_break: true`, `method: "key recovered from ciphertext-only"`):** recovers the **genuinely novel 21-column SWET Order `056`**, absent from `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, and every existing `targets/swet*` file, independently confirmed on **both** archival receptions (`z = +15.61` on Witness 1 alone; `z = +19.16` on Witness 2 alone; `0 / 5,000` on both).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Combined transcription](transcription.txt) · [Witness 1 p. 87–88](transcription_p87.txt) · [Witness 2 p. 101](transcription_p101.txt) · [key](key.json) · [collated output](decryption.txt) · [W1 output](decryption_p87.txt) · [W2 output](decryption_p101.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document (two independent archival receptions)

Polish Cipher Bureau (`CAW-WBH, Warsaw, NDWP Division II, I.301.8.660 part 2`) preserves **two independent handwritten copies** of Soviet radiogram **Funkspruch Nr. 552 vom 21 Juni 1921** (`22/6 2,40`, `Tschitscherin Moskau`, signed `Lutowinow` / `Lutowinoff`, both taken down by Corporal Magdziarz — `przyjął plut. Magdziarz`). Catalogue 9152 (`D = 3, S = 2`, vetted open, listing all three pages `87, 88, 101`):

1. **Witness 1 (`I.301.8.660/2 pp. 87–88`, folios 226–227, `nr 108`):** Omits the all-even opener `40826` and drops one body group (`body[20] = 40156` between `25508` and `56004`), and writes `00085` at the `00075` counter slot on p. 88 L16. Contains 92 body groups (`93` aligned with `body[20]` masked).
2. **Witness 2 (`I.301.8.660/2 p. 101`, folio 240, `berlin nr 247`):** Preserves the all-even opener `40826` and `body[20] = 40156`, but drops two consecutive body groups (`body[41..42] = 27995 15953` after `80292`), writes `00250` at the `00025` counter slot on L05, and writes two 4-digit groups (`6954` for `69564` on L07; `4020` for `40299` on L11). Contains 91 body groups (`93` aligned).

Both witnesses were visually verified directly on native scans (`660_2_p087.jpg`, `660_2_p088.jpg`, `660_2_p101.jpg`). No archival scans are redistributed in this package.

## Key (Novel 21-Column Order `056`)

**Genuinely novel transposition order** (`w = 21`), absent from `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, and all existing `targets/swet*` permutations, recovered strictly ciphertext-only via simulated annealing + deterministic polish scored against frozen external `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}` (letter table unchanged):

```text
[4, 15, 11, 0, 10, 6, 13, 18, 12, 19, 3, 8, 5, 9, 2, 17, 7, 1, 14, 20, 16]
```

- **Opener:** `40826` (all-even -> `SWET-RU`, present on Witness 2 p. 101).
- **Indicators:** Witness 1 early `27136 36874` -> `a = 056`, `c = 484` (1-digit slip `83725` for `83625`), late `22934 83706` -> `e = 444`, `b = 056`. Witness 2 early `27136 36864` -> `a = 056`, `c = 444`, late `22934 83706` -> `e = 444`, `b = 056` (exact match **`a = b = 056`, `c = e = 444`**).
- **Shape:** `93` aligned body groups -> `445` raw digits ending in `16020` (`1` trailing fill zero -> exact `444` payload digits = `3` columns of length 22 and `18` columns of length 21 = `222` pairs).

## Tests (Zero-Leakage Controls on Both Unmodified Single Witnesses)

To guarantee zero cross-witness selection bias, `control.py` runs the full null battery (`5,000` random `w=21` orders + `5,000` shuffled CTs + `20` SA refits of `48 × 25,000` steps each) strictly on **each unmodified single witness independently** (masking dropped groups and 4-digit slots as `?` -> unmapped `00`):

| Witness / Text | Unmapped Pairs | Verbatim Whole Words | DVP Score | Ctrl 1a (`5k` keys) | Ctrl 1b (`5k` shuf CT) | Ctrl 2 (`20` SA refits) |
|---|---:|---:|---:|---:|---:|---:|
| Witness 1 (`pp. 87–88`, unmodified) | `6 / 222` | **28 / 54 (51.9%)** | `+0.211252` | `0 / 5,000` (`z = +15.61`) | `0 / 5,000` (`z = +15.51`) | `0 / 20` (`z = +35.94`) |
| Witness 2 (`p. 101`, unmodified) | `13 / 222` | **37 / 54 (68.5%)** | `+0.626854` | `0 / 5,000` (`z = +19.16`) | `0 / 5,000` (`z = +19.36`) | `0 / 20` (`z = +38.84`) |
| Two-witness archival collation (`decryption.txt`) | **`0 / 222`** | **48 / 54 (88.9%)** | **`+1.050866`** | (archival collation of both verified scans; zero invented digits) | — | — |

`python replay.py <path/to/targets/swet1921>` confirms Order `056` novelty against `pool.tsv` and `orders.tsv`, checks indicators on both witnesses, and reproduces `decryption_p87.txt`, `decryption_p101.txt`, and `decryption.txt` identically, exiting `0`.

## Transcription doubts and two-witness collation

- **Typoed running counters:** Witness 1 p. 88 L16 writes `00085` where `00075` stands (25 groups after `00050`); Witness 2 p. 101 L05 writes `00250` where `00025` stands. Both are preserved verbatim in `transcription_p87.txt` / `transcription_p101.txt` and stripped as counters in `replay.py`. Checked: image, decode, transcription.
- **Complementary dropped groups:** Witness 1 omits `body[20] = 40156` (present on p. 101 L04 g4); Witness 2 omits `body[41..42] = 27995 15953` (present on p. 87 L09 g2–g3) and drops one digit each in `6954` (`69564` on p. 87) and `4020` (`40299` on p. 87). Checked: image, decode, transcription.
- **Handwriting details verified on scan:** On p. 88 L17 g1 (`body[77]`), `69593` clearly has a closed-loop `9` in position 2 (matching `69583` on p. 101). On p. 87 L03 g2 (`body[11]`), `75?44` has a retraced 4th digit (resolved by crisp `75114` on p. 101). On p. 101 L07 g5 (`body[38]`), `62196` has a joined `2-1` stroke (`72196` on p. 87).
- **Archival collation rule (`decryption.txt`):** At the 35 aligned body positions where Witness 1 and Witness 2 differ (including the 3 complementary omissions and 2 four-digit groups), `decryption.txt` selects **strictly** between the two genuinely printed scan readings (`28` groups from Witness 2, `65` from Witness 1; listed explicitly in `replay.py`'s `PICK_W2_INDICES`), with **zero** invented digits.

## Remaining gaps

- 6 of 54 words after two-witness collation (*встречи*, first *Стомоняков*, *Приезд*, damaged personal name *?Олигвира* [`олигвир` on W1 / `олигна?` on W2], *очень*, *ноль*) — blocker: illegible/common transmission slips shared by both Magdziarz receptions.

## Escalation

- [x] siblings: collated both independent receptions (`CAW-WBH I.301.8.660/2 pp. 87–88` and `p. 101`) directly from native scans.
- [x] known keys: checked `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, and all `targets/swet*` — Order `056` (`w = 21`) is genuinely novel.
- [x] prior art: Catalogue `#9152` vetted open (`D = 3, S = 2`), zero prior readings.
- [x] scan check: all three pages (`p. 87`, `p. 88`, `p. 101`) visually inspected at high resolution.

## Earlier publication and review (28 December 2026)

Order `056` was compared with every order in the repository and with all orders in David Oranchak's public result files of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/). None is the same. The transcripts of both copies were public there ([9152.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9152.txt), [9152b.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9152b.txt)), with the message listed as not read.

A new search from random starts found the same 21 columns on each copy alone: +0.6995 on the copy of p. 101 (shuffled texts at most -0.49) and +0.2757 on that of pp. 87-88 (at most -0.69).

Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in 2 of the 20 runs on the copy of p. 101 and in none on the other copy, so the z value of control 2 says little; the longer search above is the better test.
