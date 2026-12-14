# Relabel & Blind Cross-Reader Checks (`medici1460_2353`, ASF MAP CXIX 126)

## 1. Independent Blind Pass 1 Cross-Reader Check (`L12–L19`)

Two isolated blind AI readers (`blind_pass1_reader_a_L12_L19.txt` and `blind_pass1_reader_b_L12_L19.txt`) independently transcribed lines `L12–L19` (`259–260` tokens, 37% of the leaf) from 5× autocontrasted line strips using ONLY neutral visual reference strips (`L02, L04, L05, L07, L08`) with neutral shape labels — **no plaintext, no key, and no language hint**.

- **Raw Blind Reader A vs. Blind Reader B agreement:** **`238 / 260` (`91.5%`)** exact token matches (Line `L14` matched `34/35` between both blind readers, with the sole difference being `pi` vs `pio`, both homophones for `p`).
- **Pre-registered holdout validation (`verification/RESULT_v1.json`, DigiCert RFC 3161):** Applying the 47-entry strict key (all 47 entries attested in `L01–L11`, 0 context-inferred) directly to **untouched Blind Reader A (`L12–L19`, 259 groups)** achieved **`lex = 0.7529`** vs. 200 shuffled controls (best `0.3440`, mean `0.1575 ± 0.0562`, **`z = +10.59`**, `0/200` at or above, `bar = 0.594`, **`VALIDATED`**).
- **Untouched Blind Reader B (`L12–L19`)** likewise decoded directly to readable Renaissance Italian (`lex = 0.7315` simulated on the same lexicon).

### Key Ink Features Independently Confirmed by Both Blind Readers
- `L12#04`: Both readers transcribed `ce` (`l`) in `ox h ob ce pb` (`et colo`), confirming that `colo` (for *como*) is a genuine manuscript slip in the ink.
- `L15#10`: Both readers transcribed hapax `hbar` in `[hbar]odo`.
- `L15#20–28`: Both readers transcribed `bb ob qd 4o d pb pi sig hb` (*io diro pur*) identically, including lollipop `qd` (`d`) and dotted `hb` (`r`).
- `L15#30`: Both readers transcribed `phi` (`u`) in `zo phi 7 v` (`quusta`), confirming that `quusta` (for *questa*) is a genuine manuscript slip in the ink.
- `L16#10–14`: Both readers transcribed `Eu ac pl pb pl` (*[Eu] [null] non*) identically.
- `L17#32`: Both readers transcribed `pl o qb`/`q3` at `che [noo] hauere` (marked `W_typo` in `reading_words.tsv` regardless of `ob pb` vs `o qb`).
- `L19#10–11`: Both readers transcribed `sic X` identically at the closing end of the letter.

---

## 2. Visual 6×/9× Ink Verification & Relabel Log (Pass 1 → Consensus `transcription.txt`)

Every glyph class split and visual correction below was checked on 6× and 9× autocontrast crops (`L01–L19`) purely by physical stroke morphology:

### Systematic Visual Class Splits Verified in Ink
1. **`qd` (round lollipop circle on short stem = `d`) vs. `q` (slanted left loop + long descender = `e`):** Verified side-by-side at 9× zoom on adjacent pairs (`L01#20–21` *dessideraria*, `L11#03–04` *ad effetto*, `L12#34` vs `L12#37` *lungheza del*, `L15#22` *diro*, `L16#15` *deueria*, `L17#24` *seruidore*, `L01#10` *d[G]sse*). Blind Reader A independently distinguished `qd` from `q` at `L12#37`, `L15#22`, `L16#15`, and `L17#24`.
2. **`lam` (open-left angled lambda stroke = `f`) vs. `d` (closed round loop = `r`):** Verified at 6×/9× zoom at `L07#24` (*faciate*), `L08#27` (*fare*, 2 tokens before closed `d`=`r`), `L09#19` (*fatigli*), `L18#24` (*farite*).
3. **`an` (arched `n`-top = `tt`) vs. `a9` (downward `9`-tail = `ss`):** Verified at 6×/9× zoom at `L07#21` (*fatto*), `L09#29` (*tutto*), `L11#07` (*e[F]etto*) vs. `L01#12,22`, `L02#27`, `L05#05`, `L06#16`, `L10#18,27`, `L13#30`.
4. **`al` (flat oval with horizontal right tail = `n`) vs. `a` (tall hooded cursive `a` = `z`):** Verified at 9× zoom at `L04#28` (*non*) and `L13#09` (*non*; blind readers read flat `o` here due to faint right tail) vs. `L08#10` (*magnificenza*), `L12#35` (*lungheza*, faint hooded curve), and `L14#34` (*spezate*).
5. **`Eu` (rounded uncial `Є`, 2×) vs. `E` (angular capital `E`, 2×):** Verified at 9× zoom (`L01#38` and `L16#10` are rounded uncial `Є`; `L11#28` and `L11#33` are flat-spined angular `E`). Both are excluded from `key.tsv`.
6. **`bb` (closed `b` with curved apostrophe prime = `i`) vs. `hb` (open `h` with dot on top = `r`) vs. `h` (undotted `h` = `c`) vs. `b` (plain closed `b` = `c`):** Verified at 6×/9× zoom at `L01#23` (`bb`), `L01#35` (`hb`), `L02#08` (`bb`), `L02#12` (`hb`), `L03#09` (`hb`), `L04#05` (`hb`), `L07#03` (`bb`), `L08#16` (`bb`), `L08#21` (`hb`), `L15#20` (`bb`), `L15#28` (`hb`), `L16#33` (`h`), `L18#27` (`bb`).

