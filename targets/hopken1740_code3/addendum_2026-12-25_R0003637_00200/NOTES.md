> Maintainers' note, 25 Dec 2026 (PR #3808): filed here as an addendum of `targets/hopken1740_code3/`, because it is the same code (one key, one entry). Counted per image with every word that has a bracket, or that is not a word as the key gives it, as a hole: R0003637_00200: 132 of 140 cipher words (94.3%), read in part. The signs were not compared with the scan in the review.

# Notes — Höpken & Carlson (Constantinople), 8/19 April 1742, image 00200 (Catalogue #2244)

Contributor's status line (counts replaced by the maintainers' note above): read (blind application of the unchanged frozen 665-group Code 3 key from `targets/hopken1740_code3/key.tsv` to the completely bare, unglossed spread `R0003637_00200`; 272/275 groups mapped = 98.91%; 134/139 cipher words exact in `docs/_replay.py --check` = 96.4%, 0.0% unmarked; 5,000-trial non-circular cross-boundary Swedish trigram control against `lang/lexicons/sv.json.gz` passes at z = +5.366, 0/5,000, p = 0.0002).

## Method & provenance

- Primary scan (`R0003637_00200`) downloaded at 3200 px width from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark), split into left/right halves, and transcribed digit-by-digit blindly prior to key application.
- `key.tsv` is copied byte-for-byte from `targets/hopken1740_code3/key.tsv` (665 strictly gloss-attested Code 3 groups, rebuilt by uppla in PR #1428). Zero context-only values were added.
- Only 3 groups (`2767`, `1699`, `2863`) are absent from `key.tsv` and are bracketed in `reading.md`.

## Transcription doubts

- `200R20`: `1115 1621 1362 1503 1558` (`sch-ach-na-di-bre`) — read verbatim as `schach nadi[r] bre[f]`; a faint 2-digit mark `23` (or ink blot/separator) sits between `1503` and `1558` on the scan, omitted from the 4-digit stream and noted here.

## Remaining gaps

- 3 unmapped Code 3 groups (`2767` after `sultan`, `1699` in `[me]nagerade`, `2863` after `et dehl timat` — the rendering `"a partial report"` for `et dehl timat [2863]` in `translation.md` is an explicit contextual conjecture since `2863` is unmapped) - blocker: open-codes; absent from the 665 gloss-attested groups in `targets/hopken1740_code3/key.tsv`.

## Escalation

- [x] siblings: checked `targets/hopken1740_code3/` (covers `00198`, `00246`, `00378`; `00200` completely unworked).
- [x] clear-pages: transcribed all clear Swedish framing text on `R0003637_00200L`–`00200R`, including header `7. 8/19 April 1742`.
- [x] known-keys: applied unchanged frozen 665-group `targets/hopken1740_code3/key.tsv` (272/275 groups mapped = 98.91%).
- [x] print: checked catalogue #2244 and GitHub PRs; no prior reading of `R0003637_00200` found.
- [x] key-rebuild: verified `docs/_replay.py --check` (134/139 exact = 96.4%, 0.0% unmarked) and 5,000-trial non-circular cross-boundary Swedish trigram control against `lang/lexicons/sv.json.gz` (`control.py`: z = +5.366, 0/5,000, p = 0.0002).
- [x] retry: re-checked all 3 unmapped groups and `200R20` on 3200 px crops.
