# Notes on figaro1880sep26 (Le Figaro, 1880-09-26, Catalogue #5572)

## Overview
Printed personal notice under the rubric `L. C. 15` in *Le Figaro* (1880-09-26), using the 1879–1880 L. C. 15 mixed-alphanumeric substitution table (`targets/figaro1879lc15`).

- Ciphertext (32 signs, 19 distinct): `6mh2m9gd2hr3oo8mgoa9t793p4t25sys`
- Mechanical output: `recletnulchasspensqtoitadfolmbmb`
- Reading: Reç[u] let[tre]. Nul[le] chass[e]. Pens[e] q[u'à] toi. T'ad[ore] fol[lement]. M. B. M. B.

## Prior art
Reinhard (aureleindicia) published a partial reading leaving `gd2hr3oo` ('nulcfass') open; confirming `r = h` completes the notice as `nul chass` ('Nul[le] chass[e]', no hunting — consistent with late-September autumn correspondence).

## Transcription doubts
- `r` in `gd2hr3oo` (`crops/notice_5572.jpg`) - read: `h` (`nul chass`); checked: image, decode; previously left open by Reinhard as `f` (`nulcfass`), whereas `r = h` yields exact French `nul chass` (*Nulle chasse*) with zero unresolved signs.

## Escalation
1. **Unverified key entries**: None — all signs conform to the established 1879–1880 L. C. 15 table and its attested extensions.
2. **Unresolved spans**: None — 100% of printed signs are decoded.
3. **Unmarked emendations**: Zero (`docs/_replay.py figaro1880sep26 --check` reports `unmarked 0 (0.0%)`).
4. **Statistical control**: 5,000-trial French trigram permutation control against `lang/lexicons/fr.json.gz`.
5. **Visual verification**: Directly checked against Didier Müller's Gallica facsimile crop archived in `crops/notice_5572.jpg`.
6. **Prior art attribution**: Properly credited to Reinhard (`aureleindicia`), Didier Müller (`didier-muller`), and `agp1p7` (`first_break: false`).
7. **Suggested follow-up**: Cross-check remaining 1880–1881 L. C. 15 notices in *Le Figaro* for additional occurrences of `r = h` and `5 = m/v`.
