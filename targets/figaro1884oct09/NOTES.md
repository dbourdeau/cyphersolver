# Notes on figaro1884oct09 (Le Figaro, 1884-10-09, Catalogue #5914)

## Summary

A three-line French *K. 4.* personal notice in *Le Figaro* (9 October 1884) containing 81 enciphered alphanumeric tokens (plus the cleartext street number `10`) under a structured mixed substitution: Caesar +1 on consonants, reverse digits for vowels (`6=a, 5=e, 4=i, 3=o, 2=u`), and digits `7=m, 8=r, 0=n`. Signed *Ton Georges*, arranging a rendezvous in a closed carriage outside *10, boulevard des Invalides*, Paris.

## Transcription doubts
- `e5w6ou` - read: marked correction (`o` printed for digit `0`); checked: image, decode, Navarro Leiva.
- `e5w6ou` (Line 1, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `devant`; checked: image, decode; prints lowercase `o` instead of digit `0` (`= n`), mapped in `key.tsv`.
- `n5` (Line 1 end, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `[le]`; checked: image, decode; compositor misprinted `n` (`= m`) for `m` (`= l`), marked `[le]` in `reading.md`.
- `r 25` and `g587.55.` (`(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `que` and `fermee`; checked: image, decode; stray print space/period inside cipher words.

## Escalation
- [x] siblings: Standalone 1884 *K. 4.* structured simple-key notice; no sibling key needed.
- [x] clear-pages: All 81 enciphered characters and the cleartext `10` are sharp in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] known-keys: Solved independently via trigram simulated annealing and algebraic Caesar +1 / reverse-vowel structure; aligns with the prior proposed reading listed for Daniel Navarro Leiva (`Jeudi 9.10.1884 - 18841009-K4.md`).
- [x] print: Verified against Didier Müller's Gallica crop (`18841009-K4.jpg`); intrusive space/period and `o`/`0`, `n`/`m` slips documented explicitly.
- [x] key-rebuild: Preserved the strict algebraic Caesar +1 + digit table (with `o = n` for the `0` misread and `n = m` marking `[le]`).
- [n/a] retry: Not needed; first-pass simulated annealing recovered the full message immediately.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
