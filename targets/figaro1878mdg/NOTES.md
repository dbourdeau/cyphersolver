# Le Figaro M. D. G. / G. D. M. personal notices series (1878–1879, cat. 5710, 5711, 5713, 5834)

Status: no write-up (read from existing decipherment; by Daniel Navarro Leiva). Measured: read in part (35/40 words = 87.5% across 4 notices, 5 holes; the replay counts 36 exact or i/y, because the unresolved [ursane] is plain key output; `#5710`, `#5711`, `#5713` pass the short-text read rule while `#5834` is `read in part` due to 3 holes including the unresolved passage `MTARTUESURSANEASMIRNE`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Overview
- **Series**: Four dated *Le Figaro* personal notices headed `G. D. M. P.`, `M. D. G.`, or `G. D. M.` sharing the same prefix-free decimal monoalphabetic substitution (`1–9` and `10, 30, 40, 50, 60, 80, 90`, where `0` terminates a two-digit multiple of ten).
- **Prior art**: Daniel Navarro Leiva published prior readings of all four notices (`Dani-Navarr0/Ciphers`, `1878-1879 M. D. G. family/`). Reinhard's repository (`aureleindicia/figaro-cryptogrammes`) only lists them in its inventory, marked unsolved (`non-resolus`); no reading by Reinhard was found. One root `key.tsv` and one root `replay.py` drive all four notices.

## Notices
| Cat. | Date | Header | Crop (SHA-256) | Replay (words) | Reading |
|---|---|---|---|---|---|
| `#5710` | 1878-07-07 | `G. D. M. P.` | `18780707-GDMP.jpg` (`6c54231198ee78dd…`) | 3/3 exact (0 holes) | *{...} plan du Louvre {...}* |
| `#5711` | 1878-09-28 | `M. D. G.` | `18780928-MDG.jpg` (`6ed139ae3ba64123…`) | 4/5 exact (1 hole) | *[Cruelle / Quelle] déception, ma rose aimée.* |
| `#5713` | 1878-11-09 | `M. D. G.` | `18781109-MDG.jpg` (`9280a2a63d472ed8…`) | 14/15 exact (1 hole) | *Merci petite Rose chérie, navré de te savoir m[a]lade, n'espère plus te voir ici.* |
| `#5834` | 1879-05-10 | `G. D. M.` | `18790510-GDM.jpg` (`c923aab7aabbb95c…`) | 14/17 exact+i/y (3 holes, `read in part`) | *Navrée, [me tarde] ; tu es [ursane] à Smyrne ; t'écris poste restante. Aime-moi et ne désespère.* |

## Transcription doubts
- **#5711 L01 (`5 7 10 8 8 10` -> `tu elle`)**: read: `[cruelle]` (Navarro Leiva proposes *Quelle*); checked: image, decode.
- **#5713 L02 (`40 8 6 30 10` -> `mlade`)**: read: `m[a]lade` (omitted `6=a`); checked: image, decode.
- **#5834 L01 (`40 5 6 1` -> `mtar`)**: read: `[me] [tarde]` (telegraphic abbreviation, cf. clear *il me tarde* in `#5710`); checked: image, decode.
- **#5834 L01 (`7 1 3 6 9 10` -> `ursane`)**: read: `[ursane]` (unresolved word in `MTARTUESURSANEASMIRNE`, counted as a hole); checked: image, decode.
- **#5834 L02 (`10 60` printed `106 0`)**: read: `ec` in `ecris` (standalone `0` is undefined in the prefix-free table, uniquely forcing `10 60`); checked: image, decode.

## Remaining gaps
- `#5834` L01 `MTARTUESURSANEASMIRNE` (3 holes: `[me] [tarde]` and unresolved `[ursane]`, which Navarro Leiva notes is "not understood") - blocker: too-short; all 66 symbols decode unambiguously under `key.tsv` and no further context exists in the printed notice.
- `#5711` `[cruelle]` / *Quelle* (1 hole) and `#5713` `m[a]lade` (1 hole) - blocker: too-short; single-word author/compositor slips.

## Escalation
- [x] siblings: Consolidated all four catalogued `M. D. G.` / `G. D. M.` notices (`#5710`, `#5711`, `#5713`, `#5834`) into this folder.
- [x] clear-pages: Verified all four crops against Didier Müller's Gallica images (SHA-256 in `sources.tsv`).
- [x] known-keys: Confirmed shared prefix-free decimal table across all four notices.
- [x] print: Cross-checked against Navarro Leiva's `Dani-Navarr0/Ciphers` family readings and BnF Gallica issues.
- [x] key-rebuild: All 16 decimal codes are fixed with zero ambiguity across 4 notices.
- [x] retry: Re-evaluated `ursane` in `#5834` and demoted `#5834` to `read in part` (3 holes).
- [n/a] physical: Printed newspaper, available on BnF Gallica; no manuscript archive exists.
