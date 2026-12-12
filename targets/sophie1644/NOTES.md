# Landgravine Sophie Eleonore of Hesse-Darmstadt to Landgrave Ludwig VI (`HStAD, D 4, 245/1`, `1649`)

Status: in progress. Full diplomatic transcription, canonical graphic-symbol atlas (`SYM_01..SYM_16`, `105` graphic tokens plus `35` 12x-audited inline letter-cipher tokens across `5` dated `1649` letters in microfilm spreads `015-027`), exhaustive archival key hunt (`HStAD, D 4, 245/1` `233/233` frames, `D 4, 239/1` `257/257` frames, `D 4, 141/2` `6/6` frames), and reproducible Layer-2 matched-control analysis (`verify_letter_cipher_controls.py`) contributed by `impossiblebearclaw`. No key sheet was found; all cipher tokens remain open (`outcome.class: "not read"` in `profile.json`, per repository schema).

Catalogue `#2028` (`sophie1644`).

## Source
- **Repository & Shelfmark:** Hessisches Staatsarchiv Darmstadt (`HStAD`), Bestand `D 4` (*Großherzoglich-Hessisches Haus- und Familienarchiv*), `Nr. 245/1`, *Briefe der Landgräfin Sophie Eleonore, Gemahlin Georgs II., an ihren Sohn Ludwig VI. (220 Briefe)*, `1644-1670`.
- **Arcinsys Hessen:** `https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=2406030` (`233` digital frames live at `https://digitalisate-he.arcinsys.de/hstad/d_4/245--1/hstad_d_4_nr_245--1_001.jpg` to `_233.jpg`; `_234.jpg` returns HTTP `404`).
- **Scope transcribed:** All `13` core microfilm spreads (`015-027`, ~`3500x2693` px, rotated upright as `*_L` / `*_R`), plus boundary leaves `001-005` and `028-030` (`frames.tsv`).

## Archival sweep and key hunt
- **`HStAD, D 4, 245/1` complete fascicle (`233/233` frames, 100% visually screened):** Frames `001-014`, `028-080`, and `081-233` (`153` remaining frames screened in Stage 05 across `7` 5x5 contact-sheet grids; `#203` holds the portrait sketch noted in the finding aid) are ordinary folded Early New High German Kurrent letters with black wax seals and dorsal addresses. No cover key sheet (*Personenschlüssel*), flyleaf, contemporary interlinear gloss, or additional cipher block exists outside spreads `015-027`.
- **`HStAD, D 4, 141/2` (`6/6` frames, *Alphabete und Chiffren einer Geheimschrift*, Georg II-Friedrich `1651-1658`):** All `6` frames downloaded and inspected. Frames `001-004` hold Cardinal Landgrave Friedrich's `1652` monoalphabetic graphic-sign letter alphabet with *Otiosa* (nulls); frames `005-006` hold a `1658` DUX-style letter cipher with 3-digit numerical nomenclator (`823`, `873`, etc.). Neither matches Sophie Eleonore's `1649` family cipher.
- **`HStAD, D 4, 239/1` (`257/257` frames, *Blätter mit Auflösung von Chiffren*, Landgraf Ludwig VI.):** All `257` frames downloaded and visually screened across `11` 5x5 contact-sheet grids (`001-257`). Frames `010-011` hold a `1640-1641` French diplomatic nomenclator (Torstenson, Cardinal-Infante Ferdinand, *la veuve de Cassel*) with `9` sovereign graphic signs that do not match Sophie Eleonore's `1649` family cipher; the rest of `239/1` holds architectural plans, printed pamphlets, financial ledgers, and Ludwig VI's *Annotationes* (`200-257`). Exhaustively checked (`257/257`): no key for `D 4, 245/1`.
- **Sibling key check (`targets/cobe1644`):** The `1644` Hesse-Darmstadt chancery key of `targets/cobe1644` (catalogue `#1635`) was tested by the maintainer at merge (PR `#1846`, 11 Dec 2026) and does not fit these words.
- **Cross-archive & literature search:** Arcinsys Hessen / Archivportal-D records for `D 4 Nr. 189-197` (Sophie Eleonore), `D 4 Nr. 245/2-3` (`21` and `5` frames live), `D 4 Nr. 254/3-258` (Ludwig VI), `HStA Dresden Loc. 08285/18` (`1639-40`, not digitised), DECODE, Cryptiana, Lasry `GL.htm`, HistoCrypt, and Cryptologia yielded no prior edition or key for `D 4, 245/1`.

