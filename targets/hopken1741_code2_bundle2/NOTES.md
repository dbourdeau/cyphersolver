# Notes — Höpken & Carlson Consolidated Bare Code 2 Spreads, Bundle 2 (`R0003635_00192`, `00198`, `00199`, `00200`, Cat. #2247)

Status: read in part (known-key application of the frozen published second code `origin/main:targets/hopken1740/key_1742.tsv` unchanged to 4 unworked, completely bare spreads of `R0003635`: `604/652` total cipher words exact = `92.64%` including `48` words containing unmapped open codes [`604/604` = `100.0%` of fully-mapped words and `1448/1448` = `100.0%` of mapped units with `52` open-code tokens and `0.0%` unmarked via `docs/_replay.py --check`]; `1448/1500` groups mapped = `96.53%`; deterministic 5,000-trial cross-boundary Swedish trigram control `z = +7.695`, `0/5,000` ties).

## Consolidation & Provenance

- Consolidated per repository policy into one multi-spread folder covering 4 unworked bare spreads: `R0003635_00192` (bare spread immediately preceding `origin/main`'s `00193`) and `R0003635_00198`, `00199`, `00200` (Despatch No. 8, `3/14 Mars 1741`, `Öfwer Venedig`, `ankommit d. 29 Maj 1741`).
- Adjacent leaves (`00194` blank, `00201–00203` bare continuation of Despatch No. 8, `00204` blank) were checked directly and contain no contemporary Stockholm chancery gloss.
- `key.tsv` is a byte-identical, BOM-free, pure-LF copy of `origin/main:targets/hopken1740/key_1742.tsv` (373 entries). By `key.tsv`'s own provenance labels, `108` of the `1448` decoded groups rest on `single` or `mixed` rows.
- Clear-only prose lines (`192L07-09`, `192L13`, `198S01`, `199L10-12`, `199R03-11`) are omitted from `transcription.txt` and noted explicitly there.

## Transcription doubts

- `200R05`: `1794 1315 1765 1561` (`ofordroge`) — read: `1794 1315 1765 1561`; checked: 3200 px scan, decode. The final suffix of `ofördröge[ligen]` at the right edge of `200R05` is cropped/faint and omitted rather than guessed.
- `192R09`: `1293 1408 1404` (`dlar`) — read: `1293 1408 1404`; checked: 3200 px scan, decode. Context suggests `råd` / `delar`; kept verbatim as `1293 1408 1404`.
- `200R15`: `1832 1551 1125 1242` (`princetalte`) — read: `1832 1551 1125 1242`; checked: 3200 px scan, decode. Literally decodes `princetalte` (likely intended as `bemälte`/`omtalte` or a code slip for `1832`); kept verbatim.
- Diacritic vowel marks above certain 4-digit groups (`å/ä/ö` per `targets/hopken1740/SIGN_CONVENTIONS.md`) are omitted from the plain 4-digit token stream, matching repository convention.

## Remaining gaps

- 40 unmapped code types (`52` tokens total, led by `1640` ×5, `1136` ×3, `1637` ×3, `1772` ×2, `1045` ×2, `1619` ×2, `1855` ×2) - blocker: open-codes absent from frozen `key_1742.tsv`; kept frozen and bracketed in `reading.md`.

## Escalation

- [x] print: transcribed directly from high-res Riksarkivet IIIF scans of `R0003635_00192` (3200 px), `00198` (2200 px portrait), `00199` (3200 px), and `00200` (3200 px) (SHA-256s in `sources.tsv`).
- [x] clear-pages: checked adjacent leaves `00194` and `00201–00204`; confirmed no contemporary chancery gloss exists.
- [x] known-keys: applied byte-identical `origin/main:targets/hopken1740/key_1742.tsv` unchanged; `replay.py` parses `reading.md` directly and passes `docs/_replay.py --check` with `0.0%` unmarked.
- [x] siblings: checked all `origin/main:targets/hopken1740/` spreads (`00109, 00147, 00157, 00193`) and PRs `#3809` (`00158`) and `#3910` (`00110, 00111, 00112, 00159`) to confirm zero overlap.
