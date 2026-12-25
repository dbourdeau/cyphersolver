> Maintainers' note, 25 Dec 2026 (PR #3812): filed here as an addendum of `targets/hopken1740/`, because it is the same code (one key, one entry). Counted per image with every word that has a bracket, or that is not a word as the key gives it, as a hole: R0003628_00054: 94 of 101 cipher words (93.1%), read in part. The key file of this folder is kept, because it holds entries from glossed pages that the key of the parent folder does not have. The signs were not compared with the scan in the review.

# Notes — Höpken & Carlson (Pera/Constantinople), 29 January / 9 February 1740, image 00054 (Catalogue #2246)

Contributor's status line (counts replaced by the maintainers' note above): read in part (recount on `R0003628_00054` after incorporating `addendum_image53` values `1047=bre`, `1383=i`, `key_1742.tsv` `1159=gen`, and two scan corrections `1778`/`1432`; **229/234 groups mapped = 97.86%**; **95/101 cipher words exact = 94.1%** in `docs/_replay.py --check`, `0.0%` unmarked; 5,000-trial non-circular control using repository `lang/lexicons/sv.json.gz` passes at `z = +3.959`, `0/5,000`, `p = 0.0002`). Note that contemporary Stockholm chancery Swedish glosses for this exact spread survive on duplicate image **`R0003628_00051`** (`method: "existing decipherment"`, `first_break: false`).

## Method & provenance

- Primary bare spread (`R0003628_00054`) was downloaded from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark) and transcribed blindly prior to key lookup; following `@bdudout`'s review, duplicate image **`R0003628_00051`** (continuation of `gloss50` on image `50`) was downloaded and verified to carry the contemporary 1740 chancery Swedish gloss for this entire closing spread.
- `key.tsv` is based on `targets/hopken1740/key_1742.tsv`, incorporating two values already attested in `targets/hopken1740/addendum_image53/gloss50` (`1047 = bre`, `1383 = i`) and selecting `1159 = gen` (attested `gen:5` in `key_1742.tsv` and confirmed on `00051` in `ingenting`, `ingen`, `lägenhet`, `wägen`). Note that moving from the initial blind pass (`87/101 = 86.1%`) to `95/101 = 94.1%` is a recount on an already-scored page, not a new blind test.
- The 5 remaining unmapped groups (`1068` in `myndig[heten]`, `1539 1730` in `[swen][sk]`, `1306` in `[commerce]`, `1894` in `sä[kra]`) are kept unmapped in `key.tsv` and bracketed in `reading.md` using the `R0003628_00051` glosses (correcting the earlier blind guesses `[vice]` -> `[swen][sk]` and `[handel]` -> `[commerce]`, and `cri[meen]` -> `cri[m]`).

## High-zoom scan re-check of the 3 flagged one-digit-away groups (`R0003628_00054` & `00051`)

- **`54L01` (`1776` -> `1778` `con`)**: High-zoom crop of `R0003628_00054` clearly shows **`1778`** (figure-8 loop matching `1282`/`1800` below, and confirmed on `00051`). Updated to `1778`.
- **`54L14` (`1482` -> `1432` `al`)**: High-zoom crop of `R0003628_00054` clearly shows **`1432`** (open-left `3` matching `1330` and `1372`, and confirmed on `00051`). Updated to `1432`.
- **`54L02` (`1068` vs `1088` `het`)**: High-zoom crops of **BOTH `R0003628_00054` and `R0003628_00051`** clearly show **`1068`** (unmistakable `6` matching `1602`/`1665`, glossed `myndigheten` on `00051`). Kept literally as `1068` in `transcription.txt` and bracketed as `myndig[1068: heten]`.

## Transcription doubts

- Diacritic rings/dots above certain 4-digit groups (marking Swedish `å/ä/ö` vowel quality) are omitted from the plain 4-digit token stream, matching `targets/hopken1740/SIGN_CONVENTIONS.md`.
- `54L03`: `1655 1252 1870 1645 1800` (`en-te-fa-tt-ar`) — read: `[en][t]efattar` (`befattar`; encipherer wrote `1655 1252` on both `00054` and `00051`, glossed `befattar` on `00051`).

## Remaining gaps

- 5 open second-code groups (`1068` = `heten`, `1539 1730` = `swen-sk`, `1306` = `commerce`, `1894` = `kra`) remain unmapped in `key.tsv` (glossed on `R0003628_00051`, left bracketed here to preserve `key_1742.tsv` + `addendum_image53` provenance).

## Escalation

- [x] siblings: checked `targets/hopken1740/addendum_image53/` (`gloss50`) and downloaded `R0003628_00051` (confirmed contemporary chancery Swedish gloss for image 54).
- [x] clear-pages: transcribed all clear Swedish framing text, signatures `C.F.v. Höpken, E. Carlson`, and date `Pera i Constantinopel d. 29 Jan / 9 Febr. 1740`.
- [x] known-keys: applied `targets/hopken1740/key_1742.tsv` + `addendum_image53` values (`229/234` groups mapped = `97.86%`).
- [x] key-rebuild: verified `docs/_replay.py --check` (`95/101` = `94.1%`, `0.0%` unmarked) and 5,000-trial non-circular control using repository `lang/lexicons/sv.json.gz` (`z = +3.959`, `0/5,000`).
- [x] retry: re-checked all three one-digit-away groups on high-zoom crops of `00054` and `00051`.