## Chronological letter register (spreads `015-027`)
Microfilm spreads `015-027` all date from **1649**, written by Sophie Eleonore in Darmstadt to Ludwig VI during his stay at Gottorp (*a Gottorff*, 1649-1650 courtship of Maria Elisabeth of Holstein-Gottorp). Five letters carry embedded cipher:
- **`L01` (`22 Jan 1649`, `016_L`):** `14` graphic symbols (`SYM_02`, `SYM_06`, `SYM_08`, `SYM_09`, `SYM_10`, `SYM_11`, `SYM_12`, `SYM_14`, `SYM_16`); `0` letter-cipher words. War news (Swedish/French clash, Turenne, Erbach) and family matters.
- **`L02` (`7 Feb 1649`, `020_R` bottom & `020_L`):** `33` graphic symbols + `4` inline letter-cipher tokens (`ei2pk I cka2ik`, `kdggkligbf`). Ludwig's recovery, court correspondence, `[?SYM_04]` travelling to Strasbourg, Gotha postscript.
- **`L03` (`20 Feb 1649`, `015_L`):** `25` graphic symbols + `20` inline letter-cipher words (`uk2 Wgk 2u Wß ... 2g2ji8`). Gronau/Marshal letter, Darmstadt wedding invitation, `[?SYM_12]` illness, Homburg journey.
- **`L04` (`22 Feb 1649`, `021_L`):** `21` graphic symbols (including heart `SYM_16`) + `4` inline letter-cipher words (`2isk ciaggt sgcwig`, `Wdgriklig`). Reports a duel with Herr `[?Wdgriklig]` and family reactions.
- **`L05` (`30 Jul 1649`, `023_L`):** `12` graphic symbols + `7` inline letter-cipher words (`Wgh 2ds cggutig ilik dk ba2ik cahmg`). Household news, masked correspondence, prince captured on the Lower Rhine.
- **Clear letters in `015-027`:** `017_L` (`5 Jan 1649`), `018_L` (undated), `019_L` (verso fold), `022_L` (`31 Aug 1649`), `023_R` (`5 Jan 1649`), `024_L`/`027_L` (blank), `025_L`/`026_L` (duplicate shot of `8 Jan 1649`).

## Layer-2 inline letter-cipher cryptanalysis (`verify_letter_cipher_controls.py`)
Following the PR `#1846` review, all six inline letter-cipher regions in `015-027` were re-audited on 12x native zoom crops (`reports/stage05_letter_cipher_zoom_plate.png`), unifying the curved `2/z` glyph as `2` and joining L05's line-broken `cggutig` (`34` multi-character words plus single `I`, `151` characters, `25` distinct symbols, `IC = 0.07647`). Standalone `verify_letter_cipher_controls.py` reproduces the following calibrated results against `de-1640s` and `de.json.gz`:
- **Structural non-randomness (`1,000` shuffled permutations):** `12/34` multi-character words end in `k` (permuted mean `4.269`, sd `1.673`, max `10`; `z = +4.62`, `p = 0.0000`), and word-divided bijective SA scores `tot = 9.497` against `8` shuffled controls (`mean = 4.811`, `sd = 0.809`, `max = 6.106`; `z = +5.79`), confirming genuine German word-final/initial structure.
- **Pure 1-to-1 monoalphabetic German ruled out with proven solver power:** Four length-matched synthetic 1-to-1 German controls achieve `96.0%-100.0%` character recovery (`34/34` word hits, `tot = 22.81-23.88`, `lm = -2.558 to -2.881`), whereas the real ciphertext stalls at `tot = 9.497` (`22/34` short-word hits, `lm = -3.2519`, `0` coherent 6+ letter words) with `4` internal `gg` doubles (`kdggkligbf`, `2ggasß`, `ciaggt`, `cggutig`). Short-period Vigenere/Beaufort (`p = 2..6`, `lm = -4.63 to -5.85`), Caesar/Atbash (`lm = -5.44 to -5.72`), French (`fr-1600`), Latin (`la`), reversed-word German, and single-digraph `gg` models all fail to produce coherent prose.
- **Null-injected (*Otiosa*), digraph, and homophonic models underdetermined at `N = 151` chars:** While an evenly split 6-homophone table (`targets/cobe1644`, `30` slots) lowers `IC` to `~0.041` and recovers only `23.2%-54.3%` on synthetic controls (`tot = 6.14-9.27` vs real `9.932`), Layer 2's elevated `IC = 0.07647` (above Sophie Eleonore's own clear 1649 German `IC = 0.06540`), `12/34` word-final `k`, and `4` internal `gg` doubles point instead to asymmetric high-frequency *Otiosa* (nulls) + selective homophones/abbreviations (matching Hesse-Darmstadt *Otiosa* practice in `HStAD, D 4, 141/2`) compounded by Kurrent-influenced stroke conflation across `14` uncertain words on fair-quality microfilm scans. Case-sensitive (`W!=w`), learned 1-3 *Otiosa* null + 1-to-1, German digraph/syllable (`ch, sch, en, er, ck`), and word-reset/continuous Trithemius/Vigenere/Beaufort sweeps likewise yield `0` coherent 5+ letter words, leaving the key underdetermined without an archival key sheet (`0` further cipher passages exist across `233/233` frames).

