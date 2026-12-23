# Vincenzo Badalocchio / Tommaso Bozio to the Duke of Nevers, 20 February 1593 (catalogue 3995)

**Status:** `not read` (`not solved`). Full 11-line visual transcription (read again sign by sign 2026-12-23), structural analysis, test of Pangoleen's rebuilt 1592–93 Badalocchio and 1 May 1593 Nevers keys, BnF fr. 3995 key-book check, and equal-budget matched shuffled controls across four languages.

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

### Rechecks

**22 Dec 2026** (first review of PR #3000): fixes on `L04`, `L09` and `L11b`. The other lines were called confirmed then; that was wrong, as the second review showed.

**23 Dec 2026** (second review): all 11 lines were read again sign by sign on enlargements of Gallica `f98` by Claude (Anthropic), run by Jakub Frąckiewicz, with every `9` checked against `5` and every `1` against `2`. `f97` was not used this time, and no human palaeographer has checked the page. Changes:
- **From the review:** `L02` `L` → `Lo` before `y^=`, and `9^orb` → `5^orb`; `L03` `9 1 3 w 2 w … 4 7` → `5 1 3 w 1 w … 4 2`; `L04` `3 4 9` → `3 4 5`; `L06` `B 2 6` → `B 1 6` and `G 5 5 3^7 7` → `G 5 3 3^7 7`; `L12` `B 2 9` → `B 2 5`.
- **Found in the recheck:** `L06` `B 3 2 2 1` → `B 3 1 2 1`; `L11a` `3 2 3 2 1 6` → `3 2 3 1 1 6`; `L12` `2 3 4 5^7` → `2 3 1 5^7`; the sign written `q` in `L01`, `L03` and at the end of `L05` is a different, kappa-like sign, now `k`. Only the first one in `L05` is a barred `q`.
- **No change:** `L07`, `L09`, `L11b`.

## Structural findings (reproduced by `analyze_and_control.py`)

1. **Caret (`^c`) shows a strong positional and parity pattern (not a proof that it is a null):**
   - Every caret (`^c`) sits on an **even digit** (`{0, 2, 4, 6, w=8}`): **33 / 33** (exact binomial $p = 1.16 \times 10^{-10}$).
   - **32 / 33** carets appear at **even digit-run positions** before a two-digit pair (exact binomial $p = 3.96 \times 10^{-9}$; sole exception: `L01` `2^c` at `run_idx = 3`).
   - This is a **strong pattern**, not a proof that `^c` is a null mark. In the 2,000-shuffle repeat test below, removing `^c` leaves the observed counts of `bigram_pairs` (27) and `4gram_pairs` (1) unchanged and **does not raise trigram repeats** (3 repeated pairs with and without `^c`).
2. **Strict two-digit pairing (`12..55`):**
   - After dropping `^c` tokens, digit runs group into 164 two-digit pairs in `12..55` (`MI(d1, d2) = 0.4772 bits`; parsed `NO_C` stream: 255 tokens across 69 distinct types).
3. **Capital-prefixed followers (including `B -> 25..32`):**
   - All capital-prefix follower pairs are printed by `analyze_and_control.py` (`A, B, C, D, G, Lo, M, R, S`). For `B`, **8 / 10** followers fall in `25..32` (`[15, 31, 25, 28, 31, 16, 26, 32, 25, 30]`), compared to a background rate of `34 / 164 = 0.207` in `NO_C` `12..55` pairs (exact binomial upper-tail $p = 0.00010$, uncorrected; the `25..32` window was chosen post hoc).
4. **Repeat statistics (2,000 shuffles, `NO_C` vs. `WITH_C`):**
   - `NO_C` (caret removed): `bigram_pairs` obs 27 vs. 14.806 ± 4.190 ($z = +2.91, p = 0.01000$); `trigram_pairs` obs 3 vs. 0.295 ± 0.553 ($z = +4.89, p = 0.00400$); `4gram_pairs` obs 1 vs. 0.005 ± 0.074 ($z = +13.45, p = 0.00550$).
   - `WITH_C` (caret retained): `bigram_pairs` obs 27 vs. 15.371 ± 4.077 ($z = +2.85, p = 0.00950$); `trigram_pairs` obs 3 vs. 0.304 ± 0.565 ($z = +4.77, p = 0.00700$); `4gram_pairs` obs 1 vs. 0.006 ± 0.077 ($z = +12.87, p = 0.00600$).

## Test of Pangoleen's rebuilt keys (`test_pangoleen_key.py`)

Both Pangoleen keys from BnF MS fr. 4700 were tested directly against our rechecked `f. 89r` digit stream (379 active digit tokens: `0:22, 1:51, 2:77, 3:58, 4:63, 5:39, 6:26, 7:11, 8:19, 9:13`):
- **Structural mismatch:** Digits `8` and `9` make up only **8.4%** of `f. 89r` digits (`8=19, 9=13`), whereas Pangoleen's rebuilt 1592–93 Badalocchio key assigns 14 of 21 letter pairs to `8x`/`9x` and defines no `1x`/`2x` letter pairs or `5x` pairs.
- **Badalocchio 1592–93 key (`fr. 4700 ff. 85r, 65r, 80r`, with Table 1 and Table 2 word codes):** Tested across four stream interpretations with 200 shuffled-digit controls each; Italian bigram scores all sit inside chance and produce no coherent Italian:
  - `RAW_ALL`: 64.6% known groups (vs. 59.8% ± 2.1%, $z = +2.23$), IT bigram score `+0.865` vs. `+0.833 ± 0.135` ($z = +0.24$).
  - `NO_C`: 63.4% known (vs. 59.8% ± 2.3%, $z = +1.56$), IT bigram score `+0.876` vs. `+0.830 ± 0.143` ($z = +0.32$).
  - `NO_C_S5` (`S` read as `5`): 67.4% known (vs. 65.0% ± 2.3%, $z = +1.06$), IT bigram score `+0.921` vs. `+0.855 ± 0.123` ($z = +0.53$).
  - `NO_C_CONT` (continuous digits): 66.5% known (vs. 65.4% ± 2.5%, $z = +0.41$), IT bigram score `+0.848` vs. `+0.867 ± 0.126` ($z = -0.15$). Sample: `.a[124]a.ei[216][235][252]ca[191][92]m[131]i[28]`.
- **Nevers 1 May 1593 minute key (`fr. 4700 f. 72r`, no word tables):** `NEVERS_1593_NO_C` yields 44.2% known (vs. 42.6% ± 1.2%, $z = +1.27$) and IT bigram score `-0.012` vs. `-0.146 ± 0.186` ($z = +0.73$).

## External key-book search (BnF MS Français 3995)

The digitized Duke of Nevers cipher-key compilation **BnF MS Français 3995** ([`ark:/12148/btv1b525085665`](https://gallica.bnf.fr/ark:/12148/btv1b525085665)) was inspected for a matching key:
- **Key no. 56** (`ff. 100v–101r`, endorsed *"1592 Genaro / Zifra di Bad."*) is Vincenzo Badalocchio's January 1592 cipher with Nevers (listed by Tomokiyo without reading its endorsement; linked to Badalocchio by Pangoleen). Its nulls carry a **division sign placed over both odd and even numbers**, and its **word codes are a number followed by a symbol**. It **does not support** the caret (`^c`) parity/position rule or the capital-letter prefix codes seen on `f. 89r`.
- Neither **no. 56** nor nearby Nevers keys (**nos. 57, 62, 63, 64, 73, 74, 76**) match the token inventory and frequency profile of `f. 89r`.

## Cryptanalytic attempts & equal-budget matched controls

Because the parsed `NO_C` stream has only **255 tokens across 69 distinct types** (far below the unicity distance of an unknown homophonic + capital-prefix nomenclator with superscript modifiers), ciphertext-only simulated annealing was run in `analyze_and_control.py` against 5 equal-budget matched shuffled controls per language:
- **Italian:** real `1.5182` vs. controls mean `1.4041 ± 0.0267`, $z = +4.27$.
- **Latin:** real `1.5641` vs. `1.5292 ± 0.0762`, $z = +0.46$.
- **French:** real `1.5152` vs. `1.4685 ± 0.0549`, $z = +0.85$.
- **Spanish:** real `1.5274` vs. `1.4266 ± 0.0477`, $z = +2.12$.
- **Italian and Spanish again with 100 controls each** (added because five controls give an unreliable spread; `analyze_and_control.py --controls Italian 25 0`, then first numbers 25, 50, 75): Italian real `1.5182` vs. `1.4155 ± 0.0581`, $z = +1.77$, 3 of 100 controls reach it; Spanish `1.5274` vs. `1.4498 ± 0.0544`, $z = +1.43$, 9 of 100 reach it. With four languages tried, neither is significant, and no coherent plaintext appears.
- **Not reproducible from this repository:** Earlier exploratory sweeps (monoalphabetic, bigram, Caesar/Vigenère, and columnar transposition models) were not committed as scripts and are not claimed as reproduced here.

## Transcription doubts

- `L02`: `[DEL]` marks a single struck-out glyph after `4 7^2`. Above `9` in `4 9 xi`, a thick upper stroke/mark meets the descender of `y` from `L01`; it was not promoted to a separate superscript token. The short sign after `S 5 5 2` has a nearly closed top; it is read `5` because a real `9` on this page has a long tail.
- `L03`: The glyph after `A 6 5` (transcribed `9`) is shaped more like an upright double-loop (`8`/`g`-like) than the open-descender `9` elsewhere on the page (`S 9 1`, `4^# 9`).
- `L04`: `t` between `4` and `y` (`Lo 3 7 4 t y S 3 0 6^c`) is a crossed vertical stroke topped with a small open circle/loop, occurring only once. The `^2` in `2 4 4 4^2 4 3` slightly bridges the second and third `4`s (centered over the third).
- `L01`: the first sign (`0`) has a stroke through it. `L03` over `3 1` and `L06` over `4 6`: a small 5-shaped stroke meets the tail of the `y` in the line above; it is taken as part of that tail, but could be a raised `5`.
- `L06`: `B 1 6` and `G 5 3 3^7 7` are less certain. `L09`: in `B 2 6 3` the first digit is small and may be a hooked `1`, like the `1 1` of `L11a` (maintainer review, 23 Dec 2026); `B 1 6` there would leave 7 of the 10 `B` followers in `25..32`.
- `L01`, `L05`, `L12`: a few superscript digits (`^2, ^3, ^4, ^5, ^7`) and marks (`^#, ^*, ^=`) sit slightly between adjacent glyphs on `L01` (`3 0^=`), `L05` (`4 7^= 4 2^*`), and `L12` (`5 2^=`, `S 0^+ pi^2`, `4 5^7`).
- `L11a`: The caret on `6^c` (before `2 7 S 5 2`) has a slightly hooked right stroke on both `f97` and `f98`.

## Remaining gaps

- **No matching 1593 key sheet:** BnF MS fr. 3995 `no. 56` (Jan 1592), Pangoleen's rebuilt `fr. 4700` 1592–93 Badalocchio key, and Nevers's 1 May 1593 minute key do not decrypt `fr. 4687 f. 89r`.
- **Below ciphertext-only unicity:** 255 parsed `NO_C` tokens over 69 distinct types (including capital-prefixed and superscripted items) do not yield coherent plaintext under ciphertext-only homophonic SA without either the surviving 1593 key sheet or additional letters enciphered in the same key.

## Escalation

- Search remaining Italian/Nevers key volumes at BnF (`MS fr. 3995`, `MS fr. 3996`, or `MS fr. 4687` surrounding Tommaso Bozio / Vincenzo Badalocchio correspondence of 1593), the second copy `f. 89r bis` cited by Cassiani (2014), and Gonzaga archives (Archivio di Stato di Mantova, Archivio Gonzaga) for the 1593 key or companion letters sharing the `12..55` + `^c` + `{A,B,C,D,G,L,Lo,M,R,S}` inventory.
