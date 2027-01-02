# nevers1593_gesvres — Forensic Notes (catalogue #13195)

**Status:** read in part, 40 of 86 signs (46.5%) — **matched to an external published key** (`NeversTurenne.png`, reconstructed by Satoshi Tomokiyo on *Cryptiana* from `BnF fr. 3633, no. 3, f. 3`), **not** any key in `BnF fr. 3995`.

## Provenance & clear context

- **Shelfmark:** `BnF, Manuscrits, Français 3985, no. 53, f. 89v` (letter begins on `f. 89r`, Gallica `btv1b90606498`, views 178–179). Zero BnF images are committed.
- **Endorsement (`f. 89v`):** `+ / 1593 21 daoust / a mrs de Sancy / de Revol et / de Gievre`.
- **Letter body (`f. 89r`, lines 1–10):** Opens *`Monsieur Gievre, Jay trou[vé] bon q[ue] Je vous baille a present le chifre...`*, discusses Nevers's upcoming journey *`en Italie`*, asks Gesvres to prepare a cipher *`d'un mesme caractere`*, send *`d'autres signes`*, and leave *`la clef du chifre`*. No modification rule for the Turenne–Nevers table appears in the body.
- **Postscript clear frame (`f. 89v`):**
  > `Ung nom[m]e [P1: 10] me vient de dire qu'il est a [P2: 19] et qu'il a apris a [P3: 57] il ma assure voir le Roy bientost et luy f[aire] au long le discours car Je p[ars] demain matin dicy`

## Key elimination & identification

1. **`BnF fr. 3995` (`btv1b525085665`) — all 76 entries eliminated:**
   - Programmatically and visually tested `no. 36` (`ff. 66v–67r`, naming Gesvres), `no. 39` (`f. 73r`), `no. 48` (`f. 90v`), `no. 57` (`ff. 103r–v`, La Verrière), `no. 60` (`ff. 108v–111r`, `targets/revol1593`), and `no. 66` (`ff. 122v–123r`), plus visual screening of the remaining symbol/figure keys (`nos. 2–76`). None matches `Turenne–Nevers` or reproduces `f. 89v`.
   - Same-day adjacent letter `fr. 3985, no. 52, f. 88v` (Nevers → Revol, 21 Aug 1593) uses key `no. 60` (`4+`, `20`, `oo+`, `‡`, `++`), visually distinct from `f. 89v`.
   - Note `BnF fr. 2999` (Turenne, cited on *Cryptiana* `unsolved.htm`) dates from 1528 (François de La Tour), not 1593.
2. **External match — `NeversTurenne.png` (`BnF fr. 3633, no. 3, f. 3`):**
   - Tomokiyo's reconstructed **Turenne–Nevers Cipher** unlocks the postscript immediately (`Z = +4.32`, `0/5,000` exceedances, `p = 0.00020` on official `fr-1600-letters` order-4 no-spaces model).

## Token-by-token audit & conservative counting

Total ciphertext: **86 tokens** across **49 distinct glyph types** (`P1`: 10; `P2`: 19; `P3`: 57).

- **`P1` (`#1–#10`):** `7 + ) d1 V n o A phi XX` → strict `NeversTurenne`: `b r a ? e a l e ? n` — **Brancaléon** (`7/10` exact; `#4 d1` unresolved, `#5 V` gives `e` slip for `c`, `#9 phi` lacks crossbar and is proposed `o`).
- **`P2` (`#11–#29`):**
  - `#11–#21`: `chate[blot]uneuf` (**10/11** confirmed + `#16` illegible ink blot inferred `a`).
  - `#22–#29`: `a p+ L w_ pi h_dot XX V` → `d o [L] e s [h_dot] n e` (**d'O[b]esp[i]ne?** — Guillaume de L'Aubespine, baron de Châteauneuf). **Audit correction:** `#24` (`L`) is listed as a null in `NeversTurenne.png` col. 2 row 3, *yet* sits directly in the `b` slot of `d'Obespine`, so it is demoted to **`contested`** (never counted as a confirmed null). `#27` (`h_dot`) carries a dot above `p` row 1 (`probable: p/pi`).
