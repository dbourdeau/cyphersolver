# Vincenzo Badalocchio / Tommaso Bozio to the Duke of Nevers, 20 February 1593 (catalogue 3995)

**Status:** `not read` (`not solved`). Full 11-line visual transcription (rechecked 2026-12-22), structural analysis, test of Pangoleen's rebuilt 1592–93 Badalocchio and 1 May 1593 Nevers keys, BnF fr. 3995 key-book check, and equal-budget matched shuffled controls across four languages.

## Archival source & credits

- **Repository:** Bibliothèque nationale de France (BnF), Département des manuscrits, **MS Français 4687**, no. 41, **f. 89r** (two Gallica exposures: [`ark:/12148/btv1b90075058/f97.item`](https://gallica.bnf.fr/ark:/12148/btv1b90075058/f97.item) and crisper second exposure [`f98.item`](https://gallica.bnf.fr/ark:/12148/btv1b90075058/f98.item)).
- **Document:** Draft/copy in Italian transmitted by Tommaso Bozio (dated 20 February 1593; covering note on f. 88v, `f96.item`) from Vincenzo Badalocchio to Ludovico Gonzaga, Duke of Nevers.
- **Lead:** Listed in **Brice Dudout's** leads (`dudout`, `research/dudout_leads_2026-11-25b/`, 25 November 2026).
- **License / notice:** Public-domain manuscript digitized on BnF Gallica (non-commercial reuse per Gallica conditions; no scans committed to this repository).

## Earlier work & literature

- **Gennaro Cassiani (2014):** *«Il nostro re, e sua christianissima maestà». Novità su Tommaso Bozio dinanzi all'istanza di riconciliazione di Enrico IV*, *Rivista di storia della Chiesa in Italia* 68, no. 2 (2014), pp. 387–409 (specifically pp. 393–395 and note 40; p. 410 English abstract; [author page on Academia.edu](https://www.academia.edu/22477188/)). Identifies the Badalocchio draft copied by Bozio and enclosed with his letter of 20 February 1593 (noting `f. 89r` and `f. 89r bis`), with no decipherment.
- **Pangoleen (Paolo Rosson, `rosson`):**
  - [*Vincenzo Badalocchio to the Duke of Nevers, Rome, December 1592 to February 1593: three cipher letters read*](https://pangoleen.github.io/cipher-readings/badalocchio-1593.html) — readings of three earlier Badalocchio letters in BnF MS fr. 4700 (`f. 85r`, `f. 65r`, `f. 80r`) with a rebuilt continuous-figure key (`0` null, `3/5/6/7` single vowels, `4x/8x/9x` letter pairs, `1xy` Table 1 words, `2xy` Table 2 words). Also reports a full-text check of Cassiani's 2014 and 2016 articles confirming no printed decipherment of `fr. 4687 f. 89r`.
  - [*The Duke of Nevers to Tommaso Bozio, 1 May 1593*](https://pangoleen.github.io/cipher-readings/nevers-1593.html) — section *Open work* records `fr. 4687 f. 89r` as unread and notes unsuccessful checks of both the older Badalocchio key and the 1 May reply key.
- **Satoshi Tomokiyo (`tomokiyo`):** Cryptiana catalogue of the Duke of Nevers's cipher keys in BnF MS fr. 3995 (*"Catalogue of Ciphers (Mainly Related to Duke of Nevers) in BnF fr.3995"*), including key no. 56 (`ff. 100v–101r`). No reading of `fr. 4687 f. 89r` is listed on Cryptiana.

## Correction to earlier catalogue description

Pangoleen's *Open work* note described `f. 89r` as using digits `0–7` only. High-resolution inspection of both `f97` and `f98` shows the full decimal range **`0–9`**:
- `8` is written as a double-loop `oo` / horizontal figure-8 (transcribed `w`), distinct from single `0`.
- `9` is written with a `g`-shaped loop and descender (`9`).
- A tall long-`s` (`S`) is consistently distinct from lowercase/small `5`.

The full cipher comprises **11 lines/passages** (`L01–L07`, `L09`, `L11a`, `L11b`, `L12`) totaling **453 active visual sign tokens** over **67 distinct raw base+diacritic tokens** (plus one struck-out mark `[DEL]` on `L02`), framed by clear Italian prose (`parlato se non ...`, `manco ...`, `perche hà ritrovato ...`, `... il che hà caro ch'ella`).

### 2026-12-22 line-by-line visual recheck

All 11 lines were rechecked on zoomed PNG crops from Gallica `f98` (with `f97` cross-checks on `L01`, `L09`, and `L11a`):
- **`L04`:** shifted superscript `^2` one glyph right (`4^2 4` → `4 4^2`, directly over the third `4` in `2 4 4 4^2 4 3`).
- **`L09`:** `B 2 6 3 0` → `B 2 6 3 w` (double-loop `oo` / `8`, not `0`); `3 6 w` → `3 6 w^c` (caret visible on `w`, overlapping the descender from line 8); `D 1 7` → `D 1 sq` (open square, not `7`).
- **`L11b`:** opening `L` → `Lo` (`L` with upper circle); `4 9` → `4 9^5` (raised `5` over `9`); final `4 3` → `4 3^3` (raised `3` over `3`).
- **`L01–L03`, `L05–L07`, `L11a`, `L12`:** confirmed against zoomed crops; visual doubts recorded below.

## Structural findings (reproduced by `analyze_and_control.py`)

1. **Caret (`^c`) shows a strong positional and parity pattern (not a proof that it is a null):**
   - Every caret (`^c`) sits on an **even digit** (`{0, 2, 4, 6, w=8}`): **33 / 33** (exact binomial $p = 1.16 \times 10^{-10}$).
   - **32 / 33** carets appear at **even digit-run positions** before a two-digit pair (exact binomial $p = 3.96 \times 10^{-9}$; sole exception: `L01` `2^c` at `run_idx = 3`).
   - This is a **strong pattern**, not a proof that `^c` is a null mark. In the 2,000-shuffle repeat test below, removing `^c` raises `bigram_pairs` ($z = +3.21$ vs. $+2.77$) and `4gram_pairs` ($z = +14.87$ vs. $+12.87$), but **does not raise trigram repeats** (`trigram_pairs` **$z = +6.69$** without `^c` vs. **$z = +6.94$** with `^c`).
2. **Strict two-digit pairing (`12..55`):**
   - After dropping `^c` tokens, digit runs group into 163 two-digit pairs in `12..55` (`MI(d1, d2) = 0.4536 bits`; parsed `NO_C` stream: 256 tokens across 69 distinct types).
3. **Capital-prefixed followers (including `B -> 25..32`):**
   - All capital-prefix follower pairs are printed by `analyze_and_control.py` (`A, B, C, D, G, Lo, M, R, S`). For `B`, **9 / 10** followers fall in `25..32` (`[15, 31, 25, 28, 32, 26, 26, 32, 29, 30]`), compared to a background rate of `36 / 163 = 0.221` in `NO_C` `12..55` pairs (exact binomial upper-tail $p = 0.00001$, uncorrected; the `25..32` window was chosen post hoc).
4. **Repeat statistics (2,000 shuffles, `NO_C` vs. `WITH_C`):**
   - `NO_C` (caret removed): `bigram_pairs` obs 27 vs. 14.269 ± 3.972 ($z = +3.21, p = 0.00600$); `trigram_pairs` obs 4 vs. 0.282 ± 0.555 ($z = +6.69, p = 0.00150$); `4gram_pairs` obs 1 vs. 0.004 ± 0.067 ($z = +14.87, p = 0.00450$).
   - `WITH_C` (caret retained): `bigram_pairs` obs 26 vs. 14.875 ± 4.020 ($z = +2.77, p = 0.00900$); `trigram_pairs` obs 4 vs. 0.265 ± 0.538 ($z = +6.94, p = 0.00000$); `4gram_pairs` obs 1 vs. 0.006 ± 0.077 ($z = +12.87, p = 0.00600$).

## Test of Pangoleen's rebuilt keys (`test_pangoleen_key.py`)

Both Pangoleen keys from BnF MS fr. 4700 were tested directly against our rechecked `f. 89r` digit stream (379 active digit tokens: `0:22, 1:46, 2:80, 3:57, 4:64, 5:36, 6:26, 7:12, 8:19, 9:17`):
- **Structural mismatch:** Digits `8` and `9` make up only **9.5%** of `f. 89r` digits (`8=19, 9=17`), whereas Pangoleen's rebuilt 1592–93 Badalocchio key assigns 14 of 21 letter pairs to `8x`/`9x` and defines no `1x`/`2x` letter pairs or `5x` pairs.
- **Badalocchio 1592–93 key (`fr. 4700 ff. 85r, 65r, 80r`, with Table 1 and Table 2 word codes):** Tested across four stream interpretations with 200 shuffled-digit controls each; Italian bigram scores all sit inside chance and produce no coherent Italian:
  - `RAW_ALL`: 65.4% known groups (vs. 59.9% ± 2.2%, $z = +2.52$), IT bigram score `+0.907` vs. `+0.844 ± 0.132` ($z = +0.47$).
  - `NO_C`: 64.1% known (vs. 59.9% ± 2.3%, $z = +1.82$), IT bigram score `+0.946` vs. `+0.845 ± 0.137` ($z = +0.74$).
  - `NO_C_S5` (`S` read as `5`): 68.1% known (vs. 65.1% ± 2.3%, $z = +1.27$), IT bigram score `+0.982` vs. `+0.859 ± 0.116` ($z = +1.06$).
  - `NO_C_CONT` (continuous digits): 66.5% known (vs. 65.6% ± 2.5%, $z = +0.34$), IT bigram score `+0.873` vs. `+0.876 ± 0.124` ($z = -0.02$). Sample: `.a[124]a.ei[216][235][252]ca[191][92]m[131]i[28]`.
- **Nevers 1 May 1593 minute key (`fr. 4700 f. 72r`, no word tables):** `NEVERS_1593_NO_C` yields 45.0% known (vs. 43.4% ± 1.3%, $z = +1.22$) and IT bigram score `-0.012` vs. `-0.101 ± 0.197` ($z = +0.45$).

## External key-book search (BnF MS Français 3995)

The digitized Duke of Nevers cipher-key compilation **BnF MS Français 3995** ([`ark:/12148/btv1b525085665`](https://gallica.bnf.fr/ark:/12148/btv1b525085665)) was inspected for a matching key:
- **Key no. 56** (`ff. 100v–101r`, endorsed *"1592 Genaro / Zifra di Bad."*) is Vincenzo Badalocchio's January 1592 cipher with Nevers (listed by Tomokiyo without reading its endorsement; linked to Badalocchio by Pangoleen). Its nulls carry a **division sign placed over both odd and even numbers**, and its **word codes are a number followed by a symbol**. It **does not support** the caret (`^c`) parity/position rule or the capital-letter prefix codes seen on `f. 89r`.
- Neither **no. 56** nor nearby Nevers keys (**nos. 57, 62, 63, 64, 73, 74, 76**) match the token inventory and frequency profile of `f. 89r`.

## Cryptanalytic attempts & equal-budget matched controls

Because the parsed `NO_C` stream has only **256 tokens across 69 distinct types** (far below the unicity distance of an unknown homophonic + capital-prefix nomenclator with superscript modifiers), ciphertext-only simulated annealing was run in `analyze_and_control.py` against 5 equal-budget matched shuffled controls per language:
- **Italian:** real `1.4596` vs. controls `[1.3766, 1.3478, 1.5942, 1.468, 1.4657]` (mean `1.4504 ± 0.0863`, $z = +0.11$).
- **Latin:** real `1.5712` vs. controls `[1.5066, 1.5661, 1.5365, 1.5322, 1.529]` (mean `1.5341 ± 0.0191`, $z = +1.94$).
- **French:** real `1.5551` vs. controls `[1.4506, 1.6056, 1.5227, 1.5137, 1.5191]` (mean `1.5223 ± 0.0493`, $z = +0.66$).
- **Spanish:** real `1.4687` vs. controls `[1.4521, 1.4148, 1.3472, 1.4099, 1.4253]` (mean `1.4099 ± 0.0346`, $z = +1.70$).
- None yield coherent plaintext; the slight positive offsets for Latin and Spanish reflect small-sample overfitting (`69` types over `256` tokens) to repeated bigrams/trigrams (e.g., `31 R 26 S`).
- **Not reproducible from this repository:** Earlier exploratory sweeps (monoalphabetic, bigram, Caesar/Vigenère, and columnar transposition models) were not committed as scripts and are not claimed as reproduced here.

## Transcription doubts

- `L02`: `[DEL]` marks a single struck-out glyph after `4 7^2`. Above `9` in `4 9 xi`, a thick upper stroke/mark meets the descender of `y` from `L01`; it was not promoted to a separate superscript token. On `L02` right half, `L` before `y^=` has a wide right-leaning loop/flourish that resembles a flattened `Lo`.
- `L03`: The glyph after `A 6 5` (transcribed `9`) is shaped more like an upright double-loop (`8`/`g`-like) than the open-descender `9` elsewhere on the page (`S 9 1`, `4^# 9`).
- `L04`: `t` between `4` and `y` (`Lo 3 7 4 t y S 3 0 6^c`) is a crossed vertical stroke topped with a small open circle/loop, occurring only once. The `^2` in `2 4 4 4^2 4 3` slightly bridges the second and third `4`s (centered over the third).
- `L01`, `L03`, `L05`: `q` denotes a `9/g` loop with a horizontal bar through the descender; a few superscript digits (`^2, ^3, ^4, ^5, ^7`) and marks (`^#, ^*, ^=`) sit slightly between adjacent glyphs on `L01` (`3 0^=`), `L05` (`4 7^= 4 2^*`), and `L12` (`5 2^=`, `S 0^+ pi^2`, `4 5^7`).
- `L11a`: The caret on `6^c` (before `2 7 S 5 2`) has a slightly hooked right stroke on both `f97` and `f98`.

## Remaining gaps

- **No matching 1593 key sheet:** BnF MS fr. 3995 `no. 56` (Jan 1592), Pangoleen's rebuilt `fr. 4700` 1592–93 Badalocchio key, and Nevers's 1 May 1593 minute key do not decrypt `fr. 4687 f. 89r`.
- **Below ciphertext-only unicity:** 256 parsed `NO_C` tokens over 69 distinct types (including capital-prefixed and superscripted items) do not yield coherent plaintext under ciphertext-only homophonic SA without either the surviving 1593 key sheet or additional letters enciphered in the same key.

## Escalation

- Search remaining Italian/Nevers key volumes at BnF (`MS fr. 3995`, `MS fr. 3996`, or `MS fr. 4687` surrounding Tommaso Bozio / Vincenzo Badalocchio correspondence of 1593), the second copy `f. 89r bis` cited by Cassiani (2014), and Gonzaga archives (Archivio di Stato di Mantova, Archivio Gonzaga) for the 1593 key or companion letters sharing the `12..55` + `^c` + `{A,B,C,D,G,L,Lo,M,R,S}` inventory.
