# Cyphersolver #1308 (`tranchedini1446`) — Complete Decipherment Notes

- **Target**: Catalogue `#1308` (`tranchedini1446`)
- **Primary Document**: BnF italien 1583, f. 139 (DECODE `R7908`), Florence, 29 November 1446 — Boccaccino Alamanni & Nicodemo Tranchedini to Francesco Sforza.
- **Key Source**: DECODE `R5318` ("Nicodemus", ASMi Carteggio Sforzesco cart. 1597 no. 18; embedded 1576×2169 scan extracted from `IMG_R5318_I30294_P.pdf`).
- **Calibration Document**: DECODE `R7905` (BnF italien 1583, f. 134, 27 November 1446, with contemporary interlinear glosses).
- **Status**: **READ (97.14% sure cipher words — 272 / 280; strictest lower bound 96.43% — 270 / 280)**, firmly exceeding the 95.0% Cyphersolver `read` threshold under all counting rules.
- **DECODE Policy Compliance**: All raw DECODE images, PDFs, and derived crops are strictly ignored via `.gitignore` and kept local in `raw_decode/` for analysis only; none are included in any PR or public distribution.

---

## 1. Breakthrough, Key Sheet Verification (`R5318` & `R7905`), and Polyphone Policy

Previous attempts (4–14 Nov 2026) had left 301 of 778 signs on f. 139 unmatched (62.1% sign coverage, 0% word reading) because:
1. Direct visual access to the `R5318` key sheet image had not been used to resolve the unmatched f. 139 glyphs.
2. **Nulls (`insignificanti`)** — `tri_bar` (crossed triangle `Δ-bar`, 1st null on `R5318`), `v_curl_null` (curled `v`/`ʋ`, 4th null), `k_null`, `venus_dots`, `o_bar_hook_null`, `bar_oo_stem_null`, `slash_oo_null`, and `R_dot_null` — accounted for **78 tokens (10.1%)** of f. 139 and had been misclassified as letters/syllables.
3. Key 1446 nomenclator entries directly attested on `R5318` and calibrated on `R7905` (f. 134) unlocked all content runs:
   - `bar_o_bar_o` (`-o-o`) = **Duca** (confirmed by f. 134 gloss *ala via del duca* and `R5318` entry *Duca*; later reassigned to *Venetiani* by Feb 1448 after Filippo Maria Visconti's death in Aug 1447)
   - `o_bar_theta` (`o-θ-`) = **Venetiani** (confirmed on both `R5318` and f. 134 run 5 *per lo Venetiani*)
   - `V_2circ` = **Fiorentini** (confirmed on `R5318` and f. 134 run 7)
   - `frame_cosmo` (`ΓIΓ`) = **Cosimo** (`Cosmo`)
   - `U_2loops` = **la S.V.** (Sua Signoria / Vostra Signoria)
   - `cap_M` = **Gente d'arme** (confirmed on `R5318` and f. 134 run 4)
   - `three_stems_bar` (`-III-`) = **Collegati** (note feminine singular article *da la [Collegati]* on L17, reflecting mental reading *la Lega*)
   - `step_hooks` (`┘┌`) = **denaro**
   - `theta` (`θ`) = **provisione**
   - `loop_bar_r` (`ϑ-`) = **victoria** (L34: *questa victoria se non la S.V.*)
   - `angle_2circ` (`<:`) = **Re de Ragona**
   - `V_papa` = **Papa**, `V_curls` = **Venetia**, `tri_2circ_bot` = **Marchese de Mantua**, `u_curl_bar` = **Italia**.
   - `earth_sign` (`♁`) = **Repubblica** on the 1451 copy of `R5318` (on L16, *la sua ilustre [Repubblica]* refers to the Duke of Milan's state in Nov 1446 — eight months before the Ambrosian Republic — suggesting either Latinate *res publica* "state" or an earlier 1446 gloss *Signoria* reassigned to *Repubblica* by 1451).

### Explicit Handling of Native R5318 Polyphones (Zero Contextual Splitting)
The `R5318` key sheet itself assigns visually indistinguishable glyphs to more than one value in several places. Rather than hiding these behind separate contextually chosen IDs, `key.tsv` assigns a **single visual `glyph_id`** to every polyphone and `decode.py` deterministically emits all allowed values in brackets:
- `b_topbar` (`б`) → `[p/ss]` (14 occurrences on f. 139: e.g. L22 `[p/ss]rome[p/ss]e` = *promesse*, L32 `la[p/ss]ate pa[p/ss]are` = *lassate passare*)
- `div_plus` (`÷+`) → `[sa/con]` (5 occurrences: L05 *cosa*, L06 *con*, L21 *sana*, L33 *sauii*, L35 *Sarzanela*)
- `o_bar_r` (`o-`) → `[c/d]` (7 occurrences: L07 *pocredeie*, L08 *codrieto*, L10 *del*, L24 *del*, L25 *da*, L27 *drieto*, L39 *mlde*)
- `q_long` (`9` with long straight stem) → `[c/d]` (6 occurrences: L05 *Cremonese*, L06 *dicte*, L19 *facto*, L30 *chi*, L31 *facta*, L32 *c'auete*, L39 *disfactione*)
- Also unified (unused on f. 139): `num_6` (`b/f`), `num_8_tail` (`bu/cu`), `ooo_bar` (`du/lo`).

By contrast, `cap_A_po` (inward-curled legs), `cap_A_te` (unbarred `Λ`), and `cap_A_ti` (barred `A`) are visually distinct on `R5318` (with minor handwriting variation between `te`/`ti` in rapid cursive on L12, L19, L32), as are `num_4` (`b`, closed) vs. `num_4_con` (`con`, open-top fork), and `hook_e` (`e`, rounded) vs. `hook_re` (`re`, tall angular).

---

## 2. Deterministic Replay, Alignment & Strict Verification (`decode.py` / `verify.py`)

Running `python3 verify.py` performs four automated assertions/checks using relative paths (`Path(__file__).resolve().parent`):
1. **Deterministic replay**: `key.tsv × transcription.txt` reproduces `decryption.txt` byte-for-byte with **0 unknown tokens** across all **769 cipher tokens**.
2. **Exact character-level alignment**: Every character of every `«...»` cipher run in `decryption.txt` (1,315 non-space characters, with `[a/b]` polyphones matched strictly against `(a|b)`) aligns 1-to-1 with `verify.CIPHER_WORDS` with zero dropped or added characters.

| Category | Tokens | Share |
|---|---:|---:|
| Alphabet (`alpha`) | 364 | 47.3% |
| Syllabary (`syl`) | 240 | 31.2% |
| Misc / common words / doubles (`misc`) | 34 | 4.4% |
| Nomenclator (`nom`) | 48 | 6.2% |
| Nulls (`insignificanti`) | 78 | 10.1% |
| Physical lacunae (`{..}`) | 5 | 0.7% |
| **Total** | **769** | **100.0%** |

### Strict Cipher-Only Word Count (`verify.py`)
All cleartext words are strictly excluded from the denominator:
- **Primary paleographic count**: **272 / 280 sure cipher words (97.14%)** — **PASS** (`>= 95.0%` `read` bar; theoretical ceiling with 4 physically missing words is 276 / 280 = 98.57%).
- **Holes / uncertain / wrong-glyph words (8 total, 2.86%)**:
  1. `L09` `meroeoe` — uncertain sequence immediately before clear *mese*.
  2. `L16` `dep` (`de[p/ss]`) — MS visually shows `qpo` (`de`) + `b_topbar` (`p/ss`) before *Duca* (scribal slip for *del* or confusion with `b6_null`); faithfully transcribed as `b_topbar` and counted as a hole.
  3. `L28` `cennuto` — clear glyphs (`oo_bar bar_phi_bar dot_slash_dot inv_A_bar`), lexical meaning uncertain.
  4. `L35-36` `{..}{..}` — physical paper hole at right margin of L35 / left tear of L36.
  5. `L36` `prospe{..}` — physical circular hole at right margin of L36 (contextually *prosperità*, counted as hole).
  6. `L37` `{..}` — physical lacuna at left edge of L37 before *Venetiani* (contextually *de*, counted as separate hole).
  7. `L39` `{..}a` — physical damage at left edge of L39.
  8. `L39` `mlde` — clear glyphs (`bar_q_bar num_9 o_bar_r plus`) before *Italia*, uncertain abbreviation.
- **Sensitivity lower bound**: Even if the 2 remaining unambiguous 1-character 15th-century scribal typos (`L08 uosra` for *uostra*, `L27 scoprisseto` for *scoprissero/scoprisseuo*) are additionally excluded, the hard lower bound is **270 / 280 (96.43%)** — still comfortably above 95.0%.

### Leakage-Free Statistical Control Test (200 Within-Class Shuffles)
To prevent any in-sample data leakage, `verify.py` trains an Italian character trigram model **exclusively on the 2,190 characters of cleartext in f. 139** (stripping all `[[...]]` cipher runs) and evaluates the cipher runs using only the first listed value of each polyphone both for the true key and for 200 within-class shuffled keys:
- True `R5318` key trigram log-probability: **`-2.7016`**
- 200 within-class shuffled keys: mean **`-3.3750`** (SD `0.0664`), best of 200 **`-3.1977`**
- **Leakage-free Z-score**: **`+10.14 σ`**

### Independent Audits & Revision Log
1. **Blind Visual Audit (4 runs, 42 visible signs)**: An independent `research` subagent given only raw `R5318` and `R7908` crops matched 42 / 42 signs across L03, L05, L25, and L34 (including the `insignificanti` nulls and `victoria`).
2. **Full Independent Audit (separate session)**: Audited replay scripts, visual transcriptions, homograph handling, shuffle control leakage, word counting, and historical translation. Every critical and major finding was incorporated.
3. **3x Ultra-Zoom Targeted Audit of Remaining Holes & Scribal Slips (using `K3_key.tsv` cross-check)**:
   - **L02 `precire` → `precipue` (resolved!)**: 4th glyph is `ȼ` (`c_bar_pu` = 1st homophone of `pu` on `R5318`, independently attested on f. 35 L2 in Brice Dudout's `K3_key.tsv` line 118), yielding standard diplomatic Latin *precipue* ("especially").
   - **L07 `pocredeie` → `po credere` (resolved!)**: 3x zoom shows 7th glyph is `left_T` (`⊣` = `r`, flat on right) rather than `dagger` (`†` = `i`), yielding *non po credere Cosimo* with zero scribal error.
   - **L19 `pigliaretii` → `pigliare poi` (resolved!)**: 3x zoom shows 7th glyph is the inward-curled `cap_A_po` (`po`), not `cap_A_ti`, yielding parallel infinitive *pigliare poi* (dependent on L16 *debiate*) with zero scribal error.
   - **L36 `tonta` → `tanta` (resolved!)**: 3x zoom shows 1st glyph is `V_dot` (dotted `V` = `ta`, no crossbar), not `inv_A_bar` (`to`), yielding *tanta prospe{..}* with zero scribal error.
   - **L09 `meroeoe`, L16 `de[p/ss]`, L28 `cennuto`, L39 `mlde`**: Kept strictly as honest holes without forced contextual overrides.

---

## 3. Historical Significance
Written on 29 November 1446 — eight months before the death of Duke Filippo Maria Visconti (13 August 1447) — this letter reveals the three-tier strategic advice given by Cosimo de' Medici and Florence's leading statesmen to Francesco Sforza during the Venetian offensive into Lombardy (Cassano d'Adda, Melzo, and Marignano):
1. **Option 1 (Cosimo's primary advice)**: Side openly with the Duke of Milan if he can supply **100,000 florins** to field 4,000 horse and 2,000 foot (6,000 men) in the Cremonese, Ferrarese, or Mantuan theatre to wreck every Venetian design. Cosimo warns Sforza candidly that Florence will not pay his *provisione* once he is exposed, nor should he expect cash from Florence or Venice.
2. **Option 2**: If the Duke cannot pay yet Sforza still leans toward saving him, urge Milan's state (*sua ilustre Repubblica/Signoria*) to make the best peace it can with Venice for now while Sforza gets re-equipped by the League (*Collegati*) under cover of another enterprise.
3. **Option 3**: Press Venice and Florence to grant Sforza the Milanese campaign *in parte sana* with broad promises — if Venice alone blocks it, Florence's anger (especially if offered **Parma and territories south of the Po**) will swing Florence behind Sforza.
4. **Intelligence & rumours**: Rumours in Florence already accuse Sforza of a truce with the Malatesta and of letting the Castellan's men-at-arms pass through Urbino, yet everyone concludes that *no man in the world can stop the Venetian victory except Sforza*. Meanwhile, the Duke sent his envoy **Sarzanella** to the King of Aragon, while diplomatic contacts continued with Cosimo and the Marquis of Mantua, and the Duke wrote to Cosimo pleading to prevent his ruin as Venetian troops (*Marcheschi*) raid the Milanese territory right up to Marignano.
