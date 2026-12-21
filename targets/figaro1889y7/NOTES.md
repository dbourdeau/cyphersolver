# Le Figaro Y7 personal cipher notices (November 1889, cat. 6167, 6168, 6169)

Status: read in part (22/52 words = 42.3% exact in mechanical replay, 30 marked telegraphic abbreviations; first break).

## Overview
- **Cipher system**: 25-letter French Caesar shift omitting `W` (`a..v, x..z`; encrypt `+11`, decrypt `+14 mod 25`), recovered jointly across three *Non décryptées* 1889 `Y7` notices (`#6167`, `#6168`, `#6169`).
- **Key paleographical finding (`3` = cursive `m` -> `b`)**: Across `#6167`–`#6169`, the compositor repeatedly typeset the correspondent's handwritten lowercase ciphertext `m` (which decrypts to `b`) as the digit `3` (`a3pt=obei`, `3lx=bal`, `l3ef=abst`, `3lt=bai`, `3.=B.`). In `#6169`, `amp` prints literal `m` (`obi`), independently confirming `3` = `m` -> `b`.
- **Statistical controls**: All three notices pass 5,000-trial random key permutation controls against the French lexicon with **0/5,000 exceedances** (`#6167`: `z = 4.50`; `#6168`: `z = 8.07`; `#6169`: `z = 7.18`).

## Notices
| Cat. | Date | Crop (SHA-256) | Replay (words) | Control (0/5,000) | Reading |
|---|---|---|---|---|---|
| `#6167` | 1889-11-08 | `18891108-Y7.jpg` (`c6e72b11bca7bc56…`) | 4/12 exact (8 marked) | z = 4.50 | *[Supplie] venir pour {ppl} heure, t'y savoir sans [moi] ; t'adore.* |
| `#6168` | 1889-11-11 | `18891111-Y7.jpg` (`636c8ea9c9e7e7aa…`) | 12/28 exact (16 marked) | z = 8.07 | *Très triste te savoir {PT} [obéi], sauf bal {Jun} ; [abstenir] [compromettre] [imprudence] pour on. Partir après ; [voeu] ardent, triste [anniversaire]. N'ose envoyer fleurs ; mille tendres baisers.* |
| `#6169` | 1889-11-15 | `18891115-Y7.jpg` (`645c0135f99fe978…`) | 6/12 exact (6 marked) | z = 7.18 | *Ai cru te [contenter] ; {T} [obéi] [furieux], {Plaine} {B}. Je t'adore.* |

## Transcription doubts
- **#6167 `3at` (`boi` -> `[moi]`)**: Likely author slip (`b`/`m` confusion in plaintext) or `3` misread from another glyph; marked `[moi]` in replay.
- **#6167 `bbx` (`ppl`)**, **#6168 `B. F.` (`PT`) & `Ugz` (`Jun`)**, **#6169 `Bxltzé` (`Plaine`)**: Retained in braces as proper names/initials (`Bxltzé` preserves an unshifted acute `é`).
- **Telegraphic abbreviations**: The author systematically truncates French words (`fd.=tr[ès]`, `fdte.=tris[te]`, `elh.=sav[oir]`, `l3ef.=abst[enir]`, `lzzth.=anniv[ersaire]`, `fpzo.=tend[res]`, `3lt.=bai[sers]`); all expansions are bracketed as holes in mechanical replay.

## Remaining gaps
- 30 of 52 words are marked telegraphic abbreviations or proper-name initials; all 147/147 enciphered letters decode cleanly under `key.tsv`. Classified `read in part` based on exact replay word share (42.3%).

## Escalation
- [x] Consolidated all three November 1889 `Y7` notices (`#6167`, `#6168`, `#6169`) into a single series target.
- [x] Checked `Dani-Navarr0/Ciphers`, `aureleindicia/figaro-cryptogrammes`, and Didier Müller's 1889 *Non décryptées* index (no prior solution).
- [x] Verified all three notices against Didier Müller's Gallica crops (full SHA-256 hashes in `sources.tsv`; crops not redistributed).
- [ ] Physical archive inspection (not applicable; printed newspaper available on BnF Gallica).
