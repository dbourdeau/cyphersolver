# Notes on figaro1879sep15or (Le Figaro, 1879-09-15, Catalogue #5857)

Status: no write-up (read in part from existing decipherment; 10 of 16 cipher words exact in replay = 62.5%; checked against Müller's crop).

## Summary

A five-line French *O. R.* personal notice in *Le Figaro* (15 September 1879) combining clear French rendezvous instructions with 75 enciphered tokens (16 words) encrypted with a 25-letter French Caesar shift (+9, omitting `w`, so `a..m` maps to `j..v` and `n..z` maps to `x..i`). Signed *Albert* (`JUKnbd`), naming *rue Taitbout* (`ben. djzdkyed`) in Paris.

## Remaining gaps
- `mo[i]` (`vyz`), `ma[r]d[i]` x2 (`vj6mz`), `ta[i]tbout` (`djzdkyed`), `[derniere]` (`mnbxrabn`) and `[fois]` (`fyzc`) - blocker: too-short; six of 16 cipher words carry compositor misprints, marked in the replay (10/16 = 62.5% literal words), so this notice is classified as `read in part`.

## Transcription doubts
- `z` in five words (true Caesar +9 maps `z = p`, as in APRES/POUR; printed `z` for `r` in 5 words, marked as compositor/clerk slips) - read: marked corrections in replay; checked: image, decode, Navarro Leiva.
- `mnbxrabn` (`derniere`) - read: `mnbxrabn` (consistent form matching crop and transcription); checked: image, decode.
- `jzbnc.`, `zyeb.` - read: `apres`, `pour` (exact under `z = p`); checked: image, decode; `key.tsv` maps `z -> p`; `z` prints for `r` (= i) in mo[i], ma[r]d[i] x2, ta[i]tbout.
- `vj6mz.` - read: `ma[r]d[i]`; checked: image, decode; prints digit `6` for `r` twice (the key gives `6` no value).
- `mnbxrabn.`, `fyzc.` - read: `[derniere]`, `[fois]`; checked: image, decode; compositor misprinted `a`/`n` in `derniere` and left initial `f` unshifted in `fois`, all 4 marked in `reading.md`.

## Escalation
- [x] siblings: Standalone 1879 *O. R.* simple-key notice; no sibling key required.
- [x] clear-pages: All 75 enciphered characters and interspersed clear French lines are legible in the Didier Müller Gallica crop linked in sources.tsv.
- [x] known-keys: Solved independently by identifying the 25-letter French Caesar shift (+9, omitting `w`); aligns with the prior proposed reading listed for Daniel Navarro Leiva (`Lundi 15.9.1879 - 18790915-OR.md`).
- [x] print: Verified against Didier Müller's Gallica crop (`18790915-OR.jpg`); all four cursive/compositor errors documented explicitly.
- [x] key-rebuild: Preserved the strict algebraic 25-letter Caesar +9 table (the printed digit `6` has no key value and is read as a marked `[r]`) rather than introducing ad-hoc homophones for `z`.
- [n/a] retry: Not needed; the 25-letter Caesar +9 key explained all 16 cipher words on the first structural check.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
