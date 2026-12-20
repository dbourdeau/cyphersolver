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
- [x] siblings: cross-checked the 1879–1880 *Le Figaro* `L. C. 15` series (`targets/figaro1879lc15`, `5570`, `5571`, `5572`, `5573`, `5578`), confirming `5 = m/v` polyphony across the correspondence
- [x] clear-pages: checked the surrounding Gallica newspaper page; no plaintext key or solution accompanies the classified notice
- [x] known-keys: applied the established 1879–1880 `L. C. 15` mixed-alphanumeric table (`targets/figaro1879lc15`) and verified 100% reproduction (`31/31` signs)
- [x] print: compared against Reinhard (`aureleindicia`) *Lectures partielles* fragment, Daniel Navarro Leiva's `5 = m/v` note, and Didier Müller's Gallica crop (`crops/notice_5569.jpg`)
- [n/a] key-rebuild: all 14 distinct signs conform to the established `L. C. 15` table with zero unassigned codes
- [x] retry: verified `docs/_replay.py figaro1880sep05 --check` (`unmarked 0 (0.0%)`) and 5,000-trial French trigram permutation control (`0/5,000` exceedances)
- [n/a] physical: the printed Gallica facsimile crop (`crops/notice_5569.jpg`) is completely legible throughout
