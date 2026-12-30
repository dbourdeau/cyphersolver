# Le Figaro L. R. G. / L. G. R. Personal Notices Series (1879–1882; 11 Notices)

Status: no write-up (read from existing decipherment; by Daniel Navarro Leiva, 6 Dec 2026). Measured: read in part (141/154 words = 91.6% exact across 11 L. R. G. / L. G. R. notices, 13 holes; 710/716 units exact in mechanical replay, plus one open code: the printed `o` in cat. 5740).

30 December 2026: cat. 5740 set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words). It has 18 words, not 19 (*triste*, cut by the line end, had been counted twice), 16 of them read. The total is 141 of 154.

## 1. Series consolidation & prior work
- Consolidates the 11 L. R. G. notices (`5845`, `5849`, `5851`, `5853`, `5856`, `5862`, `5863`, `5566`, `5740`, `5741`, `5742`; superseding `#2861`–`#2865`, `#2867`–`#2868`, `#2879`, `#2892`) into one folder per `#2495` point 5.
- **Prior solution:** Daniel Navarro Leiva published the L. R. G. key and readings on 6 Dec 2026 (`Dani-Navarr0/Ciphers`, pointed to in `#2435`). All 11 notices use `outcome.method: read from existing decipherment`; Didier Müller's crops are linked with SHA-256 in `sources.tsv` and not republished (`crops/` removed).
- **Transcription improvement on cat. 5849:** The 3rd sign on Didier Müller's crop is the letter `l` (*mal compris*), improving on Navarro Leiva's digit `1` (*m'as-tu compris?*).

## Random-key controls
Each `notices/<n>/control.py` compares the notice's key with 5,000 permutations of the same key values (French trigrams). The scripts now find the repository root and were rerun on 21 Dec 2026: ten notices pass with 0 exceedances (z: 5566 5.04, 5741 5.37, 5742 4.22, 5845 6.43, 5849 4.98, 5851 5.09, 5853 4.61, 5856 5.19, 5862 5.30, 5863 4.04). Cat. 5740 has no control result: its script stops at the printed `o`, which has no value in the key.

## Remaining gaps
- Printer's slips, encoder habits, and supplied endings across `5845`, `5851`, `5853`, `5862`, `5863`, `5740`, `5741`, `5742` - blocker: too-short; all passages are read in sense, with marked corrections counted as holes under one series convention.

## Transcription doubts
- `l` vs `1` (cat. 5849, 3rd sign) - read: printed `l` (*mal compris*; Navarro Leiva reads `1`); checked: image, decode, Navarro Leiva.
- `47c1ch85` (cat. 5851) - read: `Arc[a]chon` (printed digit `1`, encoder's slip for `4`, transcribed as printed and marked in replay); checked: image, decode, Navarro Leiva.
- `9` for `q` (cat. 5853 `que` and cat. 5862 `inquiète`) - read: encoder's habit of writing `Q` with the digit for `U` (not a typesetter's confusion); checked: image, decode, Navarro Leiva.
- `306b921` (cat. 5862) - read: `[h]uit` (worn printed `b` with closed bowl on crop; Navarro Leiva reads `b`, transcribed as printed and marked `b->h` in replay); checked: image, decode, Navarro Leiva.
- `d6o4` and `f92` (cat. 5740) - read: `de [l]a` (`o` printed for `0`) and `foi[s]` (missing final `3`), marked as printer's slips rather than adding `o = l` to `key.tsv`; checked: image, decode, Navarro Leiva.

## Escalation
- [x] siblings: grouped all 11 L. R. G. notices (1879–1882: `5845`, `5849`, `5851`, `5853`, `5856`, `5862`, `5863`, `5566`, `5740`, `5741`, `5742`) into `targets/figaro1879lrg/notices/`.
- [x] clear-pages: checked printed headers (`L. R. G.`, `M`, `C`) and dates on Didier Müller's crops (`sources.tsv`).
- [x] known-keys: applied Daniel Navarro Leiva's published L. R. G. table (`key.tsv`, without printer-slip additions) across all 11 notices.
- [x] print: checked `Dani-Navarr0/Ciphers` (6 Dec 2026) and `#2435` (`PRIOR_ART.md`).
- [x] key-rebuild: verified unified mechanical replay (`replay.py`, `docs/_replay.py figaro1879lrg --check`) across all 11 notices.
- [x] retry: reconciled word counts (5740 = 18 words, 5741 = 20 words, 5863 = 8 words with 4 marked endings) and verified every doubtful sign against the crops.
- [n/a] physical: all 11 notices are legible on the linked crops and read in full in sense.
## Added notices (5742 and 5845)

### Catalogue 5742 (1882-07-22, 1882 L. R. G. 8=u/9=o swap variant)
- Source: Didier Müller Gallica crop `18820722.jpg` (`SHA-256: acd671f46323120b3393c11608fd910cefc5a76c9fec699124dd7a0688956bb9`, linked in `sources.tsv`).
- Reading (15/16 exact, 1 marked slip): *Serais [inquiète] de ton silence si je n'étais prévenue ; vais bien, t'envoie mon cœur tout entier.*
- Transcription doubt: `25282616` (5742 L01 w2, `iniuiete`) - read: `[inquiete]`; checked: image, decode (printed digit `2` = `i` for lowercase `q` in *inquiète*).


### Notice #5845 (1879-08-08, `L. G. R.`)
- **Crop**: `18790808-LGR.jpg` (SHA-256 `34909714af76823ee9b23b50a23b85a7eec36f970ae7db4be647c98142b9d05d`; linked in `sources.tsv`).
- **Replay**: 13/14 words exact (`[toujours]` from `toujour`, 1 hole), 71 symbols, control `z = 6.43` (0/5,000 exceedances).
- **Reading**: *Vais bien malgré fatigue. Écris hôtel. T'aime, t'embrasse tendrement, pense [toujours] à toi.*
