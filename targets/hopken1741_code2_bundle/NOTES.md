# Notes — Höpken & Carlson Consolidated Bare Code 2 Spreads (`R0003635_00110`, `00111`, `00112`, `00159`, Cat. #2247)

Status: read in part (known-key application of the frozen published second code `origin/main:targets/hopken1740/key_1742.tsv` unchanged to 4 unworked, completely bare spreads of `R0003635`: `366/402` total cipher words exact = `91.04%` including `36` words containing unmapped open codes [`366/366` = `100.0%` of fully-mapped words and `900/900` = `100.0%` of mapped units with `36` open-code tokens and `0.0%` unmarked via `docs/_replay.py --check`]; `900/936` groups mapped = `96.15%`; deterministic 5,000-trial cross-boundary Swedish trigram control `z = +7.173`, `0/5,000` ties).

## Consolidation & Provenance

- Consolidated per repository policy into one multi-spread folder covering all 4 unworked bare spreads: `R0003635_00110`, `00111`, `00112` (Despatch No. 5, `Pera i Constantinople d. 14/25 febr: 1741`, continuing `origin/main`'s `00109`) and `R0003635_00159` (`Pera i Constantinople d. 21 febr / 4 Martz 1741`, closing PR `#3809`'s `00158`).
- Adjacent leaves (`00108`, `00113–00114` bare *Doublette*, `00160` blank) were checked directly and contain no contemporary Stockholm chancery gloss.
- `key.tsv` is a byte-identical, BOM-free, pure-LF copy of `origin/main:targets/hopken1740/key_1742.tsv` (373 entries). By `key.tsv`'s own provenance labels, `68` of the `900` decoded groups rest on `single` or `mixed` rows.
- Clear-only prose lines (`110L13-19`, `110R01-18`, `111L03-08`, `112L04`, `112L11-16`, `112R11-16`, `159L01-17`, `159R05-12`) are omitted from `transcription.txt` and noted explicitly there.

## Transcription doubts

- `111R09`: `1530` (in `1551 1530 1532`) — read: `1530`; checked: 3200 px scan, decode. Ink clearly shows `1530` (possibly a scribal slip for `1532` `la` in `talat`); kept verbatim as `1530` and left unmapped.
- `112L07`: `1139` (in `1139 1088`) — read: `1139`; checked: 3200 px scan, decode. Ink shows `1139` (context suggests `belägenhets`, where `1159 = gen` in `key_1742.tsv`); kept verbatim as `1139` and left unmapped.
- `110L08`: `1316 1703` (`sa va`) — read: `1316 1703`; checked: image, decode. Marked in `reading.md`.
- Diacritic vowel marks above certain 4-digit groups (`å/ä/ö` per `targets/hopken1740/SIGN_CONVENTIONS.md`) are omitted from the plain 4-digit token stream, matching repository convention.

## Remaining gaps

- 24 unmapped code types (`36` tokens total, led by `1508` ×7 and `1476` ×6 — likely the Ottoman title *Reis Effendi* — plus `1056` ×2 attested as `mu` in `kvant_1741sep` but absent from `key_1742.tsv`) - blocker: open-codes; kept frozen and bracketed in `reading.md`.

## Escalation

- [x] print: transcribed directly from 3200 px Riksarkivet IIIF scans of `R0003635_00110`, `00111`, `00112`, and `00159` (SHA-256s in `sources.tsv`).
- [x] clear-pages: checked adjacent leaves `00108`, `00113–00114`, and `00160`; confirmed no contemporary chancery gloss exists.
- [x] known-keys: applied byte-identical `origin/main:targets/hopken1740/key_1742.tsv` unchanged; `replay.py` parses `reading.md` directly and passes `docs/_replay.py --check` with `0.0%` unmarked.
- [x] siblings: checked all `origin/main:targets/hopken1740/` spreads (`00109, 00147, 00157, 00193`) and open PR `#3809` (`00158`) to confirm zero overlap.