### Individual Position Checks
- `L01#39–40` & `L19#10–11`: Single cursive ligature `sic` (merged from two-token draft `h c`), matching identically in both lines.
- `L02#32`: Bare `4` (without `o`, hapax, excluded from `key.tsv`).
- `L05#18`: Plain `p` without lower crossbar (`h` in *che*, distinct from crossed `pb`=`o`).
- `L06#07`: Double-crossed `H` (distinct from top-barred `pi`=`p`, hapax, excluded from `key.tsv`).
- `L10#32`: Faded `pio` (`p` in *per mandarla*, initially misread as `rt`).
- `L11#05`: Tall capital `F` (distinct from small `fe`=`a`, hapax, excluded from `key.tsv`).
- `L14#29`: `q3` (`e` in *tagliate*, confirmed by both blind readers).
- `L15#34`: Faded right-margin `9` (`p` of *parola*, recovered under local percentile contrast enhancement; both blind readers flagged `[?]` at the faded right edge).
- `L16#11`: Flat double-cup `ac` (null after `Eu`, independently confirmed by both blind readers).
- `L16#23`: `rt` (`⊢`, `a` of *hauere*; **both blind readers read `+`/`pl`**). Re-checked at high zoom on `L16.png` (11 Dec 2026): the glyph has a long right bar like `rt` (`⊢`) plus a short faint left nub/bleed (shorter than canonical symmetric `+`/`pl` in `L16#12,14,30`), making it genuinely ambiguous; flagged transparently as an open transcription doubt overriding both blind readers (counting it as a hole would reduce strict `W` by 1 word).
- `L17#22`: `phi` (`u` in *seruidore*; **both blind readers read `q3`**). Re-checked at high zoom on `L17.png` (11 Dec 2026): the glyph is a narrow oval bisected by a diagonal stroke (`ϕ`) lacking the double right-hand curls of `q3` (`L17#20,27`), matching `phi` (`L16#17,24`, `L17#36`), though dark right-side ink makes it confusable; flagged transparently as an open transcription doubt overriding both blind readers (counting both `L16#23` and `L17#22` conservatively as holes yields `138 / 161 = 85.7%` strict `W` pending a second reader at the ASF image).
- `L03#05–06` (`rt o` → `[ab]` before `seruidore`, where `L17` has `ox` = `et`): Re-checked on `L03.png` (11 Dec 2026): the ink clearly shows two separate glyphs — a vertical stem with right crossbar (`⊢`, with a tiny left tick) followed by a distinct small plain circle (`o`), **not** the single crossed circle `ox` (`et`, cf. `L03#17`). Preserved verbatim as `rt o` (`HOLE` `[ab]`).
- `L17#36`: `phi` (`u` in *hauere*, independently confirmed by both blind readers).
- `L18#30–34`: Heavily faded right margin of `L18` enhanced via local percentile stretch (`ac rt phi 4o` -> *auisatimene*; Blind Reader A independently saw `[?] rt rt q 4o` and flagged the faded region).

### Preserved Manuscript Slips (NOT Relabeled)
All 7 manuscript slips are preserved verbatim in `transcription.txt` and classified as `W_typo` in `reading_words.tsv`:
- `L03#32` `qb` → `eosa` (*cosa*, 15th-c cursive `c`/`e` clerk confusion)
- `L04#34` blotted `q` → `conoseco` (*conosco*, extra `e` visibly blotted in the ink)
- `L06#14` `qb` → `faeesse` (*facesse*, same `c`/`e` confusion)
- `L12#04` `ce` → `colo` (*como*, confirmed by both blind readers)
- `L15#30` `phi` → `quusta` (*questa*, confirmed by both blind readers)
- `L17#33` `pb` → `noo` (*non*, pleonastic comparative *non*)
- `L18#18` `4o` → `i` (*in*, omitted nasal before *quanto*)
