# Vincenzo Badalocchio / Tommaso Bozio to the Duke of Nevers, 20 February 1593 (catalogue 3995)

**Status:** `not read` (`not solved`). Full visual transcription, structural cryptanalysis, external key-book check, and equal-budget matched shuffled controls submitted.

## Archival source & credit

- **Repository:** Bibliothèque nationale de France (BnF), Département des manuscrits, **MS Français 4687**, no. 41, **f. 89r** (two Gallica exposures: [`ark:/12148/btv1b90075058/f97.item`](https://gallica.bnf.fr/ark:/12148/btv1b90075058/f97.item) and crisper second exposure [`f98.item`](https://gallica.bnf.fr/ark:/12148/btv1b90075058/f98.item)).
- **Document:** Draft/copy in Italian transmitted by Tommaso Bozio (dated 20 February 1593; covering note on f. 88v, `f96.item`) from Vincenzo Badalocchio to Ludovico Gonzaga, Duke of Nevers.
- **License / notice:** Public-domain manuscript digitized on BnF Gallica (non-commercial reuse per Gallica conditions; no scans committed to this repository).

## Correction to catalogue / prior note

An earlier catalogue note (Pangoleen) described the cipher as using digits `0–7` only. High-resolution inspection of both `f97` and `f98` shows the full decimal range **`0–9`**:
- `8` is written as a double-loop `oo` / horizontal figure-8 (transcribed `w`), distinct from single `0`.
- `9` is written with a `g`-shaped loop and descender (`9`).
- A tall long-`s` (`S`) is consistently distinct from lowercase/small `5`.

The full cipher comprises **11 lines/passages** (`L01–L07`, `L09`, `L11a`, `L11b`, `L12`) totaling **453 active visual sign tokens** (plus one struck-out mark `[DEL]` on `L02`), framed by clear Italian prose (`parlato se non ...`, `manco ...`, `perche hà ritrovato ...`, `... il che hà caro ch'ella`).

## Structural findings (reproduced by `analyze_and_control.py`)

1. **Caret (`^c`) is a null mark on even digits at pair boundaries:**
   - Every single caret (`^c`) in the letter sits on an **even digit** (`{0, 2, 4, 6, w=8}`): **32 / 32** (exact binomial $p = 2.3 \times 10^{-10}$).
   - **31 / 32** carets appear at **even digit-run positions** immediately before a two-digit pair (exact binomial $p = 7.7 \times 10^{-9}$).
   - Removing `^c` tokens sharply raises structural repeat significance (`NO_C` stream vs. `WITH_C` stream, 2,000 shuffled permutations): exact repeated trigram/4-gram structure (`31 R 26 S` occurring twice across `L03`/`L04`) yields strong non-random signal (`NO_C` `trigram_pairs` $z \approx +6.6$, $p < 0.001$).
2. **Strict two-digit pairing (`12..55`):**
   - After stripping `^c` nulls, digit runs overwhelmingly group into two-digit pairs with first digit in `1..5` (`MI(d1, d2) = 0.4578 bits` on the `12..55` block).
3. **Capital-prefixed nomenclator codes:**
   - Single capital letters (`A, B, C, D, G, L, Lo, M, R`) and tall `S` act as prefixes to two-digit codes (e.g., `B` is followed by `25–32` in 9/10 cases, $p = 0.013$), pointing to a structured two-digit/capital-prefix nomenclator combined with special base glyphs (`tri, sq, y, q, ae, xi, pi, ne`) and non-caret superscripts (`^=, ^-, ^+, ^#, ^*, ^orb, ^2..^7`).

## External key-book search (BnF MS Français 3995)

The digitized Duke of Nevers cipher-key compilation **BnF MS Français 3995** ([`ark:/12148/btv1b525085665`](https://gallica.bnf.fr/ark:/12148/btv1b525085665)) was inspected for a matching key:
- **Key no. 56** (`ff. 100v–101r`, endorsed *"1592 Genaro / Zifra di Bad."*) is Vincenzo Badalocchio's January 1592 cipher with Nevers. It confirms the exact same structural family — a diacritic mark placed above even/null digits, capital-prefixed nomenclator columns, and special non-digit glyphs — validating our `^c` null-mark discovery independently from archival key material.
- However, neither **no. 56** nor nearby Nevers keys (**nos. 57, 62, 63, 64, 73, 74, 76**) match the token inventory and frequency profile of `f. 89r` (February 1593). A separate 1593 Badalocchio/Bozio key sheet is required.

## Cryptanalytic attempts & equal-budget matched controls

Because the parsed `NO_C` stream has only **256 tokens across 68 distinct types** (far below the unicity distance of an unknown homophonic + capital-prefix nomenclator with superscript modifiers), ciphertext-only attacks were rigorously tested against equal-budget shuffled controls:
- **Standalone reproducible control (`analyze_and_control.py`):** Homophonic simulated annealing scored on Renaissance Italian character bigrams places the real `NO_C` ciphertext (`1.4513`) squarely inside the 5-control shuffled distribution (`mean 1.3907 ± 0.0637`, $z = +0.95$; no separation above chance).
- **Additional negative tests run during investigation:** Monoalphabetic, homophonic-with-nulls, bigram, mixed pair+special, Caesar/Vigenère, and columnar transposition models across Italian, Latin, French, and Spanish language models all failed to beat matched shuffled controls or yield coherent plaintext.

## Transcription doubts

- `L02`: `[DEL]` marks a single struck-out glyph after `4 7^2`; immediately after `4 9` a faint upper stroke/tilde was checked on both `f97` and `f98` and not promoted to a separate token.
- `L04`: `t` between `4` and `y` (`3 7 4 t y S 3 0 6^c`) is a crossed vertical stroke (`7+` or `f+`) occurring only once.
- `L03`, `L04`: `Lo` denotes an `L`-like base glyph crowned with a small circle.
- `L01`, `L03`, `L05`: `q` denotes a `9/g` loop with a horizontal bar through the descender; a few superscript digits (`^2, ^3, ^4, ^5, ^7`) and marks (`^#, ^*, ^=`) on tight ascenders could shift by one adjacent base glyph on `L05` (`4 7^= 4 2^*`) and `L12` (`4 5^7`).

## Remaining gaps

- **No matching 1593 key sheet:** BnF MS fr. 3995 `no. 56` (Jan 1592) belongs to the same Badalocchio family but does not decrypt this 1593 letter.
- **Below ciphertext-only unicity:** 256 parsed `NO_C` tokens over 68 distinct symbols (including capital-prefixed nomenclator and superscripted items) cannot be broken by statistical ciphertext-only search without either the surviving 1593 Badalocchio/Bozio key or additional letters enciphered in the same key.

## Escalation

- Search remaining Italian/Nevers key volumes at BnF (e.g., other folios in `MS fr. 3995`, `MS fr. 3996`, or `MS fr. 4687` surrounding Tommaso Bozio / Vincenzo Badalocchio correspondence of 1593) and Gonzaga archives (Archivio di Stato di Mantova, Archivio Gonzaga) for the 1593 Badalocchio/Bozio key or companion cipher letters sharing the `12..55` + `^c` + `{A,B,C,D,G,L,M,R,S}` inventory.
