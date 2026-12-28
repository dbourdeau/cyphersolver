# Russo-Chinese Bank Figure Code A (Dmitri Pokotilov, Peking, 1900)

Unified archive and codebook extension for all **23 Figure Code A telegrams** sent by Dmitri Pokotilov (head of the Russo-Chinese Bank in Peking) to the Russian Ministry of Finance, I. P. Shipov (Chipoff), and A. N. Wentzel in St. Petersburg between **28 May and 12 June 1900** (PAAA RZ 201/18497, images 293–377; catalogue `#12517–#12544`, excluding the 6 Figure Code B wires to Manchuria).

## Prior Work & Attribution

- **George Lasry (`lasry`)**, *The WWI Cipher Repository* (`https://www.ww1ciphers.com/code/russo-chinese-bank-1900`, December 2026): published the transcriptions of all 23 telegrams, discovered the 100-entry even/odd Julian day two-digit prefix bijection and the grammatical case/plural/verb prefix system (`0–9`), and reconstructed 428 four-figure roots, 19 three-figure groups, 76 English/German/Dutch codewords, and 2 single-letter markers.
- **This package**: unifies all 23 unclaimed S=4 catalogue targets (`#12517, #12518, #12521, #12522, #12523, #12527–#12544`) under one shared `key.tsv` and `even_day_table.tsv`, implements deterministic decoding (`decode.py`), mechanical replay (`replay.py`), full English translations (`translation.md`), and a 5,000-permutation statistical control (`control.py`), and extends the codebook by **7 newly verified four-figure entries** (+8 token occurrences, bringing `#12543` / `img375` to **100.0%** decoded).

## Newly Recovered Codebook Entries (7 roots, +8 occurrences)

Six of the seven new entries are constrained by the 1900 Russian alphabetical bracketing within each 100-line page (or historical syllable match for `7006 Пу-`), while `7125 полученіе` is placed by **headword grouping** immediately after `7124 получить` (not strict alphabetical order, since `е` precedes `и`), together with grammatical prefix syntax and contemporary historical records:

| Odd 4-digit | Even 4-digit | Russian (1900) | English | Ordering / Historical Proof |
| :--- | :--- | :--- | :--- | :--- |
| `0851` | `9351` | `отецъ` | father | `0839 отдать < 0851 < 0852 отозвать`; `img375` (`29351` gen. *отца наслѣдника Дуань-ванъ*) |
| `2438` | `7738` | `наслѣдникъ` | heir apparent | `START < 2438 < 2449 настаивать`; `img375` (`27738` gen. *отца наслѣдника Дуань-ванъ*, Prince Tuan, father of heir apparent Pujun) |
| `6168` | `4068` | `можетъ` | (he/it) can | `6155 мостъ < 6168 < 6170 могутъ` (under headword *мочь*); occurs in `img367` & `img373` |
| `7006` | `3106` | `Пу-` | Pu- (Puxing) | `img375` (`3106-синь` = *Пу-синь*, 溥興, appointed to Tsungli Yamen with Qixiu & Natong on 10 June 1900) |
| `7125` | `3025` | `полученіе` | receipt | Headword grouping immediately after `7124 получить` (not strict alphabetical order, since `е` precedes `и`); `img307` (`67125` prep. *о полученіи дополнительныхъ циркуляровъ*) |
| `8204` | `0204` | `до сихъ поръ` | until now, so far | `8202 до < 8204 < 8208 добиваться` (`02→82`); `img293` (*но происшествій до сихъ поръ не [2724]*) |
| `8784` | `0784` | `приказаніе` | order, instruction | `8776 признать < 8784 < 8788 приказъ` (`07→87`); `img326` (*получилъ приказаніе отъ [almsdeed]*) |

## Verification Summary

- **Coverage**: **1,108 / 1,230 cipher units decoded (90.08%)** across 23 telegrams (4 telegrams at 100.0%: `#12532`, `#12534`, `#12543`, `#12544`); **122 open cipher units** strictly bracketed `[...]`.
- **Schema check**: `python3 docs/_check_profile.py pokotilov1900` → `result: valid` (`0 unknown field(s)`).
- **Mechanical replay**: `python3 docs/_replay.py pokotilov1900 --check` → `1,256/1,256 words exact (100.0%)`, `unmarked 0 (0.0%)`, `reproduces (every difference marked)`.
- **Statistical control (`control.py`, 5,000 permutations)**:
  - *Control 1 (ciphertext-only, non-circular — tests Lasry's 100-entry even/odd Julian day bijection, not the 7 newly added roots)*: shared distinct 4-digit roots **104** vs null **10.178 ± 3.217** (max 23), **`z = 29.16`**, **`0/5,000`**; cross-day equal-root pairs **1,506** vs null **41.129 ± 58.371** (max 736), **`z = 25.10`**, **`0/5,000`**.
  - *Control 2 (fitted-table Russian bigram check, explicitly non-blind)*: **32** vs null **0.140 ± 0.442** (max 9), **`z = 72.13`**, **`0/5,000`**.
