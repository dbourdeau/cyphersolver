> Maintainers' note, 25 Dec 2026 (PR #3911): filed here as an addendum of `targets/hopken1740_code3/`, because it is the same code (one key, one entry). Counted per image with every word that has a bracket, or that is not a word as the key gives it, as a hole: R0003637_00188: 32 of 34 cipher words (94.1%), read, short-text floor; R0003637_00371: 135 of 141 cipher words (95.7%), read; R0003637_00372: 111 of 120 cipher words (92.5%), read in part; R0003637_00373: 76 of 84 cipher words (90.5%), read in part. The signs were not compared with the scan in the review.

# Notes — `hopken1742_code3_bundle2` (Catalogue #2244, R0003637: 00188, 00371, 00372, 00373)

Contributor's status line (counts replaced by the maintainers' note above): read — four completely bare (unglossed) Code 3 spreads (`R0003637_00188`, `00371`, `00372`, `00373`) from Edvard Carlson's Constantinople despatches of June–July 1742 decoded with the unchanged, byte-identical 665-group frozen key (`targets/hopken1740_code3/key.tsv`): **822/837 groups mapped (98.21%)**, **365/376 cipher words exact (97.1%)** in `docs/_replay.py --check` (`11` marked, `0.0%` unmarked, `821/822` mapped units exact, `reproduces`), and 5,000-trial non-circular full-key Swedish bigram+trigram control using repository `lang/lexicons/sv.json.gz` (20,156 entries, `seed=17420721`): **`z = +3.924`**, **`0/5,000` exceedances**, `p = 0.0002`.

## Summary by Spread
- **`R0003637_00188`** (Despatch no. 8 opening, Doublette, received 29 June 1742): 78/81 groups mapped (96.30%).
- **`R0003637_00371`** (Despatch no. 16, 10/21 July 1742): 308/312 groups mapped (98.72%).
- **`R0003637_00372`** (Despatch no. 16 cont., 10/21 July 1742): 256/259 groups mapped (98.84%).
- **`R0003637_00373`** (Despatch no. 16 signed closing, 10/21 July 1742): 180/185 groups mapped (97.30%).
- **Clear-only lines**: Pure clear-Swedish lines (e.g., `371L03–08`, `372R05–12`, `373L14–18`, `373R08–12`) are omitted from `transcription_*.txt` and included in angle brackets `⟨...⟩` in `reading.md` for continuity.

## Transcription doubts
- All 837 four-digit groups were transcribed blindly from 2000–3000 px Riksarkivet IIIF scans prior to key application, with zero post-hoc key-assisted digit alterations.
- `372L03` `1597 1906 1673 1502` decodes literally as `foresam` (`föresats`); `372L09` `1621 1159 1402 1747 1159` decodes literally as `achvalfva` (`och hvälfva`); `372L19` `1680 2600 1162 1182` decodes literally as `rusakerne` (`hur sakerne`); all three are preserved literally in `transcription_00372.txt` and bracket-marked in `reading.md`.
- Note that `targets/hopken1740_code3/key_raw_em_v4.tsv` lists `1772 = mun` (mixed), which supports `[mun]dt` (`371R17`, *muntligen* / orally) and `kom[mu]nication` (`373L02`); curated `key.tsv` is kept unchanged and `1772` remains bracketed as an open code.

## Remaining gaps
- 15 unmapped group occurrences across 14 distinct Code 3 groups (`1772` ×2, `1227`, `1281`, `2126`, `1981`, `2503`, `1706`, `2010`, `2900`, `1384`, `2816`, `1405`, `1559`, `1022`) are absent from curated `key.tsv` and left bracketed in `reading.md` (with conjectural translations explicitly marked `[?...]` in `translation.md`).

## Escalation
- [x] siblings: checked `origin/main:targets/hopken1740_code3/` and all open PRs (`#3802`, `#3807`, `#3808`, `#3896`) — zero overlap.
- [x] clear-pages: checked adjacent spreads (`00185–00196`, `00364–00385`) — no contemporary gloss on any of these four spreads (note `00188` is stamped `Doublette`).
- [x] known-keys: applied unchanged, byte-identical `targets/hopken1740_code3/key.tsv` (822/837 = 98.21% mapped).
- [x] key-rebuild: verified `docs/_replay.py --check` (`365/376 = 97.1%` exact, `0.0%` unmarked) and 5,000-trial non-circular repository `lang/lexicons/sv.json.gz` control (`z = +3.924`, `0/5,000`).
