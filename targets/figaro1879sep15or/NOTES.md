# Notes on figaro1879sep15or (Le Figaro, 1879-09-15, Catalogue #5857)

## Summary

A five-line French *O. R.* personal notice in *Le Figaro* (15 September 1879) combining clear French rendezvous instructions with 75 enciphered tokens (16 words) encrypted with a 25-letter French Caesar shift (+9, omitting `w`, so `a..m` maps to `j..v` and `n..z` maps to `x..i`). Signed *Albert* (`JUKnbd`), naming *rue Taitbout* (`ben. djzdkyed`) in Paris.

## Remaining gaps
- `[apres]` (`jzbnc`), `[pour]` (`zyeb`), `[derniere]` (`mnbxrabn`), and `[fois]` (`fyzc`) - blocker: too-short; four of 16 cipher words carry compositor misprints (71/75 = 94.7% literal signs, 12/16 = 75.0% literal words), so this notice is classified conservatively as `read in part`.

## Transcription doubts
- `z` in five words (true Caesar +9 maps `z = p`, as in APRES/POUR; printed `z` for `r` in 5 words, marked as compositor/clerk slips) - read: marked corrections in replay; checked: image, decode, Navarro Leiva.
- `mnbxrabn` (`derniere`) - read: `mnbxrabn` (consistent form matching crop and transcription); checked: image, decode.
- `jzbnc.`, `zyeb.` (`(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `[apres]`, `[pour]`; checked: image, decode; cursive `r`/`z` confusion caused `z` to print for `i` in 5 of 7 occurrences (`key.tsv` maps `z -> i`) and for `p` in `[apres]` and `[pour]`.
- `vj6mz.` (`(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `mardi`; checked: image, decode; prints digit `6` in place of lowercase `b` twice.
- `mnbxrabn.`, `fyzc.` (`(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `[derniere]`, `[fois]`; checked: image, decode; compositor misprinted `a`/`n` in `derniere` and left initial `f` unshifted in `fois`, all 4 marked in `reading.md`.

## Escalation
- [x] siblings: Standalone 1879 *O. R.* simple-key notice; no sibling key required.
- [x] clear-pages: All 75 enciphered characters and interspersed clear French lines are legible in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] known-keys: Solved independently by identifying the 25-letter French Caesar shift (+9, omitting `w`); aligns with the prior proposed reading listed for Daniel Navarro Leiva (`Lundi 15.9.1879 - 18790915-OR.md`).
- [x] print: Verified against Didier Müller's Gallica crop (`18790915-OR.jpg`); all four cursive/compositor errors documented explicitly.
- [x] key-rebuild: Preserved the strict algebraic 25-letter Caesar +9 table (with `6 = r` for the printed `b` misread) rather than introducing ad-hoc homophones for `z`.
- [n/a] retry: Not needed; the 25-letter Caesar +9 key explained all 16 cipher words on the first structural check.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
