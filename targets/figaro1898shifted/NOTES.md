# Le Figaro header-shifted A=N numeric notices (1898–1899, cat. 6139, 6141, 6143, 6144, 6146)

Status: read in part (11/34 words = 32.4% exact in mechanical replay, 23 marked telegraphic abbreviations).

## Overview
- **Cipher system**: Parameterized 26-letter numeric substitution where the heading number `N.` sets `A = N` (wrapping modulo 26). Each notice stores its notice-specific `notices/<id>/key.tsv`.
- **Catalogue corrections**: High-resolution inspection confirms printed heading `5.` on `#6141` (`18980917.jpg`) and `3.` on `#6146` (`18990223.jpg`), and resolves `cherit` in `#6146` as run-together `chérie t[e]`.

## Notices
| Cat. | Date | Header (Key) | Crop (SHA-256) | Replay (words) | Control |
|---|---|---|---|---|---|
| `#6139` | 1898-07-02 | `2.` (A=2) | `18980702-2.jpg` (`ed2419234d0e8bfb…`) | 2/6 exact (4 marked) | z = 4.60 (0/5,000) |
| `#6141` | 1898-09-17 | `5.` (A=5) | `18980917.jpg` (`06791005f289de30…`) | 2/6 exact (4 marked) | z = 5.61 (0/5,000) |
| `#6143` | 1898-10-16 | `2.` (A=2) | `18981016-2.jpg` (`413133df346f33fd…`) | 3/11 exact (8 marked) | z = 5.88 (0/5,000) |
| `#6144` | 1898-10-22 | `2.` (A=2) | `18981022-2.jpg` (`db3500540207e5c5…`) | 2/4 exact (2 marked) | z = 7.25 (0/5,000) |
| `#6146` | 1899-02-23 | `3.` (A=3) | `18990223.jpg` (`be6a15d5c1301921…`) | 2/7 exact (5 marked) | z = 7.83 (0/5,000) |

## Transcription doubts
- All 93 numeric tokens are crisp on Didier Müller's Gallica crops. Because the correspondent writes in dense telegraphic French (`sof at sup ecr`, `di m ce q tu a p me fai t souf`, `pleure av t ta cherit sou`), expanded words are marked as holes in replay.

## Remaining gaps
- 23 of 34 words are marked telegraphic expansions; classified `read in part` based on exact replay word share (32.4%).

## Escalation
- [x] Consolidated all five 1898–1899 header-shifted `A=N` notices (`#6139`, `#6141`, `#6143`, `#6144`, `#6146`) into one series target.
- [x] Verified against Didier Müller's Gallica crops (full SHA-256 hashes in `sources.tsv`; crops not redistributed).
- [ ] Physical archive inspection (not applicable; printed newspaper available on BnF Gallica).
