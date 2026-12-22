# Le Figaro heading-5 ("Berthe") personal notices series (1882, cat. 8296, 8297, 8300)

Status: read (32/34 words = 94.1% exact across 3 notices, 2 marked slips; at most 1 hole per notice under the Figaro short-text rule).

## Overview
- **Series**: Three 1882 *Le Figaro* personal notices headed `5` sharing a 20-letter French monoalphabetic substitution key (`#8300` identifies the addressee as *ma Berthe chérie*).
- **Prior art**: Prior solutions published by Reinhard (`aureleindicia/figaro-cryptogrammes`, 29 Nov 2026) and Daniel Navarro Leiva (`Dani-Navarr0/Ciphers`, `Solved/Le Figaro/1881-1882 Berthe family/`, 7 Dec 2026); `first_break: false`, `read from existing decipherment`. Key independently recovered from the three notices via simulated annealing and verified on Didier Müller's Gallica crops.

## Notices
| Cat. | Date | Crop (SHA-256) | Replay (words) | Control (0/5,000) | Reading |
|---|---|---|---|---|---|
| `#8296` | 1882-06-01 | `18820601-5.jpg` (`a9f59402f026274b…`) | 6/7 exact (1 marked) | z = 6.21 | *Pourquoi pas écrire ? [Faites] grand peine, amie.* |
| `#8297` | 1882-07-01 | `18820701-5.jpg` (`0f28a6339f57dde4…`) | 11/11 exact (0 marked) | z = 4.62 | *Aime-moi un peu, je t'aime et désire tant te baiser.* |
| `#8300` | 1882-12-24 | `18821224-5.jpg` (`0d92aaf71a964ef7…`) | 15/16 exact (1 marked) | z = 6.85 | *Triste d'adieu si froid, t'aime quand même ; te désire [follement] ; te baise partout, ma {Berthe} chérie.* |

## Transcription doubts
- **#8296 L01 (`jlbqhd` -> `faties`)**: read: `[faites]` (uncertain: *faites*, *fait très*, or *fatigué*); checked: image, decode — prints `jlbqhd` clearly on crop.
- **#8300 L02 (`jixxhuhg` -> `follemen`)**: read: `[follement]` (omitted final `b` = `t`); checked: image, decode.

## Remaining gaps
- Two single-letter compositor/author slips across 34 words (`[faites]` — uncertain among *faites* / *fait très* / *fatigué* — in `#8296`, and `[follement]` in `#8300`).
- Two earlier 1881 notices by the same writer in Navarro Leiva's `Solved/Le Figaro/1881-1882 Berthe family/` (12 Oct 1881, *Berami*; 19 Nov 1881, *ZZ*) are not in the catalogue and are not included here.

## Escalation
- [x] Consolidated all three 1882 heading-`5` notices (`#8296`, `#8297`, `#8300`) into a single series target.
- [x] Checked `aureleindicia/figaro-cryptogrammes` and `Dani-Navarr0/Ciphers` and credited prior catalogue pointers.
- [x] Verified all three notices against Didier Müller's Gallica crops (full SHA-256 hashes in `sources.tsv`; crops not redistributed).
- [ ] Physical archive inspection (not applicable; printed newspaper available on BnF Gallica).
