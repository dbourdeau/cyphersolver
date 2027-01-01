# Notes — `swet1921no344` (Catalogue #6252)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of `targets/swet1921`). Read in part, 24 of 70 words (first break, new width-20 SWET transposition Order `066` recovered ciphertext-only from a physically truncated single-witness intercept).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Strict verbatim whole-word count:** **`24 / 70` (`34.29%`)** cipher words stand completely intact with zero missing digits and zero operator slips.
- **Intact-column coverage:** **`590 / 628` (`93.95%`)** of the raw payload survives above the physical scissor cut (`589 / 628 = 93.79%` visible digits excluding the single typewriter period in `5.174`), yielding **`275 / 314` (`87.58%`)** intact dinome pairs with **`0` unmapped `?` pairs** (`255 / 275 = 92.73%` exact Russian plaintext dinomes; 20 isolated 1921 single-digit reception/copy slips).
- **Why strict whole-word share is 34.3% despite 93.9% payload survival:** The bottom scissor cut removed `blk 19` (`col 10`, all 31 digits) and the final 7 digits of `blk 18` (`col 2`, rows 25–31). Because `col 10` supplies the tens digit of pair slot 5 on every single one of rows `0..30`, it creates one `[?d]` half-pair every 20 digits, touching 24 otherwise-error-free words. Crucially, **100% (`31 / 31`) of the surviving units digits `d` on `col 10`** match the exact Russian `SWET-RU` dinome required by the sentence (`replay.py` asserts all 31).

## 1. Archival Witness & Physical Truncation (`CAW-WBH I.301.8.660/3 p. 47`)

