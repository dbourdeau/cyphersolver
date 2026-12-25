# Independent blind verification — `birago1571` (22 Dec 2026)

- **Target:** `birago1571` — Lodovico Birago to Duke of Nevers, 5 April 1571
- **Manuscript / archive credit:** Bibliothèque nationale de France, Département des manuscrits, Français 3252, ff. 36r–37r (Gallica `ark:/12148/btv1b9060232m`)
- **Scanned images used:**
  - f. 36r (canvas `f37`): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9060232m/f37/full/max/0/default.jpg`
  - ff. 36v–37r (canvas `f38`): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9060232m/f38/full/max/0/default.jpg`
  - Gallica viewer: `https://gallica.bnf.fr/ark:/12148/btv1b9060232m/f37.item`
  - Note: BnF OpenAPI IIIF v3 reports native dimensions `8592 × 5840` px (`info.json`), while anonymous `/max/` responses are returned at 50% scale (`4296 × 2920` px), which was sufficient to inspect all cipher glyphs and faint interlinear letters clearly after cropping 2×/3× strips.
- **Verifier:** Jakub Frąckiewicz (`kubafracek`)
- **AI disclosure:** AI-assisted verification performed with `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check.
- **Blind-order caveat:** The blind order rests on our own record, since the LF SHA-256 digest of `blind_transcription.txt` is first published together with this verification result in the same PR.

## Blind artifact

- File: `blind_transcription.txt` (protected by `.gitattributes`: `blind_transcription.txt -text`)
- Scope: all 6 cipher passages across ff. 36r–37r (28 cipher lines total: `f36r.1` 4 lines, `f36r.2` 10 lines, `f36v.1` 6 lines, `f36v.2` 4 lines, `f36v.3` 2 lines, `f37r.1` 2 lines)
- Encoding: UTF-8, strict Unix LF (`\n`), 3,810 bytes, 0 CRLF
- LF SHA-256: `c161a54ff7320ad1491887831ec13abc257ebcc41293d0d50aa8ac97d0243149`
- Verified unchanged by: `compare_blind_kubafracek.py` (stdlib-only Python)

## Method and repository baseline

`targets/birago1571` holds George Lasry's extracted PDF report (`lasry/report/readable.md`, `lasry/report/images/key_1.png`, `key_2.png`, and `leaf_1.png`–`leaf_6.png`), with no machine-readable cipher transcription or JSON key file. Accordingly, `compare_blind_kubafracek.py`:

1. Verifies the exact LF SHA-256 of the frozen `blind_transcription.txt`.
2. Maps our blind glyph tokens through George Lasry's reconstructed key table (`lasry/report/images/key_2.png`), printing the full frequency-ordered symbol crosswalk.
3. Replays the key table line by line on `blind_transcription.txt` and aligns the decoded strings per folio against the bold deciphered spans extracted from `lasry/report/readable.md`.

## Summary of script-verified results

| Metric | Blind verification | Lasry report | Delta |
|---|---:|---:|---:|
| Cipher lines transcribed | 28 | — | — |
| Total cipher tokens | 932 | 923 | +9 |
| Unique base symbols | 59 | 60 | −1 |
| Tokens mapped via `key_2.png` | 908 / 932 (97.4%) | 805 / 923 (87.2%) | — |
| Blind `?`-marked doubts | 17 | — | — |

Strict single-value `key_2.png` replay alignment against bold spans in `lasry/report/readable.md`:

| Folio | Exact aligned chars | Reference len | Match rate | Hypothesis len | Non-equal spans |
|---|---:|---:|---:|---:|---:|
| `f36r` | 436 | 494 | 88.3% | 508 | 62 |
| `f36v` | 243 | 268 | 90.7% | 323 | 38 |
| `f37r` | 29 | 35 | 82.9% | 57 | 8 |
| **Total** | **708** | **797** | **88.8%** | **888** | **108** |

*(The higher mapped-token share 97.4% vs 87.2% reflects that `key_2.png` assigns single-letter values to several polyphone base shapes counted as identified when mapped strictly by primary value here, while rare glyphs absent from `key_2.png` — `ng` 10×, `mg` 1×, `7` 3×, `s` 4×, `o` 3×, `s_arc` 1×, `y` 1×, `my` 1× — account for 24 tokens.)*

## Visual polyphone / homophone observations

Nearly all single-character substitutions between the strict single-value `key_2.png` replay and `readable.md` stem from visually close or identical strokes reused for two plaintext values in Birago's cipher:

| Blind token | Primary `key_2.png` value | Secondary value in ink | Example from manuscript |
|---|---|---|---|
| `≠` | `o` (`o` row 3) | `t` | `f36r.2.1` (*domandatone*), `f36r.2.3` (*altr*), `f36r.2.7` (*riferto*) |
| `θ=` | `r` (double-barred) | `f` (single-barred `θ-`) | `f36r.2.2` (*si faceua* — clearly single bar across `θ` and `8`) |
| `b` | `s` (`s` row 1) | `l` (`l` row 4) / `m` | `f37r.1.2` (*consilio*, *belagarda*), `f36r.2.1` (*domandatone*) |
| `Bbar` | `t` (`t` row 3) | `r` | `f36r.1.2` (*certo*), `f36r.2.4` (*reuscir*), `f37r.1.2` (*belagarda*) |
| `x` | `l` (`l` row 1) | `b` (`b` row 3) | `f36r.2.4` (*ben*), `f37r.1.2` (*belagarda*) |
| `8` | `et` (word sign) | `a` | `f37r.1.1` (*sia* / *et*) |

## Adjudication of key mismatches, gaps, and notable passages

Zoomed 3× raw-ink crops (no overlay) were generated from `f37` and `f38` outside git (`tmp/verify_birago1571/adj/`) to adjudicate every discrepancy and `?` doubt:

| Location | Blind reading | Repo (`readable.md` / `key_2.png`) | Adjudication |
|---|---|---|---|
| `f36r.1.1` tok #1–3 | `f 6bar ų?` | omitted (nulls) | **Confirmed null cluster.** Matches `f` + `6y` nulls in `key_1.png` (Ceppo–Nevers key from BnF fr. 4702/3251). |
| `f36r.1.2` tok #13–14 | `i? s` | `i` | **Blind slip.** Visually resembles `i`+`s` next to `u`, but represents a single script-`M` or `is` glyph (see `key_1.png` `i` row 3 `is`). |
| `f36r.1.2` tok #47 | `Bbar?` | `r` | **Confirmed `r`.** Clear barred `B`/`3` shape. |
| `f36r.1.3` tok #34 | `+.?` | `<null>` | **Confirmed null.** Matches dotted plus null in `key_2.png`. |
| `f36r.1.4` tok #23 | `mg?` | `?` | **Genuine gap (unidentified sign).** Clear `m`+`y` ligature absent from `key_2.png`; `readable.md` leaves `?`. |
| `f36r.2.2` tok #15–16 | `i s` | `i` | **Blind slip.** Raw 3× ink crop (`a06_f36r22_bis.png`) shows script `M` (`i`), followed by **single-bar** `θ-` (`f` in *si faceua*). |
| `f36r.2.4` tok #21–28 | `8 x 3 s_arc? c_rev θ= m 2.` | `et ben pres` (underlined) | **Confirmed underline.** Ink clearly carries a horizontal underline from plain `8` through `m 2.`. |
| `f36r.2.4` tok #38 | `o'?` | `c` (*reus[c]ir*) | **Confirmed `c`.** Same upward-horned `o'` shape used elsewhere for `c`. |
| `f36r.2.7` tok #25 | `8` (`et`) | `?` (*il ? hauendomi*) | **Genuine discrepancy / note for maintainers.** Clear plain `8` sits directly between *il* and *hauendomi*. |
| `f36r.2.7` tok #40 | `≠?` | `t` (*riferto*) | **Confirmed `t`.** Slashed equals with slight right tail; faint interlinear letter above reads `t`. |
| `f36r.2.9` tok #35 | `z?` | `s` (*E.sa*) | **Blind slip.** Raw 3× crop (`a13_f36r29_end.png`) shows flat-foot `2.` (`s`); the mark above is a superscript `a` from the interlinear hand. |
| `f36r.2.10` end | `guiuacesa` + `◇` | stops at `non se?` | **Genuine gap / extra cipher text.** Nine readable cipher tokens follow *non se* before the closing diamond mark `◇` (`a14_f36r210_end.png`). |
| `f36v.1.6` full | `i ng 2 7 f 3 ≠ ρ 4 7 6bar ng o' β Q + % ∀ ω ρ 6bar ng` | `et ? come noi ?` | **Partial gap.** Digits `2 7`, `4 7`, and repeated `ng` ligature are absent from `key_2.png`; `readable.md` already has `come noi` (`o' β Q + % ∀ ω`) and marks the rest `?`. |
| `f36v.3.1` tok #2 | `y?` | `?` | **Genuine gap / rare glyph.** Clear isolated `y`-loop following null `ρ` (`a16_f36v31_start.png`). |
| `f36v.3.2` strike-through | `f ρ my? +? 7 4 ng? 8bar x c. cj ≠` | `alaso?` | **Manuscript strike-through confirmed.** A horizontal deletion line runs across `f ρ my +` and across `ng` after digits `7 4` (`a17_f36v32_str.png`). Final `x c. cj ≠` reads `baso`/`laso` depending on `x` (`b` vs `l`). |
| `f37r.1.1` tok #1–16 | `secosnuireuscise` | `?` (before *et di subito sarebe*) | **Genuine gap / extra cipher text.** 16 clear cipher tokens precede *et di subito sarebe* and decode smoothly with `key_2.png`. |
| `f37r.1.1` tok #17 | `8` (plain) | `et` / `a` | **Ambiguous / polyphone.** Plain `8` with no crossbar between `3` and `=`; context matches *et di subito*. |
| `f37r.1.2` full | `consisiodilesagatda` | `consilio di belagarda` | **Confirmed.** Every single glyph matches the faint interlinear plaintext directly above (`a19_f37r12_full.png`), confirming `b` = both `s` and `l`, `x` = `b`, `Bbar` = `r`, `ų` = `g`, and `λ` = `a`. |

## Transcription doubts

- All 17 `?`-marked tokens in the frozen `blind_transcription.txt` are preserved unchanged and enumerated by `compare_blind_kubafracek.py`.
- Three marks (`f36r.1.2` #13, `f36r.2.2` #15–16, `f36r.2.9` #35) were blind slips resolved directly on 3× raw-ink crops.
- **Right gutter of f. 36v (`f36v.1.1–5`, `f36v.2.1–3`):** Several final characters sit close to the binding shadow. Dedicated right-margin crops confirmed all line-ending glyphs are visible up to `f36v.1.1` (`ų`), `f36v.1.2` (`≠`), `f36v.1.3` (`z`), `f36v.1.4` (`=`, possible tiny curl at gutter), `f36v.1.5` (`♀`), and `f36v.2.3` (`φ`, possible partial stroke at edge).
- **Single-bar vs double-bar `θ`:** Distinguishing single-bar `θ-` (`f`) from double-bar `θ=` (`r`) depends on ink stroke spacing and is occasionally subtle at 50% OpenAPI resolution; flagged here as an aid for any future machine-readable transcription.
- **No human palaeographer check:** All readings and adjudications are AI-assisted (`Gemini Helium High`).
