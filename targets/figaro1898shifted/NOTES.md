# Le Figaro header-shifted A=N numeric notices (1898–1899, cat. 6139, 6141, 6143, 6144, 6146)

Status: no write-up (read in part from existing decipherment; 10 of 33 cipher words sure = 30.3%)

Count: the replay gives 13 of 33 words equal to the key output and 20 marked. Three of the 13 are in braces and left open (`{tm}` in `#6139`, `{cherit}` and `{sou}` in `#6146`), so they are holes: 10 of 33, 23 holes.

## Overview
- **Cipher system**: Parameterized 26-letter numeric substitution where the heading number `N.` sets `A = N` (wrapping modulo 26). Each notice stores its notice-specific `notices/<id>/key.tsv`.
- **Prior art & checks**: Prior readings by Reinhard (`CATALOGUE.md` lines 294, 297, 448–450) and Daniel Navarro Leiva (`1898-1899 2 family`); `#6141` and `#6143` are also checked in [`research/figaro_checks_other/README.md`](../../research/figaro_checks_other/README.md).

## Notices
| Cat. | Date | Header (Key) | Crop (SHA-256) | Replay (words) | Control |
|---|---|---|---|---|---|
| `#6139` | 1898-07-02 | `2.` (A=2) | `18980702-2.jpg` (`ed2419234d0e8bfb…`) | 2/6 exact (4 marked); 1/6 sure | z = 4.60 (0/5,000) |
| `#6141` | 1898-09-17 | `5.` (A=5) | `18980917.jpg` (`06791005f289de30…`) | 2/6 exact (4 marked) | z = 5.61 (0/5,000) |
| `#6143` | 1898-10-16 | `2.` (A=2) | `18981016-2.jpg` (`413133df346f33fd…`) | 3/11 exact (8 marked) | z = 5.88 (0/5,000) |
| `#6144` | 1898-10-22 | `2.` (A=2) | `18981022-2.jpg` (`db3500540207e5c5…`) | 2/4 exact (2 marked) | z = 7.25 (0/5,000) |
| `#6146` | 1899-02-23 | `3.` (A=3) | `18990223.jpg` (`be6a15d5c1301921…`) | 4/6 exact (2 marked); 2/6 sure | z = 7.83 (0/5,000) |

## Transcription doubts
- **#6139 right edge after `13`**: read: faint mark at the cut right margin after `13` (omitted from numeric stream); checked: image, decode.
- **#6143 `fai : t`**: read: `fai[re] t[ant]` (Reinhard) or `fai[s]-t[u]` (Navarro Leiva); checked: image, decode.
- **#6146 `cherit` and `sou`**: read: `{cherit}` and `{sou}` (left open; right edge is cut and *souhaite* is speculative); checked: image, decode.

## Remaining gaps
- 23 of 33 words are marked telegraphic expansions (20) or open spans (3: `{tm}` in `#6139`, `{cherit}`, `{sou}` at the cut right edge of `#6146`) - blocker: too-short; the parameterized `A = N` table decodes all 93 printed numbers unambiguously.

## Escalation
- [x] siblings: Consolidated all five 1898–1899 header-shifted `A=N` notices (`#6139`, `#6141`, `#6143`, `#6144`, `#6146`) into one folder.
- [x] clear-pages: Verified all five crops against Didier Müller's Gallica images (SHA-256 in `sources.tsv`).
- [x] known-keys: Confirmed header-shifted `A = N` (26-letter alphabet) rule across all five notices.
- [x] print: Cross-checked against Reinhard (`CATALOGUE.md` lines 294, 297, 448–450), Daniel Navarro Leiva (`1898-1899 2 family`), and `research/figaro_checks_other/README.md` (`#6141`, `#6143`).
- [x] key-rebuild: All 26 letter mappings fixed by `A = N`; 5,000-trial controls pass (0/5,000 exceedances).
- [x] retry: Recorded both expansions for `#6143` `fai : t`, left `#6146` `cherit`/`sou` open, and logged `#6139` right-edge mark.
- [ ] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