## Canonical graphic-symbol inventory and 1649 prosopographical constraints (`SIGN-MAP.tsv`)
Across `L01-L05`, `105` graphic-symbol occurrences group conservatively into `16` canonical types (`SYM_01..SYM_16`), alongside `35` inline letter-cipher tokens (`140` total enciphered tokens, `50` distinct types in `cipher_tokens.txt`). All person signs remain open (zero speculative `key.tsv` entries); constrained 1649 Darmstadt-Gottorp dynastic hypotheses include:
- **`SYM_06` (triple bar `≡`, `2x` in `L01`):** Feminine singular person (`SYM_06 hatt ihre tochter`); candidate: Duchess Marie Elisabeth of Saxony (consort of Duke Friedrich III of Holstein-Gottorp and Sophie Eleonore's sister).
- **`SYM_02` (triple cross `+++`, `9x` in `L01, L02, L04, L05`):** Attributive/dignitary title or person (`des SYM_02 herrn`, `an SYM_02`, `gegen SYM_02`).
- **`SYM_01` (open square `□`, `6x` in `L02, L05`):** Active correspondent (`SYM_01 schreibt an SYM_10`, `SYM_01 hatt sehr große lust`).
- **`SYM_04` (asterisk `*`, `3x` in `L02, L03`):** Mobile person (`SYM_04 ist nach Straßburg gefahren`, `SYM_04 wird nun balt reisen`).
- **`SYM_07` (`B`, `11x`), `SYM_08` (`V/£`, `10x`), `SYM_09` (`T`, `12x`), `SYM_10` (`6/c`, `15x`), `SYM_13` (`S/d`, `9x`):** High-frequency court actors appearing as subjects of personal verbs and objects of `an`/`mit`.
- **`SYM_15` (`W`, `3x` in `L02`):** Associated with Gotha (`SYM_15 hatt SYM_09 mir gesandt nach Gotha geschickt`).
- **`SYM_16` (heart `♡` / `VV`, `2x` in `L01, L04`):** Personal actor (`SYM_16 ist auch nicht hier`); candidate for `♡` in `L04`: Maria Elisabeth of Holstein-Gottorp.

## Reading check (`docs/_check_reading.py --file reading.md`, verbatim)
```json
{
 "lang": "de",
 "coverage": 0.958,
 "shape": "reading",
 "sentences": 119,
 "clean": 74,
 "clean_share": 0.622,
 "words": 1428,
 "hole_rate": 0.143
}
```
Note: `reading.md` consists of clear Early New High German Kurrent prose with `140` unresolved inline cipher holes (`⟦[?...]⟧`), so the clean-sentence share reflects the interspersed clear German framing sentences rather than a decipherment.

## Transcription doubts
- `SYM_10` (`L01-L05`, looped `6` vs curved `c`) - read: `SYM_10`; checked: image (`015_L`, `020_L`, `021_L`), decode (n/a - no key), transcription; merged conservatively as one curved-hook class pending archival key confirmation.
- `SYM_16` (`L01` `016_L` `VV` vs `L04` `021_L` heart `♡`) - read: `SYM_16`; checked: image (`016_L`, `021_L`), decode (n/a - no key), transcription; may represent two distinct low-frequency signs.
- `L02` (`020_R` `ei2pk I cka2ik`, `020_L` `kdggkligbf`) - read: `ei2pk I cka2ik` and `kdggkligbf`; checked: image (12x zoom `layer2_zoom_01/02`), decode (n/a - no key), transcription; curved `2/z` unified as `2`, `Kggkltgbf` revised to `kdggkligbf`.
- `L03` (`015_L` right, 3-line letter cipher) - read: `uk2 Wgk 2u Wß dk ugkqgwk scidlstsm fsb idk Wibik Wgs 2a hdg kik doc 2ggasß Hoct 3ti2 Gjg 2g2ji8`; checked: image (12x zoom `layer2_zoom_03`), decode (n/a - no key), transcription; several lowercase `k`/`t` and `g`/`q` strokes remain approximate.
- `L05` (`023_L` `Wgh 2ds cggutig ilik dk ba2ik cahmg`) - read: `cggutig` joined across line break (`cggu` + `tig`, replacing earlier `cggug 41q`); checked: image (12x zoom `layer2_zoom_06`), decode (n/a - no key), transcription; faded ink on microfilm fold makes `cahmg` provisional.

## Remaining gaps
- Archival key (*Personenschlüssel* and letter-cipher table) for Sophie Eleonore's `1649` correspondence (`HStAD, D 4, 245/1`) - blocker: no-key-material; not present in `D 4, 245/1` (`233/233` frames), `D 4, 141/2` (`6/6` frames), or `D 4, 239/1` (`257/257` frames), and `targets/cobe1644` does not fit.
- Layer-2 inline letter cipher (`34` multi-char words, `151` chars, `25` distinct symbols) - blocker: too-short; pure 1-to-1 monoalphabetic German is ruled out with `96%-100%` synthetic recovery power, while homophonic/null-injected German (as in `targets/cobe1644`) is empirically underdetermined at `N = 151` chars (`23%-54%` synthetic recovery) and `0` further cipher passages exist in `D 4, 245/1` (`001-233`).
- `HStA Dresden, Loc. 08285/18` (Saxon copy of Hesse-Darmstadt cipher alphabet, `1639-40`) and Ludwig VI's outgoing replies / court diaries - blocker: needs-physical-access; not digitised online.

## Escalation
- [x] siblings: exhaustively screened `HStAD, D 4, 245/1` (`233/233` frames), `D 4, 239/1` (`257/257` frames), and `D 4, 141/2` (`6/6` frames), plus verified availability of `D 4, 245/2` (`21` frames) and `D 4, 245/3` (`5` frames).
- [x] clear-pages: transcribed all clear Early New High German Kurrent framing prose across `L01-L05` (`015-027`) and verified clear letters across `001-233` carry no decipherment.
- [x] known-keys: checked Cardinal Friedrich's `1652` graphic alphabet and `1658` DUX nomenclator in `D 4, 141/2`, `1640-1641` French nomenclator in `D 4, 239/1` (`010-011`), `targets/cobe1644` (`1644`), and `#531`/`#568`/`#2030`/`#2031` in `catalogue.json`.
- [x] print: searched DECODE, Cryptiana (Tomokiyo), Lasry `GL.htm`, HistoCrypt, Cryptologia, Arcinsys Hessen, and Archivportal-D for editions or studies of Sophie Eleonore's letters (none found).
- [x] key-rebuild: re-audited Layer 2 on 12x zooms and ran reproducible word-divided bijective SA + matched synthetic/shuffled controls (`verify_letter_cipher_controls.py`), ruling out pure 1-to-1 monoalphabetic German (`96%-100%` synthetic power) and demonstrating homophonic underdeterminacy at `N = 151` chars.
- [x] retry: re-checked all `16` canonical glyph classes and all `35` inline letter-cipher tokens on 12x upright native crops (`reports/glyph_atlas_plate.png`, `reports/stage05_letter_cipher_zoom_plate.png`).
