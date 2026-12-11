# Landgravine Sophie Eleonore of Hesse-Darmstadt to Landgrave Ludwig VI (`HStAD, D 4, 245/1`, `1649`)

Status: in progress. Full diplomatic transcription, canonical graphic-symbol atlas (`SYM_01..SYM_16`, `105` graphic tokens plus `36` inline letter-cipher words across `5` dated `1649` letters in microfilm spreads `015-027`), and archival key hunt (`HStAD, D 4, 245/1`, `141/2`, `239/1`) contributed by `impossiblebearclaw`. No key sheet was found; all cipher tokens remain unresolved (`outcome.class: "not read"` in `profile.json`, per repository schema).

Catalogue `#2028` (`sophie1644`).

## Source
- **Repository & Shelfmark:** Hessisches Staatsarchiv Darmstadt (`HStAD`), Bestand `D 4` (*Großherzoglich-Hessisches Haus- und Familienarchiv*), `Nr. 245/1`, *Briefe der Landgräfin Sophie Eleonore, Gemahlin Georgs II., an ihren Sohn Ludwig VI. (220 Briefe)*, `1644-1670`.
- **Arcinsys Hessen:** `https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=2406030` (`233` digital frames live at `https://digitalisate-he.arcinsys.de/hstad/d_4/245--1/hstad_d_4_nr_245--1_001.jpg` to `_233.jpg`; `_234.jpg` returns HTTP `404`).
- **Scope transcribed:** All `13` core microfilm spreads (`015-027`, ~`3500x2693` px, rotated upright as `*_L` / `*_R`), plus boundary leaves `001-005` and `028-030` (`frames.tsv`).

## Archival sweep and key hunt
- **`HStAD, D 4, 245/1` boundaries (`001-005`, `028-030`):** Directly inspected via contact sheet; all boundary leaves are folded Early New High German Kurrent letters with black wax seals and dorsal addresses. No cover key sheet (*Personenschlüssel*), flyleaf, or contemporary interlinear gloss appears in `001-005` or `015-030`.
- **`HStAD, D 4, 141/2` (`6` frames, *Alphabete und Chiffren einer Geheimschrift*, Georg II-Friedrich `1651-1658`):** All `6` frames downloaded and inspected. Frames `001-004` hold Cardinal Landgrave Friedrich's `1652` monoalphabetic graphic-sign letter alphabet with *Otiosa* (nulls); frames `005-006` hold a `1658` DUX-style letter cipher with 3-digit numerical nomenclator (`823`, `873`, etc.). Neither matches Sophie Eleonore's `1649` *Personenverschlüsselung* + inline letter-cipher system.
- **`HStAD, D 4, 239/1` (`257/257` frames, *Blätter mit Auflösung von Chiffren*, Landgraf Ludwig VI.):** All `257` frames downloaded and visually screened across `11` 5x5 contact-sheet grids (`001-257`). Frames `010-011` hold a `1640-1641` French diplomatic nomenclator (Torstenson, Cardinal-Infante Ferdinand, *la veuve de Cassel*) with `9` sovereign graphic signs that do not match Sophie Eleonore's `1649` family cipher; the rest of `239/1` holds architectural plans, printed pamphlets, financial ledgers, and Ludwig VI's *Annotationes* (`200-257`). Exhaustively checked (`257/257`): no key for `D 4, 245/1`.
- **Extended `HStAD, D 4, 245/1` screening (`006-014` and `031-080`):** `59` additional frames downloaded and visually screened across `3` contact sheets; all are ordinary folded Kurrent letters with no key sheet or dense Layer-2 letter-cipher blocks.
- **Cross-archive & literature search:** Arcinsys Hessen / Archivportal-D records for `D 4 Nr. 189-197` (Sophie Eleonore), `D 4 Nr. 245/2-3` (`21` and `5` frames live), `D 4 Nr. 254/3-258` (Ludwig VI), `HStA Dresden Loc. 08285/18` (`1639-40`, not digitised), DECODE, Cryptiana, Lasry `GL.htm`, HistoCrypt, and Cryptologia yielded no prior edition or key for `D 4, 245/1`.

