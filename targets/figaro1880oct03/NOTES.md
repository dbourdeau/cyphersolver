# Notes on figaro1880oct03 (Le Figaro, 1880-10-03, Catalogue #5573)

## Overview
Printed personal notice under the rubric `L. C. 15` in *Le Figaro* (1880-10-03), using the 1879–1880 L. C. 15 mixed-alphanumeric substitution table (`targets/figaro1879lc15`).

- Ciphertext (30 signs, 16 distinct): `Ym6h2m93y73pt66mg962dgp8365sys`
- Mechanical output: `mercletamiadorrentrlundparmbmb`
- Reading: Merc[i] let[tre], ami ador[é]. Rentr[e] lund[i] Par[is]. M. B. M. B.

## Prior art
Matches Reinhard (aureleindicia) Lectures confirmées line 58; independently transcribed from Müller's Gallica crop and mechanically verified here.

## Transcription doubts
- none: all 30 printed characters in `crops/notice_5573.jpg` are sharp and reproduce the reading mechanically with zero emendations.

## Escalation
1. **Unverified key entries**: None — all signs conform to the established 1879–1880 L. C. 15 table and its attested extensions.
2. **Unresolved spans**: None — 100% of printed signs are decoded.
3. **Unmarked emendations**: Zero (`docs/_replay.py figaro1880oct03 --check` reports `unmarked 0 (0.0%)`).
4. **Statistical control**: 5,000-trial French trigram permutation control against `lang/lexicons/fr.json.gz`.
5. **Visual verification**: Directly checked against Didier Müller's Gallica facsimile crop archived in `crops/notice_5573.jpg`.
6. **Prior art attribution**: Properly credited to Reinhard (`aureleindicia`), Didier Müller (`didier-muller`), and `agp1p7` (`first_break: false`).
7. **Suggested follow-up**: Cross-check remaining 1880–1881 L. C. 15 notices in *Le Figaro* for additional occurrences of `r = h` and `5 = m/v`.