Typed Polish Cipher Bureau intercept slip (`CAW-WBH, NDWP Division II, I.301.8.660 part 3, folio 326, PDF p. 47`, pencil `326` top right and `245` bottom right; Wayback archive):
- **Header:** `de moskau numer 252 w 148 le 15/7 20r 10- berlin / polpred numer 344 swet --`
- **Opener & counters:** `26084`, followed by 120 body groups and four running counters (`00025`, `00050`, `00075`, `00100`), all spaced at exact 25-group intervals.
- **Physical scissor cut:** The paper strip is horizontally cut immediately below line 11 (`12019`), with black backing visible directly underneath (`w 148` in the heading vs 129 words surviving). Earlier automated sweeps (including David Oranchak's 107-wire SWET survey, which listed `#6252` as `not read`) treated the final groups `10624 74528` as late indicators (`344/248`). In reality, `10624 74528 12019` are payload digits inside `blk 18` (`col 2`); the scissor cut removed the last 7 digits of `col 2`, all 31 digits of `col 10`, the two late indicator groups, and the closing group/signature.
- **Early indicators:** 3rd digits of body groups 1–10 yield `37146` and `51348`. Under frozen `targets/swet1921/decimal.txt`:
  - `37146` → **`066`** (novel transposition order, absent from all 85 known 1921 orders in `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, `targets/anchar1921/`, and `targets/swet1921no*`).
  - `51348` → **`128`** → true payload length **`628`** digits (hundreds digit off by 5, matching the documented `082`→`582` offset in `N387`, `targets/swet1921/indicators.tsv`).

## 2. Scan-Direct Forensic Audit (2× Native Zoom Crops)

`transcription.txt` preserves all printed groups strictly verbatim, including the three six-digit typos and `5?174` (`5.174`). In `replay.py`, three transparent 6→5 group-length normalizations restore exact 5-digit group alignment:
1. **Line 3, `f026`: `300094` → `30094`** (extra repeated `0`).
2. **Line 5, `f046–f047`: `5.174` (`5?174`) and `632023` → `62023`** (on 2× zoom, the `3` in `632023` is noticeably lighter/half-struck compared to `62023`; the typewriter period in `5.174` lands directly on `r27 col 16`, `[?0] = 10 = ме` in `[ме]ры`, confirming `51174`).
3. **Line 9, `f098`: `973409` → `73409`** (extra leading `9`).
4. **Line 2, `f013`: `90426`** (2× zoom confirms oval `0`, not `6`, giving `03 = р` in `[Н]р` on row 19, matching `Н[р] два ш[е]сть один [т]ри` on rows 30–31).
5. **Struck-out/wrapped slips excluded by exact 25-group counters:** Two heavily overstruck characters between `38682` and `63431` (line 7) and partial `418` at the right margin of line 8 (rewritten in full as `41822` at the start of line 9) are excluded; remaining groups give exact 25-group spacing between `00075` and `00100`.

Even under a blind naive first-5 truncation of the three 6-digit groups (`30094 / 63202 / 97340`), Order `066` still scores `SWET-TB = +0.2555` (`z = +16.02`, `0 / 5,000`) and `DVP4 = -2.7994` (`z = +9.09`, `0 / 5,000`).

## 3. Recovered Key & Internal Arithmetic Verification

- **Dinome table:** Unchanged frozen `targets/swet1921/key.tsv` (`SHA-256 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`).
- **Novel width-20 transposition Order `066`:**
  `[5, 12, 17, 0, 7, 14, 16, 1, 8, 11, 4, 3, 6, 18, 19, 15, 13, 9, 2, 10]`
- **Exact internal gold-rouble arithmetic:**
  `9,065,000` (агрономические закупки) + `7,400,000` (скобяные) + `1,750,000` (галантерея) = **`18,215,000`** (*восемнадцать миллионов двести пятнадцать тысяч*).

## 4. Zero-Leakage External Statistical Controls (`control.py`, `control_results.json`)

All controls use strictly external frozen `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}` (zero `#6252` leakage), masking the 38 cut tail digits and the single dot in `5.174`:

| Control | Metric | Observed | Null Mean | Null SD | Null Max | z-score / Margin | Exceedances |
|---|---|---:|---:|---:|---:|---:|---:|
| **Ctrl 1a:** 5,000 random W=20 orders | `SWET-TB` | `+0.4256` | `-1.6111` | `0.1165` | `-1.1243` | `z = +17.49` | `0 / 5,000` |
| **Ctrl 1a:** 5,000 random W=20 orders | `DVP4` | `-2.6793` | `-4.1831` | `0.1522` | `-3.6022` | `z = +9.88` | `0 / 5,000` |
| **Ctrl 1b:** 5,000 shuffled CTs | `SWET-TB` | `+0.4256` | `-1.5808` | `0.1116` | `-1.1424` | `z = +17.98` | `0 / 5,000` |
| **Ctrl 1b:** 5,000 shuffled CTs | `DVP4` | `-2.6793` | `-4.1607` | `0.1549` | `-3.6052` | `z = +9.57` | `0 / 5,000` |
| **Ctrl 2:** 20 SA refits (48×25k) | `SWET-TB` | `+0.4256` | `-0.7711` | `0.0325` | `-0.6827` | `+1.1083` | `0 / 20` |
| **Ctrl 2:** 20 SA refits (48×25k) | `DVP4` | `-2.6793` | `-3.4834` | `0.0887` | `-3.3157` | `+0.6364` | `0 / 20` |

## Remaining gaps

- **38 physically scissored digits at bottom of p. 47** (`col 10` all 31 digits + `col 2` rows 25–31) — blocker: `physical`; locating an uncut second intercept (e.g. NARA M316 or Soviet outgoing file) would restore the missing tens digits of `col 10` and `col 2` tail as well as the late indicators and signature.
- **20 isolated 1921 single-digit reception/copy slips** across the 590 visible digits (plus two `дть` abbreviations on `r19–r20` and `r24`) — blocker: `illegible`; preserved verbatim in `transcription.txt` and `decryption.txt`.

## Escalation

- Checked all 85 known 1921 orders, `catalogue.json` and `targets/swet1921/indicators.tsv` for any sibling `066` wire (none located), visually audited 2× native zoom crops of all anomalous groups, and ran 5,000×2 fixed nulls + 20 full SA refits.

## 6. Credits & Licence

- **Researcher:** João Costa (`joaocpst-code`), Independent Researcher.
- **AI Assistance:** Antigravity (Gemini Neon).
- **Upstream credits:** Craig Vander Galien (`targets/swet1921` frozen dinome table, contacts, and DVP 4-gram model); Daniel Bourdeau (Catalogue `#6252`); Central Military Archives (CAW-WBH, Warsaw) for the archival intercept.
- **Licence:** CC BY 4.0 (scripts dual-licensed MIT; no archival scan images redistributed).

## Note on Cut-Column (`col 10`) Units-Digit Consistency
- Because each units digit `0–9` maps to 10 possible dinome cells in `targets/swet1921/key.tsv` and the expected cells along the scissored column (`col 10`, rows 0–30) are reconstructed from context, the 31/31 units-digit agreement is a consistency check rather than an independent cryptographic proof (the proof rests on the masked external 4-gram null controls `z = +17.49 / +17.98` and Ctrl 2 `0/20`, plus the intact internal arithmetic `9,065,000 + 7,400,000 + 1,750,000 = 18,215,000`). Note also that *тысяч* after *шестьдесят пять* (`[т][ы][ся]ч`) is almost wholly bracketed.

## Earlier publication and review (28 December 2026)

Order `066` was compared with every order in the repository and with all orders in David Oranchak's public result files of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/). None is the same. A new search on this message alone (48 random starts of 1,500,000 steps) reached the same score (+0.3107 by the review's treatment of lost figures; 9 starts of 48); on shuffled texts it reached at most -0.61.

**The place of the cut column.** The score does not tell the lost column 10 from its neighbour 11: with the two exchanged it is the same. What decides is the reading. The table has only one number for each value, so a clear word fixes the lost pair. With the lost column as the tens figure, the surviving units figure fits in 31 of 31 rows; with the columns exchanged, in 3 of 31.

Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in 2 of the 20 runs, so the z value of control 2 says little; the longer search above is the better test.