## Chronological letter register (spreads `015-027`)
Microfilm spreads `015-027` all date from **1649**, written by Sophie Eleonore in Darmstadt to Ludwig VI during his stay at Gottorp (*a Gottorff*, 1649-1650 courtship of Maria Elisabeth of Holstein-Gottorp). Five letters carry embedded cipher:
- **`L01` (`22 Jan 1649`, `016_L`):** `14` graphic symbols (`SYM_02`, `SYM_06`, `SYM_08`, `SYM_09`, `SYM_10`, `SYM_11`, `SYM_12`, `SYM_14`, `SYM_16`); `0` letter-cipher words. War news (Swedish/French clash, Turenne, Erbach) and family matters.
- **`L02` (`7 Feb 1649`, `020_R` bottom & `020_L`):** `33` graphic symbols + `4` inline letter-cipher words (`eizpk I ckazik`, `Kggkltgbf`). Ludwig's recovery, court correspondence, `[?SYM_04]` travelling to Strasbourg, Gotha postscript.
- **`L03` (`20 Feb 1649`, `015_L`):** `25` graphic symbols + `20` inline letter-cipher words (`uer Wgk u Wß ... zgzji8`). Gronau/Marshal letter, Darmstadt wedding invitation, `[?SYM_12]` illness, Homburg journey.
- **`L04` (`22 Feb 1649`, `021_L`):** `21` graphic symbols (including heart `SYM_16`) + `4` inline letter-cipher words (`zisk ciaggt sgcwig`, `Wdgriklig`). Reports a duel with Herr `[?Wdgriklig]` and family reactions.
- **`L05` (`30 Jul 1649`, `023_L`):** `12` graphic symbols + `8` inline letter-cipher words (`Wgh zds cggug 41q ilik dk bazik cahmg`). Household news, masked correspondence, prince captured on the Lower Rhine.
- **Clear letters in `015-027`:** `017_L` (`5 Jan 1649`), `018_L` (undated), `019_L` (verso fold), `022_L` (`31 Aug 1649`), `023_R` (`5 Jan 1649`), `024_L`/`027_L` (blank), `025_L`/`026_L` (duplicate shot of `8 Jan 1649`).

## Canonical graphic-symbol inventory and prosopographical constraints (`SIGN-MAP.tsv`)
Across `L01-L05`, `105` graphic-symbol occurrences group conservatively into `16` canonical types (`SYM_01..SYM_16`), alongside `36` inline letter-cipher words (`141` total enciphered tokens, `50` distinct types in `cipher_tokens.txt`). Key morphosyntactic constraints:
- **`SYM_06` (triple bar `≡`, `2x` in `L01`):** Feminine singular person (`SYM_06 hatt ihre tochter`).
- **`SYM_02` (triple cross `+++`, `9x` in `L01, L02, L04, L05`):** Attributive/dignitary title or person (`des SYM_02 herrn`, `an SYM_02`, `gegen SYM_02`).
- **`SYM_01` (open square `□`, `6x` in `L02, L05`):** Active correspondent (`SYM_01 schreibt an SYM_10`, `SYM_01 hatt sehr große lust`).
- **`SYM_04` (asterisk `*`, `3x` in `L02, L03`):** Mobile person (`SYM_04 ist nach Straßburg gefahren`, `SYM_04 wird nun balt reisen`).
- **`SYM_07` (`B`, `11x`), `SYM_08` (`V/£`, `10x`), `SYM_09` (`T`, `12x`), `SYM_10` (`6/c`, `15x`), `SYM_13` (`S/d`, `9x`):** High-frequency court actors appearing as subjects of personal verbs and objects of `an`/`mit`.
- **`SYM_16` (heart `♡` / `VV`, `2x` in `L01, L04`):** Personal actor (`SYM_16 ist auch nicht hier`).

