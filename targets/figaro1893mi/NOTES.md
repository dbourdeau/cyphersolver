# Le Figaro MI personal cipher notices (1893, cat. 6088 & 6090)

Status: read in part (13/23 words = 56.5% exact in mechanical replay, 10 marked telegraphic abbreviations and compositor slips; first break).

## Overview
- **Cipher system**: Zero-free-parameter hybrid substitution recovered jointly from `#6088` (1893-09-14) and `#6090` (1893-10-04):
  - Letters `a..r` undergo a reciprocal involution `a..r <-> r..a` (`C + P = 17`, with uppercase `B` consistently printed for `q`).
  - Letters `r..z` are encoded by a 27-complement numeric tail `9=r, 8=s, 7=t, 6=u, 5=v, 4=w, 3=x, 2=y, 1=z` (so `r` has two homophones: `a` and `9`).
- **Statistical controls**: 5,000-trial random key permutation controls against the French lexicon pass with **0/5,000 exceedances** (`#6088`: `z = 7.56`; `#6090`: `z = 6.55`).

## Notices
| Cat. | Date | Crop (SHA-256) | Replay (words) | Control | Reading |
|---|---|---|---|---|---|
| `#6088` | 1893-09-14 | `18930914-MI.jpg` (`5c231c586fccc075…`) | 9/16 exact (7 marked) | z = 7.56 (0/5,000) | *T'embrasse de la tête aux pieds, avec long arrêt à deux stations qui me manquent beaucoup.* |
| `#6090` | 1893-10-04 | `18931004-MI.jpg` (`8f569bff69fc937c…`) | 4/7 exact (3 marked) | z = 6.55 (0/5,000) | *Navré, étant seul jusqu'à samedi, {siquid}, [mardi], non.* |

## Transcription doubts
- **#6088 `763` (`tux` -> `[aux]`)**: Printed `7` (`t`) instead of `r` (`a`); visually verified on `18930914-MI.jpg`.
- **#6088 `ajno8` (`rieds` -> `[pieds]`)**: Printed `a` (`r`) instead of `c` (`p`); visually verified.
- **#6088 `fo` (`md` -> `[me]`)**: Printed `o` (`d`) instead of `n` (`e`); visually verified.
- **#6088 telegraphic abbreviations**: `tembr` (`[tembrasse]`), `av` (`[avec]`), `manq` (`[manquent]`), `beauc` (`[beaucoup]`) are standard newspaper abbreviations marked as holes in replay.
- **#6090 `n7re78ng` (`etantsel` -> `[etant] [seul]`)**: Run-together with omitted `6=u` in `seul`.
- **#6090 `i68B` (`jusq` -> `[jusqua]`)**: Standard abbreviation.
- **#6090 `fr90` (`mar?` -> `[mardi]`)**: Final glyph is printed `0`, outside the `1..9` tail; left open (`?`) in `key.tsv` and bracketed as `[mardi]` (likely a slip for `o=d`, pairing with preceding `samedi`; secondary possibility `mari`).
- **#6090 `8jB6jo` (`siquid`)**: Decodes cleanly letter-for-letter as Latin *siquid* ("if anything").

## Remaining gaps
- 10 of 23 words are marked holes in mechanical replay (telegraphic abbreviations, 3 single-letter compositor slips in `#6088`, and the single open digit `0` in `#6090` `fr90`). Because exact replay share is 56.5%, the target is classified `read in part`.

## Escalation
- [x] Checked sibling *Le Figaro* `MI` notices (`#6088` and `#6090` consolidated here; catalogue notes a separate dated sibling `#8424` with an unverified external index reference, not included).
- [x] Checked `Dani-Navarr0/Ciphers` and `aureleindicia/figaro-cryptogrammes` (no prior published solution for `#6088` or `#6090`).
- [x] Verified both notices against Didier Müller's Gallica crops (full SHA-256 hashes in `sources.tsv`; crops not redistributed).
- [ ] Physical archive inspection (not applicable; printed newspaper available on BnF Gallica).
