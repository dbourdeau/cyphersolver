# Colonel J. Guerra to Lt. Col. Ernesto Robert, Lampazos Cipher Telegram of 22 November 1913 (`DLXXIII.1.32.21-41`, Catalogue 1468)

Status: read (37 of 38 cipher words read, `read_share: 0.9737`; 1 open single-figure token `65` = `[f?]`).

[Spanish reading](reading.md) · [English translation](translation.md) · [Key table](key.tsv) · [Prior art](PRIOR_ART.md)

## Cryptanalysis

Exhaustive partition search over the 9 active units digits `{0,1,2,3,4,5,6,7,9}` (`0` occurrences of `8`) uncovered a zero-free-parameter `3 × 9` Polybius grid (`tens 1..9` = columns `1..9`; `units {3..6}` = `A..I`, `units {0..2}` = `J..R`, `units {7..9}` = `S..Z, Ñ`). Notably, Colonel J. Guerra split words mid-syllable across clear/cipher transitions (`ARREGL-es`, `inmediata-MENTE V-en-GAN`, `DRAGON-es`, `C-aba-LLOS`, `pre-JUZGUE`, `AP-en-AS`) to defeat word-length cribbing.

## Remaining gaps
- `65` (L06, `correran [f?] dias`) - blocker: too-short; single figure decodes to `f` in the 3×9 grid and cannot encode a five-letter word; likely an abbreviation or clerk slip for a numeral/word.

## Transcription doubts
- `65` (L06, before `dias`) - read: `[f?]` (single figure = `f` in the 3×9 grid; previously guessed as `{ocho}`, now marked as 1 open hole); checked: image, decode.
- `36` (L06, overwritten digit) - read: `36` (`c`); checked: image, decode; overwritten stroke on page 2.
- Struck group between `47-93-30-32` and `14-30-43-13-42-16` (L07) - read: omitted/struck (may represent the missing `a` of `Vill[a]`); checked: image, decode.
- Signature on page 2 (`Coronel J. Guerra`) - read: `Coronel J. Guerra` (correcting earlier misreading as `Osuna`; folder name `osuna1913` retained from initial PR branch); checked: image, decode.

## Escalation
- [x] siblings: checked `DLXXIII.1.32.5-41` in the same legajo (uses Clave #10 1..255 syllable codebook, not this 3×9 grid); `1.32.3-41` and `1.32.6-41` remain to be tested against the 3×9 grid.
- [x] clear-pages: read clear framing, Lampazos/Monterrey routing, and page-2 signature (`Coronel J. Guerra`) directly on both CEHM pages.
- [x] known-keys: checked repository Mexican keys; catalogue 1468 notes Secretaría de Guerra key sheets (`DLXXIII.1.28.8-23`, `1.28.14-23`, `1.29.15-30`), which were not yet inspected in this pass to determine whether this 3×9 grid appears on one of them.
- [x] print: checked `PRIOR_ART.md` and CEHM-Carso catalogue 1468; no published decipherment of `DLXXIII.1.32.21-41` found.
- [x] key-rebuild: verified 3×9 homophonic Polybius square (164/165 figures exact; `docs/_replay.py osuna1913 --check` reproduces) and 5,000-permutation control (`control.py`).
- [x] retry: re-checked `65` (`[f?]`), overwritten `36` (L06), and struck group in L07 (`Vill[a]`).
- [n/a] physical: both CEHM scans are clear; only the single-figure `65` (`[f?]`) remains open.
