# Le Figaro M. D. G. / G. D. M. personal notices series (1878–1879, cat. 5711, 5713, 5834)

Status: read (33/37 words = 89.2% exact or i/y across 3 notices, 4 marked holes; every notice has at most 2 holes under the Figaro short-text rule).

## Overview
- **Series**: Three dated *Le Figaro* personal notices headed `M. D. G.` or `G. D. M.` sharing the same prefix-free decimal monoalphabetic substitution (`1–9` and `10, 30, 40, 50, 60, 80, 90`, where `0` always terminates a two-digit multiple of ten).
- **Prior art**: Prior readings published in `Dani-Navarr0/Ciphers` and catalogued in `aureleindicia/figaro-cryptogrammes`. This target consolidates the three verified visual transcriptions, shared `key.tsv`, unified mechanical replay (`replay.py`), and per-notice 5,000-trial French lexicon controls (`notices/*/control.py`, all 0/5,000 exceedances).

## Notices
| Cat. | Date | Header | Crop (SHA-256) | Replay (words) | Control z (0/5000) | Reading |
|---|---|---|---|---|---|---|
| `#5711` | 1878-09-28 | `M. D. G.` | `18780928-MDG.jpg` (`6ed139ae3ba64123…`) | 4/5 exact (1 marked) | z = 4.64 | *Cruelle déception, ma rose aimée.* |
| `#5713` | 1878-11-09 | `M. D. G.` | `18781109-MDG.jpg` (`9280a2a63d472ed8…`) | 14/15 exact (1 marked) | z = 5.42 | *Merci petite Rose chérie, navré de te savoir m[a]lade, n'espère plus te voir ici.* |
| `#5834` | 1879-05-10 | `G. D. M.` | `18790510-GDM.jpg` (`c923aab7aabbb95c…`) | 15/17 exact+i/y (2 marked) | z = 4.32 | *Navrée, [me tarde] ; tu es {ursane} à {Smyrne} ; t'écris poste [restante]. Aime-moi et ne désespère.* |

## Transcription doubts
- **#5711 L01 (`5 7 10 8 8 10`)**: Prints `57 108810` -> `tu elle`, an apparent compositor/author slip for *cruelle* (or *quelle*) before *déception*; marked `[cruelle]` in replay.
- **#5713 L02 (`40 8 6 30 10`)**: Omits `6=a` -> `mlade`, marked `m[a]lade`.
- **#5834 L01 (`40 5 6 1` = `mtar`)**: Telegraphic abbreviation for *me tarde* (matching *il me tarde* in sibling `#5710`), marked `[me] [tarde]` (2 holes). `7 1 3 6 9 10` = `ursane` is retained literally without forcing an emendation.
- **#5834 L02 (`10 60`)**: Printed with a misplaced space as `106 0`; because standalone `0` is undefined in the prefix-free table, `10 60` (`ec`) is uniquely forced. `smirne` is an orthographic `i/y` variant of *Smyrne*.

## Remaining gaps
- Total across 3 notices: 4 marked holes out of 37 words (`[cruelle]` in `#5711`, `m[a]lade` in `#5713`, `[me] [tarde]` in `#5834`). No unmapped cipher symbols remain.

## Escalation
- [x] Checked sibling notices in the same *Le Figaro* `M. D. G.` / `G. D. M.` correspondence (`#5711`, `#5713`, `#5834` folded into this target; `#5710` is a further sibling in the same correspondence not yet transcribed here).
- [x] Verified against Didier Müller's Gallica crops (full SHA-256 hashes recorded in `sources.tsv`; crops not redistributed).
- [ ] Physical archive inspection (not applicable; printed newspaper available on BnF Gallica).
