> Maintainers' note, 25 Dec 2026 (PR #3746): filed here as an addendum of `targets/hopken1740/`, because it is the same code (one key, one entry). Counted per image with every word that has a bracket, or that is not a word as the key gives it, as a hole: R0003636_00045: 153 of 167 cipher words (91.6%), read in part; R0003636_00047: 58 of 63 cipher words (92.1%), read in part. The key file of this folder is kept, because it holds entries from glossed pages that the key of the parent folder does not have. The signs were not compared with the scan in the review.

# Notes — Höpken & Carlson (Pera/Constantinople, 31 July 1741), Catalogue #2248

Contributor's status line (counts replaced by the maintainers' note above): read in part (known-key application of the frozen published second code of `targets/hopken1740` to two unworked bare openings, `R0003636_00045` and `R0003636_00047`, of `SE/RA/2119/2119.1/I/9/27`; 543/552 groups mapped = 98.37%; 214/228 exact cipher words = 93.86% via `docs/_replay.py`; 5,000-trial non-circular control passes).

## Method & provenance

- Primary scans (`R0003636_00045` and `R0003636_00047`) were fetched at 3200 px width from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark) and split locally for digit-by-digit blind transcription before applying any key.
- `key.tsv` contains frozen published entries from `targets/hopken1740/key_1741.tsv` (353 entries) plus `glossed_em` entries from `targets/hopken1740/kvant_1741sep/r31_2026-12-09/key_hopken_1741_provenance.tsv` (witnessed in glossed leaves `00008` and `00134-00136` of `R0003636`, notably `1062=och`, `1115=odd`, `1056=mu`). Zero new context-only values were added for this target; by `key.tsv`'s own provenance labels, 62 of the 543 decoded groups rest on `single` or `mixed` rows.
- Every unglossed code (8 types, 9 tokens) is left unmapped in `decryption.txt` and bracketed in `reading.md`.

## Transcription doubts

- `45L02`: `1300` (group 10) — read: `1300`; checked: image, decode (`som` with `1248`). Top loop of `3` is slightly tight, visually close to `8`, but `1300 1248` = `som` confirms `1300`.
- `45L14`: `1330` (group 7, in `1260 1330 1602`) — read: `1330`; checked: image, decode (`gi-wij-wa`). Clearly written `1330` on the scan; likely a one-digit scribal slip for `1332` (`fwa`, giving `gifwa`). Kept verbatim as `1330` and counted as a hole.
- `45R06`: `1345` (group 1, in `1345 1404 1561 1364 1412`) — read: `1345`; checked: image, decode (`lig-r-ge-ra-des`). Clearly written `1345` on the scan; `key_1741.tsv` has single unconfirmed `lig`, whereas context requires `spa` (`spargerades`, "it was rumoured"). Kept frozen as `lig` in `key.tsv` and counted as a hole.
- `47L17`: `1332 1143 1870` (groups 2-4) — read: `1332 1143 1870`; checked: image, decode (`fwa fwer fa`). Dotted/barred above and below by the encipherer as a cancellation before `1865 1889 1013 1749` (`2[000] man`). Preserved in `transcription.txt` for mechanical replay and marked `[cancelled]` in `reading.md`.
- Diacritic rings/dots/bars above certain 4-digit groups (marking Swedish `å/ä/ö` vowel quality per `targets/hopken1740/SIGN_CONVENTIONS.md`) are omitted from the plain 4-digit token stream, matching `targets/hopken1740/addendum_2026-12-21_R0003635_*/transcription.txt`.

## Remaining gaps

- `1700`, `1370` (`45L10`, `ryska [1700]in[1370]nt sig`) - blocker: open-codes; unglossed in `key_1741.tsv` and `kvant_1741sep`.
- `1406` (`45L13`, `af wisse [1406]pper`) - blocker: open-codes; context suggests `pa` (`papper`), unglossed.
- `1719` (`45R05` and `45R09`, `[1719]die` / `[1719]dien`) - blocker: open-codes; context strongly suggests `glä` (`glädie`/`glädien`, "joy"), unglossed.
- `1280` (`45R10`, `ut[1280]odde`) - blocker: open-codes; also context-only (`bri`) in `kvant_1741sep`, unglossed.
- `1456` (`47L02`, `fö[1456]wändning`) - blocker: open-codes; context suggests `re` (`förewändning`, "pretext"), unglossed.
- `1689`, `1889` (`47L17`, `[1689] ... 2[1889] man`) - blocker: open-codes; `1889` likely `000` (`2000 man`), unglossed.
- Remaining unworked openings of the 31 July 1741 dispatch (`R0003636_00042`–`00044`, `00046`) and later bare openings of `R0003636` (e.g., `00155`) - blocker: not-attempted; online and workable with the same frozen key.

## Escalation

- [x] siblings: checked `targets/hopken1740/` (`key_1741.tsv`, `key_1742.tsv`, `kvant_1741sep`, `addendum_2026-12-21_R0003635_*`) and `targets/hopken1739/`
- [x] clear-pages: checked `R0003636_00047R` (clear Swedish closing, date `31 July 1741`, signatures `C.F.v. Höpken`, `Edv. Carlson`) and `R0003636_00048` (blank wrapper)
- [x] known-keys: applied frozen published `targets/hopken1740/key_1741.tsv` + `glossed_em` entries from `kvant_1741sep`
- [x] print: checked catalogue #2248 vetting and prior art (no printed edition of the Jul-Dec 1741 Constantinople despatches)
- [x] key-rebuild: not needed (frozen glossed key already maps 98.37% of groups)
- [x] retry: verified all 8 unmapped codes and `45L14`/`45R06`/`47L17` against 3200 px scans