## Transcription doubts
- `SYM_10` (`L01-L05`, looped `6` vs curved `c`) - read: `SYM_10`; checked: image (`015_L`, `020_L`, `021_L`), decode (n/a - no key), transcription; merged conservatively as one curved-hook class pending archival key confirmation.
- `SYM_16` (`L01` `016_L` `VV` vs `L04` `021_L` heart `♡`) - read: `SYM_16`; checked: image (`016_L`, `021_L`), decode (n/a - no key), transcription; may represent two distinct low-frequency signs.
- `L03` (`015_L` right, 3-line letter cipher `uer Wgk ... zgzji8`) - read: `uer Wgk u Wß dk ugkqgwk scielst.sm. fsb ick. Wibik Wgs u hdg kik doe zggasß Hoot 3ti2 Gjg zgzji8`; checked: image (`015_L` upright crop), decode (n/a - no key), transcription; several lowercase `k`/`t` and `g`/`q` strokes in Kurrent-influenced Latin script remain approximate.
- `L02` (`020_R` bottom `eizpk I ckazik`) and `L05` (`023_L` `Wgh zds cggug 41q ilik dk bazik cahmg`) - read: as transcribed; checked: image (`020_R`, `023_L`), decode (n/a - no key), transcription; faded ink on microfilm fold makes `41q` and `cahmg` provisional.

## Remaining gaps
- Archival key (*Personenschlüssel* and letter-cipher table) for Sophie Eleonore's `1649` correspondence (`HStAD, D 4, 245/1`) - blocker: no-key-material; not present in `D 4, 245/1` (`001-080`), `D 4, 141/2` (`6/6`), or `D 4, 239/1` (`257/257`, exhaustively checked).
- Layer-2 inline letter cipher (`36` words, about `145` letters, word-divided, Latin letters and figures) - blocker: workable; not yet attacked from the ciphertext. A word-divided simple substitution of this length in German, with the clear text around it, is usually enough for a key rebuild (review of PR #1846, 11 Dec 2026). The reviewer tried the 1644 Hesse-Darmstadt chancery key of `targets/cobe1644` (catalogue 1635) on these words: it does not fit.
- Remaining `153` frames (`081-233`) of `HStAD, D 4, 245/1` - blocker: workable; online on Arcinsys Hessen (`001-080` already screened).
- `HStA Dresden, Loc. 08285/18` (Saxon copy of Hesse-Darmstadt cipher alphabet, `1639-40`) and Ludwig VI's outgoing replies / court diaries - blocker: needs-physical-access; not digitised online.

## Escalation
- [x] siblings: exhaustively screened `HStAD, D 4, 239/1` (`257/257` frames), `D 4, 141/2` (`6/6` frames), and `D 4, 245/1` (`001-080`, `80` frames), plus verified availability of `D 4, 245/2` (`21` frames) and `D 4, 245/3` (`5` frames).
- [x] clear-pages: transcribed all clear Early New High German Kurrent framing prose across `L01-L05` (`015-027`) and verified clear letters (`017`, `018`, `022`, `023_R`, `025/026`) carry no decipherment.
- [x] known-keys: checked Cardinal Friedrich's `1652` graphic alphabet and `1658` DUX nomenclator in `D 4, 141/2` (no structural match); checked `#531`, `#568`, `#2030`, `#2031` in `catalogue.json`.
- [x] print: searched DECODE, Cryptiana (Tomokiyo), Lasry `GL.htm`, HistoCrypt, Cryptologia, Arcinsys Hessen, and Archivportal-D for editions or studies of Sophie Eleonore's letters (none found).
- [ ] key-rebuild (open, see Remaining gaps): `105` standalone person/word ideograms across `16` types and `36` scattered letter-cipher words lack an archival key or sufficient ciphertext length for ciphertext-only key recovery.
- [x] retry: re-checked all `16` canonical glyph classes and all inline letter-cipher spans on upright contrast-enhanced native crops (`reports/glyph_atlas_plate.png`, `reports/kurrent_audit_plate.png`).
