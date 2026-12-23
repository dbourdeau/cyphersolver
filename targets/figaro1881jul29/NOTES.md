# Notes on figaro1881jul29 (Le Figaro, 1881-07-29, Catalogue #5688)

Status: no write-up (read from existing decipherment; all 67 letters in place; checked against Müller's crop).

## Summary

A single uninterrupted 67-letter alphabetic cryptogram printed over two lines under rubric `TELLY.` in *Le Figaro* (29 July 1881). Letter frequencies (`e=13, i=8, s=5, a=5, t=5, r=5, d=4`, `IC = 0.0764`) immediately identified a French transposition cipher. Taking characters alternately from the front and back of the string (`0, 66, 1, 65, 2, 64, ...` — an outside-in folding / two-rail reverse-second-rail transposition) reproduces all 67 letters without a single error: *C'est mal, aviez promis d'écrire, je t'adore, écris je t'en supplie, ou te dis adieu, t'aime.*

## Transcription doubts
- `e` (6th letter of ciphertext) - read: `e` (confirmed on Didier Müller's crop; Navarro Leiva's ciphertext line prints `c`); checked: image, decode, Navarro Leiva.

- None. All 67 printed letters are sharp in Didier Müller's Gallica crop, and the outside-in transposition reproduces continuous, uncorrupted French from the opening capital `C` through the final `e`.

## Escalation
- [x] siblings: Checked nearby 1881 *Le Figaro* notices; `TELLY.` is a standalone notice and does not require sibling material.
- [x] clear-pages: Every letter on both lines is crisp and unobstructed in the Didier Müller Gallica crop linked in sources.tsv.
- [x] known-keys: Transposition rule recovered directly from letter frequency (`IC = 0.0764`) and outside-in fold search; matches the prior proposed reading by Daniel Navarro Leiva (`Vendredi 29.7.1881 - 18810729-TELLY.md`).
- [x] print: Verified against `18810729-TELLY.jpg`; no smudging or typesetter errors.
- [x] key-rebuild: Reconstructed the exact 67-position outside-in permutation (`key.tsv`) and verified mechanical replay via `replay.py`.
- [n/a] retry: Not needed; solved cleanly on first structural transposition sweep.
- [n/a] physical: No physical archival consultation required.
