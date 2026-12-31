# Notes — Famars 1701 (`NL-HaNA 1.01.02 inv. 4105 scan 396R`, Catalogue #12916)

## Archival sources
- **Cipher manuscript:** Nationaal Archief (The Hague), `1.01.02` (Staten-Generaal), `inv. 4105`, scan `396R` (36 lines plus a 10-token marginal insertion marked `†` on `396L`). Scan `4105_0397` is completely blank on both sides.
- **Matching clear copy:** Nationaal Archief, `1.01.02`, `inv. 4610` (Secreet Register van Resoluties), scan `219R` (under the session heading **`Sabbathi den 23 Aprill 1701`** on `4610_216R`, confirmed continuously through `217L–219L` with no intervening session header).
- **Method:** Known-plaintext key recovery (`key recovered based on plaintext from external sources`), aligning the 405 cipher tokens on `4105_0396` against the independent clear register entry on `4610_219R`.

## Cipher system
The cipher combines a **24-letter polyalphabetic shifted substitution table** (`ALPH = abcdefghiklmnopqrstuwxyz`, `i=j`, `u=v`) with **two marked Dutch nomenclator word lists**, placing it directly in the Dutch chancery lineage of `fagel1673` / `hop1687` / `hop1692` / `heemskerck1694` (shifted 24-letter tables with indicator numbers) and `haersolte1703` / `fagel1724` (diacritics selecting word lists):

1. **Shift indicators (`5, 10, 15, …, 120` — 24 values, 24 occurrences):** Every multiple of 5 sets the active shift `k = indicator / 5` (`1..24`) for all subsequent plain letter numbers until the next multiple of 5. In the second half of the dispatch the clerk systematically stepped straight down: `120, 115, 110, 105, 100, 95, 90, 85, 80, 75, 70, 65, 60, 55, 50, 45` (`k = 24..9`).
2. **Plain letter numbers (`1..120`, non-multiples of 5 — 96 slots, 90 observed incl. `201` typo):** Decode by `ALPH[(BASE[x] + k) mod 24]`. The underlying table `BASE[x]` is remarkably structured:
   - **Evens `2..98`:** three numbers per letter descending from `z(23)` through `a(0)..l(11)`, then `98 = n(12)`: `2,4,6:23`, `8,12,14:0`, `16,18,22:1`, …, `92,94,96:11`, `98:12`.
   - **Odds `1..79`:** grouped cleanly from `n(12)` to `y(22)`: `1,3:12`, `7,9,11:13`, `13,17,19:14`, `21,23,27,29:15`, `31,33:16`, `37,39,41:17`, `43,47,49:18`, `51,53,57:19`, `59,61,63:20`, `67,69,71:21`, `73,77,79:22`.
   - **Odds `81..101`:** one per letter wrapping around: `81:23`, `83:0`, `87:1`, `89:2`, `91:3`, `93:4`, `97:5`, `99:6`, `101:7`.
   - **Tail `102..119`:** empirically recovered `102:8`, `104:10`, `108:13`, `109:10`, `111:16`, `112:17`, `113:17`, `114:18`, `116:19`, `117:20`, `119:22`. Four slots (`103, 106, 107, 118`) do not occur in this document.
3. **Overbar word list (`b`, 60 distinct codes, 83 occurrences):** Numbers `5b..398b` with a flat horizontal stroke drawn above the digits. Strictly alphabetical Dutch vocabulary from `5b aen` to `398b van`, with three notable quirks:
   - `15b alle` precedes `18b aldaer` (verified on zoomed crop `vz6_15_18.png`).
   - `233b Portugael` (L5, flat overbar verified on `vz1.png`) shares its code number with `233t Portugael` (L8, double mark).
   - `360b`/`361b` occupy the alphabetical slot for `sijn` (between `357b schepen` and `367b soo`), while the clear register paraphrases `wesen`.
4. **Double-mark / tilde list (`t`, 12 distinct codes, 14 occurrences):** Numbers bearing a wavy / double-tick mark above the digits, divided into two alphabetical sub-lists:
   - Common words (`1t..39t`): `1t van den`, `7t veel`, `16t voor de`, `27t uijt`, `33t wat`, `39t wert`.
   - Proper names and places (`135t..234t`): `135t/136t Vranckrijck`, `172t Engelandt`, `205t Spaignen`, `233t Portugael`, `234t den Coningh van Portugael`.

## Token counts & verification
Measured on `transcription/famars1701.txt`:
- **Total tokens:** `405` (`182` distinct)
  - Plain letter tokens: `284` (incl. `1` scribe typo `201` for `101`)
  - Shift indicators (`5k`): `24` (`20` distinct)
  - Overbar word codes (`b`): `83` (`60` distinct)
  - Double-mark/tilde codes (`t`): `14` (`12` distinct)
- **Cipher vs clear-copy independence:** Four genuine variants confirm the cipher text was composed from an earlier draft rather than copied mechanically from `4610_219R`: `360b/361b` (*sijn* vs *wesen*), `rescriberen` vs *overschrijven*, `246b` (*in* vs *hierin*), and `enteressen` vs *interessen*.
- **Scribe slips observed in `4105_0396R` (all preserved verbatim in `transcription/` and bracketed in `reading.md`):**
  - `L16`: `7` (`m`) for `n` in *gelegentheit*
  - `L17`: `61` (`s`) for `t` and `13` (`m`) for `n` in *traghten*
  - `L18`: `21` (`m`) for `n` in *houden*
  - `L23`: `28` (`u`) for `i` in *urindschap*
  - `L25`: `7` (`f`) for `e` in *kunnen*
  - `L28–29`: `110, 19, 65, 4` (`n, n`) for *men* (missing `e`, `+1` on `m`)
  - `L29`: `111` (`f`) for `e` in *genegentheyt*
  - `L30–31`: `29, 111, 33, 37, 112, 12, 52, 63, 62, 31` (`deeffnsiue`) for *defensiue*
  - `L32`: `201` for `101` (`t`) in *engagementen*
  - `L34–35`: dittography `220b 220b` (*hem hem*) across the line break

## Remaining gaps
- Four non-5k slots in `1..120` (`103, 106, 107, 118`) do not occur in `famars1701` and are left open (though `103=8`, `106=12`?, `107=9`, `118=21`? can be predicted roughly from the table structure).
- Only the subset of the overbar (`b`) and double-mark (`t`) nomenclator tables occurring in this single 405-token resolution is recovered.
