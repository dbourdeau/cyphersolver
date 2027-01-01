# Notes — Famars 1701 (`NL-HaNA 1.01.02 inv. 4105 scan 396R`, Catalogue #12916)

Status: **read** (1 January 2027): 146 of 146 cipher words; key recovered from plaintext from external sources (the clear entry in the secret register). Contributed by Feng-Yi (Hamilton) Wang (agp1p7), PR #5801.

All line references `L1–L34` below denote the **1-based data lines** of `transcription/famars1701.txt` (excluding comment headers).

## Archival sources
- **Cipher manuscript:** Nationaal Archief (The Hague), `1.01.02` (Staten-Generaal), `inv. 4105`, scan `396R` (plus a 10-token marginal insertion marked `†` on `396L`). Scan `4105_0397` is completely blank on both sides.
- **Matching clear copy:** Nationaal Archief, `1.01.02`, `inv. 4610` (Secreet Register van Resoluties), scan `219R` (under the session heading **`Sabbathi den 23 Aprill 1701`** on `4610_216R`, confirmed continuously through `217L–219L` with no intervening session header).
- **Method:** Known-plaintext key recovery (`key recovered based on plaintext from external sources`), aligning the 405 cipher tokens on `4105_0396` against the independent clear register entry on `4610_219R`.

## Cipher system
The cipher combines a **24-letter polyalphabetic shifted substitution table** (`ALPH = abcdefghiklmnopqrstuwxyz`, `i=j`, `u=v`) with **two marked Dutch nomenclator word lists**, placing it directly in the Dutch chancery lineage of `fagel1673` / `hop1687` / `hop1692` / `heemskerck1694` and `haersolte1703` / `fagel1724`:

1. **Shift indicators (`5, 10, 15, …, 120` — 24 values, 23 occurrences):** Every multiple of 5 sets the active shift `k = indicator / 5` (`1..24`) for all subsequent plain letter numbers until the next multiple of 5. In the second half of the dispatch the clerk systematically stepped straight down: `120..45` (`k = 24..9`).
2. **Plain letter numbers (`1..120`, non-multiples of 5 — 96 slots, 91 observed plus clerk typo `201` for `101`):** Decode by `ALPH[(BASE[x] + k) mod 24]`. The underlying table `BASE[x]` is structured:
   - **Evens `2..98`:** three numbers per letter descending from `z(23)` through `a(0)..l(11)`, then `98 = n(12)`.
   - **Odds `1..79`:** grouped cleanly from `n(12)` to `y(22)`.
   - **Odds `81..101`:** one per letter wrapping around (`81:23`, `83:0`, …, `101:7`).
   - **Tail `102..119`:** empirically recovered `102:8`, `104:10`, `108:13`, `109:10`, `111:16`, `112:17`, `113:17`, `114:18`, `116:19`, `117:20`, **`118:21` (L27, `men`)**, `119:22`. Three slots (`103, 106, 107`) do not occur in this document.
3. **Overbar word list (`b`, 61 distinct codes, 84 occurrences):** Numbers `5b..398b` with a flat horizontal stroke drawn above the digits. Strictly alphabetical Dutch vocabulary from `5b aen` to `398b van`, including:
   - `15b alle` before `18b aldaer` (verified on zoomed crop).
   - `228b hier` (`L33`, `220b 228b 246b` = *hem hierin*, verified against scan `396R` and clear copy `4610_219R`).
   - `233b Portugael` (`L2`, flat overbar; shares code number with `233t Portugael` on `L7`).
   - `238b aenhaerHoMo` (`L32`, standing for the full phrase *aen haer Ho: Mo:* / clear copy *aen haer Hoogh Mog:*).
   - `360b`/`361b` occupy the alphabetical slot for `sijn` (between `357b schepen` and `367b soo`), while the clear register paraphrases `wesen`.
4. **Double-mark / tilde list (`t`, 12 distinct codes, 14 occurrences):** Common words (`1t..39t`: `1t vanden`, `7t veel`, `16t voorde`, `27t uijt`, `33t wat`, `39t wert`) and proper names/places (`135t..234t`: `135t/136t Vranckrijck`, `172t Engelandt`, `205t Spaignen`, `233t Portugael`, `234t denConinghvanPortugael`).

## Token counts & verification
Measured on `transcription/famars1701.txt` (single copy; duplicate root `transcription.txt` and `decryption.txt` removed):
- **Total tokens:** `405` (`184` distinct)
  - Plain letter tokens: `285` (incl. `1` clerk typo `201` for `101` on `L31`, verified visually at 5× zoom)
  - Shift indicators (`5k`): `23` (`20` distinct; `110` occurs once on `L14`, not on `L27`)
  - Overbar word codes (`b`): `84` (`61` distinct, incl. `228b hier` on `L33`)
  - Double-mark/tilde codes (`t`): `14` (`12` distinct)
- **Cipher vs clear-copy independence:** Variants confirm separate composition from an earlier draft: `360b/361b` (*sijn* vs *wesen*), `rescriberen` vs *overschrijven*, and `enteressen` vs *interessen*.
- **Clerk slips preserved verbatim in `transcription/famars1701.txt` (all lines match 1-based data lines `L1–L34`):**
  - `L14–L15`: `7` (`m`) for `n` in *gelegentheit* (`68 54 98 99 72 54 7 117 82 58 84 61`)
  - `L15–L16`: `61` (`s`) for `t` and `13` (`m`) for `n` in *traghten* (`59 61 32 76 104 71 66 13`)
  - `L16–L17`: `21` (`m`) for `n` in *houden* (`92 37 2 62 74 21`)
  - `L22`: `28` (`u`) for `i` in *urindschap* (`24 2 28 57 88 8 82 13 62 79`)
  - `L23–L24`: `7` (`f`) for `e` in *kunnen* (`112 32 59 63 7 117`)
  - `L28`: `111` (`f`) for `e` in *genegentheyt* (`41 111 6 21 37 23 2 46 47 27 82 97`)
  - `L29–L30`: `29, 111, 33, 37, 112, 12, 52, 63, 62, 31` (`deffnsiue`) for *defensiue*
  - `L31`: `201` for `101` (`t`) in *engagementen* (`37 22 51 108 53 41 14 113 16 201 39 87`); at 5× zoom on `4105_0396.jpg` the first digit has the clerk's curved-top, diagonal-stroke, flat-footed `2` (cf. `220, 228, 237, 238`), unlike the straight vertical `1` of genuine `101` in the `†` insertion (`L5`).

## Transcription doubts
- `201` (L31) - read: 201, a slip of the clerk for 101 (*t* in *engagementen*); checked: image, decode (enlarged five times by the contributor; the 2 is unlike the straight 1 of 101 on L5). The scan was not opened in the review.

## Remaining gaps
- Three non-5k slots in `1..120` (`103, 106, 107`) do not occur in `famars1701` and are left open.
- Only the subset of the overbar (`b`) and double-mark/tilde (`t`) nomenclator tables occurring in this single 405-token resolution is recovered.
