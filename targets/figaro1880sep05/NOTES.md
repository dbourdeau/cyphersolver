# Notes on figaro1880sep05 (Le Figaro, 1880-09-05, Catalogue #5569)

## Overview
Printed personal notice under the rubric `L. C. 15` in *Le Figaro* (1880-09-05), using the 1879–1880 L. C. 15 mixed-alphanumeric substitution table (`targets/figaro1879lc15`).

- Ciphertext (31 signs, 14 distinct): `6mh2m9609msmg93p5sys6m5s7mg9836`
- Mechanical output: `recletrstebentadmbmbrembientpar`
- Reading: Reç[u] let[tre]. R[e]ste b[i]en. T'ad[ore]. M. B. M. B. Rev[iens] bient[ôt] Par[is].

## Prior art
Reinhard (aureleindicia) published an unsegmented fragment ('recletrste bentadmmbrembien nt par') in Lectures partielles; Daniel Navarro Leiva documented the 5=m/v polyphony in the 1879-1880 L. C. 15 series.

## Transcription doubts
- `5` (`5sys` and `6m5`, `crops/notice_5569.jpg`) - read: `m` (`M. B. M. B.`) and `v` (`rev[iens]`); checked: image, decode; polyphonic `5 = m/v` is documented via `POLYPHONY` in `replay.py`, while `609m` (`rste`) and `smg` (`ben`) are telegraphic elisions for *reste* and *bien*.

## Escalation
1. **Unverified key entries**: None — all signs conform to the established 1879–1880 L. C. 15 table and its attested extensions.
2. **Unresolved spans**: None — 100% of printed signs are decoded.
3. **Unmarked emendations**: Zero (`docs/_replay.py figaro1880sep05 --check` reports `unmarked 0 (0.0%)`).
4. **Statistical control**: 5,000-trial French trigram permutation control against `lang/lexicons/fr.json.gz`.
5. **Visual verification**: Directly checked against Didier Müller's Gallica facsimile crop archived in `crops/notice_5569.jpg`.
6. **Prior art attribution**: Properly credited to Reinhard (`aureleindicia`), Didier Müller (`didier-muller`), Daniel Navarro Leiva (`daniel-navarro-leiva`), and `agp1p7` (`first_break: false`).
7. **Suggested follow-up**: Cross-check remaining 1880–1881 L. C. 15 notices in *Le Figaro* for additional occurrences of `r = h` and `5 = m/v`.
