# Relabel & Blind Transcription Audit — `villafranca1837` (Cat. #2422)

## 1. Blind Inter-Reader Agreement

All key-extraction and held-out pages were transcribed blindly by isolated read-only transcribers with zero access to the keyword (`VILLAVICENCIO`), plaintext, or each other's outputs:

| Passage | Readers | Resolution | Exact Line-Length Match | Token-Level Exact Agreement | Notes |
|---|---|---|---|---|---|
| `img_10` (L02–L15, training) | Blind A vs Blind B | 1× PARES (`1031×1261`) | 13 / 14 lines (L02–L14) | **306 / 315 (97.1%)** on L02–L14 | Faint diagonal pencil slashes from the 1837 Carlist decipherer cross every letter; L15 had 28 vs 29 tokens (`o o o` vs `o o` visually adjudicated as 28). |
| `img_20` (L01–L10, H1 source) | Blind A vs Blind B | 1× PARES (`1027×1258`) | **10 / 10 lines (100%)** | **211 / 214 (98.6%)** full page; **139 / 142 (97.9%)** on H1 L01–L06 | Crisp unslashed ink. The 3 ties in L01–L06 (`L04 #16 e/c`, `L05 #1 e/c`, `L06 #20 v/r`) were resolved purely visually before freezing H1; post-hoc inspection after H1 showed Reader B's `c` (`L04 #16`) and `r` (`L06 #20`) matched plaintext, alongside 5 other visual-pair slips (`r/v`, `l/b`, `g/y`, `c/e`, `g/q`, `j/y`) that kept H1 at `0.4507` (`z = 8.34`, `0/200` controls, missing `bar = 0.4894` by `0.0387`). |
| `img_11` (L01–L09, **H2 VALIDATED**) | Blind C, D, E (3 readers) | **2.5× zoomed strips** + purely visual stroke-shape guide | **9 / 9 lines (100%)** | C vs D: **227 / 228 (99.56%)**; D vs E: **228 / 228 (100.00%)**; C vs E: **227 / 228 (99.56%)** | Zero `[X]` blots, zero pencil slashes. Single disagreement (`L03 #16 l vs b`) left mechanically as `?` in frozen `holdout_v2.txt` (post-hoc: Reader C's `l` gives `imposibilidad`). Passed `measure.py` at **`0.4956` vs `0.1798` best control (`margin = +0.3158`, `z = 11.05`, `0/200` controls, `VALIDATED`)**. |

## 2. Zero Context-Inferred Key Entries

`key.tsv` and `verification/key_v1.tsv` contain **324 deterministic entries** (`12 phases × 27 alphabet symbols`), generated mechanically from:
- Villafranca's explicit 27-letter alphabet written on `img_07` (`a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z`; no `ch`, no `w`; `ll` and `ñ` are single symbols), and
- The single 12-symbol keyword **`VILLAVICENCIO`** (`v, i, ll, a, v, i, c, e, n, c, i, o`),
- Under textbook Pythagorean Vigenère `C = (P + K) mod 27`, `P = (C - K) mod 27`.

There are **0** ad-hoc, homophonic, or context-inferred key entries.

## 3. Scribal Glitches vs Paleographic Ambiguities

Because the Marqués de Villafranca hand-enciphered an 11-page dispatch (~3,500 letters) using a paper 27×27 Pythagorean square, his ciphertext exhibits two transparent, well-bounded classes of noise:
1. **Single-letter table-lookup / draft-reading slips (~5–7% of letters):** e.g. `u`/`n` confusion in his own Spanish draft (`qne` for `que`, `ponqne` for `porque`), adjacent-row/column slips (`marchaq` for `marchar`, `encaqgaba` for `encargaba`, `fcupaciones` for `ocupaciones`, `consideoo` for `considero`, `regulaz` for `regular`), and omitted tilde (`ano` for `año`). Period 19th-century Spanish orthography (`canpo`, `egercito`, `ynstrucion`, `villete`, `estubiese`, `homvre`, `recibiere`) is enciphered faithfully.
2. **Phase slips around ink cross-outs (`[X]`):**
   - `img_11` (all 15 lines, 379 tokens): **0 phase slips**.
   - `img_19` L14–L15 + `img_20` L01–L10 (all 12 lines, 260 tokens): **0 phase slips** (the single `[X]` blot at `img_20 L07 #12` advances the key by `+1`).
   - `img_10` (14 cipher lines, 340 tokens, 6 `[X]` blots): 4 documented scribal phase adjustments (at `L06 #13` dropped `c` of `contestación`; `L08 #13` `-1` slip after `desembarcar` + un-advanced `s` before `e n`; `L11 #3` un-advanced `[X]` and dropped `e` of `hacerlo`).

Every single word affected by a scribal glitch or `[X]` blot is explicitly tagged `W_typo` (70/222 words) rather than `W` (150/222 words), and the two genuinely garbled multi-blot spans (`[X]eoa[X]o` on `img_10 L10` and `sipofrh` across `img_19 L14–L15`) are tagged `HOLE` (2/222 words).

## 4. Round 33 Second-Pass Visual Verification Against 2×/2.5× PARES Scans

All 70 `W_typo` words were re-examined directly against the zoomed PARES scans (`img_10`, `img_11`, `img_19`, `img_20`). Unlike `alcudia1837` (joined cursive handwriting, where 49 of 62 initial `W_typo` words were pass-1 cursive slips), Villafranca's cipher consists of **isolated dotted single letters**, so our blind multi-reader pass was already ~99.2% faithful to the ink:

- **9 individual visual glyph slips (8 words)** were confirmed on the ink and corrected below (`mi`, `el` ×2, `capital`, `días`, `ministro`, `entregar`, `Emperador`).

- **1 word (`w093`, `smy`)** is valid 1837 Spanish as written: **`S.M.Y.`** (*Su Magestad Ymperial*, Czar Nicholas I, matching Villafranca's `y`-for-`i` spelling in `ynstrución`).

- **The remaining 61 `W_typo` words** are **photographically confirmed genuine scribal lookup/encoding slips by Villafranca himself** (e.g., capital `D.` literally written on `img_10` L02 #1; `qne` for `que` encoded 3× via three visually unrelated ciphertext letters `o`, `b`, `k`; untilded `n.` instead of `ñ.` in `marchaq`/`encaqgaba`; single `l.` instead of `ll.` in `deseñ`/`comñ`; and 7 ink-blotted `[X]` corrections). None of these 61 scribal errors are altered in `transcription.txt`.

Strict pure `W` rises honestly from `150/222 (67.6%)` to **159/222 (71.6%)** (`P1: 113/161 = 70.2%`, `P2: 46/61 = 75.4%`).

| Segment | Pos | Old -> New | Visual check on zoomed PARES scan |
|---|---:|---|---|
| `p10_L06a` | 12 | `h` -> `k` | img_10 L06 #12: looped k matching L06 #14 k, not arched h (mi) |
| `p10_L10` | 21 | `v` -> `r` | img_10 L10 #21: hooked r matching L11 #2 r, not v (el) |
| `p10_L12` | 8 | `v` -> `r` | img_10 L12 #8: hooked r, not v (el) |
| `p10_L15` | 10 | `q` -> `g` | img_10 L15 #10: looped-tail g, not straight q (capital) |
| `p10_L15` | 22 | `v` -> `r` | img_10 L15 #22: hooked r, not v (dias) |
| `p10_L15` | 23 | `c` -> `e` | img_10 L15 #23: looped e, not open c (dias) |
| `p11_L10` | 15 | `j` -> `i` | img_11 L10 #15: short smudged i without descender tail of j #6 (ministro) |
| `p11_L11` | 14 | `q` -> `g` | img_11 L11 #14: looped-tail g identical to #13 g (entregar) |
| `p11_L14` | 10 | `v` -> `r` | img_11 L14 #10: round-hooked r, not sharp V-bottom v (emperador) |