- **`P3` (`#30–#86`):**
  - **Island 3 (`#30–#39`, 10 open):** `diam pi_bar A_hook star4 y d2 8 G R XX` → strict `. p ? . i a n u i n`. `diam` (`#30`) and `star4` (`#33`) are marked **`table-null`** (unconfirmed in context). Paleographic note: `#38` (`R`, also `#60`) is a short blocky glyph with a flat horizontal base foot matching `NeversTurenne.png` **`u` row 1** better than `i` row 2 (suggesting `un` before `de orlean est` and `pour tue-` at `#58–#61`), though `#31–#36` still fails to match *Lyon* or any 1-/2-word French match in 43,816 words.
  - `#40–#50` (**11 confirmed**): **`de orlean est`** (11/11 exact!).
  - **Island 4a (`#51–#53`, 3 open):** `$ Sigma chi` → `i ? ?` (`Sigma` and `chi` are absent from `NeversTurenne.png`). Note: **`issu` is rejected** (4 letters vs strictly 3 tokens; double-letter `ss` in `NeversTurenne` is cursive `re`, not `Σ`).
  - `#54–#55` (**2 confirmed**): **`de`**.
  - **Island 4b (`#56–#62`, 7 open):** `d2 n inf z R w_ phi+` → strict `a a [e/pour] t [i?] e g`. Exhaustive search of 43,816 French words yields **zero** valid completions: `de a a...` is impossible in French, and `-eg` occurs in 0 valid French words (`beg, deg, dieg, leg, reg` only). Even with `R ≈ u` (`pour tue-`), `#62` is clearly `φ+` (`g` row 1, not `r`).
  - `#63–#79` (**17 confirmed**): **`et se nome la bare il a`** (17/17 exact!).
  - **Island 5 (`#80–#86`, 7 open):** `V 6 r_u d1 p+ 3 S_tall` → strict `e [c] [u] ? o [x?] t`. **Exhaustive negative proof:** four letters (`#80 e`, `#82 u/o`, `#84 o`, `#86 t`) are locked by confirmed occurrences on this same page; even freeing `#81 (6)`, `#83 (d1)`, and `#85 (3)` to *arbitrary* letters returns **0** 7-letter French words in 43,816, **0** 6-letter words if any single token `#81–#85` is dropped as a null, and **0** coherent 2-word French splits.

**Honest coverage counts:**
- **40/86 (46.5%)** — strictly legible confirmed letter tokens inside coherent words (`chate_uneuf` 10 + `de orlean est` 11 + `de` 2 + `et se nome la bare` 14 + `il a` 3). Reported as `fraction_read: 0.4651`.
- **41/86 (47.7%)** — adding inferred ink blot `#16 = a` (`chateauneuf`).
- **43/86 (50.0%)** — adding unconfirmed table-nulls `diam` (`#30`) and `star4` (`#33`).
- *(Mechanical raw table hits across all 86 tokens including unread islands = 67 letter tokens.)*

## Statistical control (`control.py`)

Evaluated directly against Cyphersolver's official **`fr-1600-letters`** period model (`lang/lm.py`, **order 4, no spaces**; `N = 5,000` random value permutations, seed 42; 4-grams never cross gaps or non-contiguous indices):

1. **Full 86 tokens, strict unmodified `NeversTurenne.png` (`blot=?`):** `40` letter types, `51` 4-grams, **`real = -2.9277`** vs null `-4.5535 ± 0.3767` (max `-3.2660`), **`Z = +4.32`**, **`0/5,000` (`p = 0.00020`)**.
2. **40 strictly legible confirmed letter tokens (`blot=?`):** `27` letter types, `26` 4-grams, **`real = -2.5317`** vs null `-4.4099 ± 0.4709` (max `-2.7728`), **`Z = +3.99`**, **`0/5,000` (`p = 0.00020`)**.
3. **41 confirmed letter tokens (`blot=a` in `chateauneuf`):** `28` letter types, `30` 4-grams, **`real = -2.4621`** vs null `-4.3838 ± 0.4321` (max `-2.9338`), **`Z = +4.45`**, **`0/5,000` (`p = 0.00020`)**.

*Note on lexicon control (`fr.json.gz`):* With `blot=a`, the longest French dictionary word (`chateauneuf`, 11 letters) beats `5,000/5,000` shuffles (`p = 0.00020`, max shuffle 7). Without `blot=a` (`blot=?`), `chate`/`uneuf`/`orlean` drop out of `fr.json.gz`, leaving only 4-letter `chat` — demonstrating why the order-4 period n-gram control above is strictly superior.

