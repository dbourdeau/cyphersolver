# Notes on figaro1879sep15 (Le Figaro, 1879-09-15, Catalogue #5856)

## Overview
Printed personal notice under rubric `L. R. G.` in *Le Figaro* (1879-09-15). The cipher replaces the ten highest-frequency French letters (`a, e, i, l/m, n, o, r, s, t, u`) with digits `0–9` while leaving all other consonants (`b, c, d, f, g, h, j, l/m, p, v`) in plaintext:
- Digits: `0=l, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 8=o, 9=u`.
- Ciphertext (77 signs, 16 distinct): `M67c2b85560611763b4253f851m40763164c4936g687g63m655926142m616mb74336m2006f823`
- Reading: Merci bonne[s] lettres, bains font mal, reste à cause Georges, m'ennuie, t'aime, t'embrasse mille fois.

## Prior art
Daniel Navarro Leiva (`daniel-navarro-leiva`) published a proposed reading of the 1879–1882 L. R. G. family (`Lundi 15.9.1879 - 18790915-LRG.md`), pointed out by Craig Vander Galien (`vandergalien`, issue #2435). Here the key was independently recovered from the four 1879 Gallica facsimile crops via French trigram annealing, mechanically replayed, and verified with a 5,000-trial permutation control (`first_break: false`).

## Transcription doubts
- none: all 77 printed characters in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)` are sharp and reproduce the French text mechanically with zero emendations (the elided plural `-s` in `bonne lettres` is original to the telegraphic plaintext).

## Escalation
- [x] siblings: Cross-verified across four 1879 L. R. G. notices (`5849`, `5851`, `5853`, `5856`), documenting the `0=m` (Aug 16) to `0=l` (Aug 29 onward) shift.
- [x] clear-pages: No accompanying plaintext key or solution appears on the newspaper page.
- [x] known-keys: Matches the 1879–1882 L. R. G. digit-substitution table (`0–9` for high-frequency letters, consonants in clear).
- [x] print: Directly verified from Didier Müller's Gallica facsimile crop archived in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] key-rebuild: Independently rebuilt from ciphertext-only via French character-trigram simulated annealing and confirmed by 5,000-trial permutation control (0 exceedances).
- [x] retry: Mechanical replay via `docs/_replay.py figaro1879sep15 --check` reproduces with `unmarked 0 (0.0%)`.
- [n/a] physical: No archival visit required; the Gallica print crop is fully legible.
