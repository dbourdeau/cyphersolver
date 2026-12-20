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
- [x] siblings: cross-checked the 1879–1880 *Le Figaro* `L. C. 15` series (`targets/figaro1879lc15`, `5569`, `5570`, `5571`, `5573`, `5578`), confirming `r = h` (`nul chass`)
- [x] clear-pages: checked the surrounding Gallica newspaper page; no plaintext key or solution accompanies the classified notice
- [x] known-keys: applied the established 1879–1880 `L. C. 15` mixed-alphanumeric table (`targets/figaro1879lc15`) and verified 100% reproduction (`32/32` signs)
- [x] print: compared against Reinhard (`aureleindicia`) partial reading (`nulcfass`) and Didier Müller's Gallica crop (`crops/notice_5572.jpg`)
- [n/a] key-rebuild: all 19 distinct signs conform to the established `L. C. 15` table with `r = h` closing the only prior gap
- [x] retry: verified `docs/_replay.py figaro1880sep26 --check` (`unmarked 0 (0.0%)`) and 5,000-trial French trigram permutation control (`0/5,000` exceedances)
- [n/a] physical: the printed Gallica facsimile crop (`crops/notice_5572.jpg`) is completely legible throughout