## Historical identification (Pierre Barrière plot)

Written on **21 August 1593** — **six days before Pierre Barrière (*dit La Barre*, natif d'Orléans) was arrested at Melun on 27 August 1593** — this postscript names a man of Orléans who calls himself La Barre, very probably the same man. The plot itself is not in the words read so far. The informant is perhaps **Brancaléon** (agent associated with **Guillaume de L'Aubespine, baron de Châteauneuf**, and Queen Dowager Louise de Vaudémont).

## Next steps to close the 4 islands

The systematic breakages inside Islands 3–5 (`d1`, `φ`, `φ+`, `3`, `Σ`, `χ`, `A_hook`, `G`, `R`, `L`, `h_dot`) point either to homophone/nomenclator divergence between `fr. 3633` and `fr. 3985` or to rare-glyph ambiguity in `NeversTurenne.png`. Priority follow-up:
1. Locate a second digitized witness of the **Turenne–Nevers** cipher (`BnF fr. 3612–3634`, `fr. 3974–3994`, or printed editions of `fr. 3633`).
2. Compare against *Extraict du procez criminel fait à Pierre Barrière dit La Barre* (1593) and *Mémoires de Nevers* vol. 2 (`Gallica bpt6k64451005`, August 1593).

## English

`translation.md`; the reading with its gaps is in `reading.md`. Both were added by the maintainers on 2 January 2027.

## Remaining gaps

- Four runs of the third passage, 27 signs (nos. 30-39, 51-53, 56-62, 80-86) — blocker: no-key-material; the signs are missing in the published table or give no French word. They hold what the man called La Bare is and has done.
- The two names, Brancaléon (7 of 10 signs) and d'Obespine (6 of 8) — blocker: no-key-material; four signs (`d1`, `phi`, `L`, `h_dot`) have no sure value, and `V` gives *e* where *c* is wanted.
- Sign 16, an ink blot in *chate[.]uneuf* — blocker: illegible; *a* fits.

## Escalation

- [x] siblings: the contributor names no other letter in this cipher besides the one from which the table was made (BnF fr. 3633, no. 3).
- [x] clear-pages: the letter itself is in clear; no decipherment on the sheet.
- [x] known-keys: all 76 keys of BnF fr. 3995 tried by the contributor, none fits; Satoshi Tomokiyo's Turenne-Nevers table does.
- [x] print: *Mémoires de Nevers*, part 2, table of contents and pp. 387-389 seen in our catalogue work, no letter of this date; the *Extraict du procez* of Barrière not searched.
- [x] key-rebuild: word searches by the contributor for the open runs gave nothing.
- [x] retry: the contributor tried every open run again, also with single signs left free, against a list of 43,816 French words, and found nothing. Still to do by hand: a second look at the letter in fr. 3633 and at the rare signs on f. 89v (the BnF has asked us to stop fetching its images).

## Transcription doubts

"Image" means the contributor's look at the Gallica scan. The maintainers compared no sign with the image.

- no. 4 and 83 `d1` - read: open; checked: image (contributor), decode; *n* wanted in Brancaléon.
- no. 9 `phi` - read: open; checked: image (contributor), decode; no crossbar; *o* wanted.
- no. 16, blot - read: open; checked: image (contributor), decode; *a* wanted.
- no. 24 `L` - read: open; checked: image (contributor), decode; a null in the table, but it stands where a *b* is wanted.
- no. 27 `h_dot` - read: open; checked: image (contributor), decode; *p* with a dot above in the table.
- nos. 30 and 33 `diam`, `star4` - read: open; checked: image (contributor), decode; nulls in the table, not confirmed here.
- nos. 38 and 60 `R` - read: open; checked: image (contributor), decode; *i* or *u*.
- no. 62 `phi+` - read: open; checked: image (contributor), decode; *g* in the table gives no word.
- nos. 32, 52, 53 `A_hook`, `Sigma`, `chi` - read: open; checked: image (contributor), decode; not in the table.
- nos. 37, 81 and 85 `G`, `6`, `3` - read: open; checked: image (contributor), decode; they stand only in runs that are not read.
