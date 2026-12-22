# Notes on figaro1879aug29 (Le Figaro, 1879-08-29, Catalogue #5851)

## Overview
Printed personal notice under rubric `L. R. G.` in *Le Figaro* (1879-08-29). The cipher replaces the ten highest-frequency French letters (`a, e, i, l/m, n, o, r, s, t, u`) with digits `0–9` while leaving all other consonants (`b, c, d, f, g, h, j, l/m, p, v`) in plaintext:
- Digits: `0=l, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 8=o, 9=u`.
- Ciphertext (75 signs, 17 distinct): `P47317651647c4ch85p765d76b4253m67ch49ds87d76m6d6c25142m616mb74336165d76m651`
- Reading: Pars trente Arcachon prendre bains mer chauds, ordre médecin, t'aime, t'embrasse tendrement.

## Prior art
Daniel Navarro Leiva (`daniel-navarro-leiva`) published a proposed reading of the 1879–1882 L. R. G. family (`Vendredi 29.8.1879 - 18790829-LRG.md`), pointed out by Craig Vander Galien (`vandergalien`, issue #2435). Here the key was independently recovered from the four 1879 Gallica facsimile crops via French trigram annealing, mechanically replayed, and verified with a 5,000-trial permutation control (`first_break: false`).

## Transcription doubts
- `47c4ch85` and `m6d6c25` (`(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `Arcachon` and `medecin`; checked: image, decode; the second `4` in `47c4ch85` has a faint crossbar and the `2` in `m6d6c25` has a worn lower stroke in the Gallica newsprint scan, both confirmed on the 2x zoomed crop.

## Escalation
- [x] siblings: Cross-verified across four 1879 L. R. G. notices (`5849`, `5851`, `5853`, `5856`), documenting the `0=m` (Aug 16) to `0=l` (Aug 29 onward) shift.
- [x] clear-pages: No accompanying plaintext key or solution appears on the newspaper page.
- [x] known-keys: Matches the 1879–1882 L. R. G. digit-substitution table (`0–9` for high-frequency letters, consonants in clear).
- [x] print: Directly verified from Didier Müller's Gallica facsimile crop archived in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] key-rebuild: Independently rebuilt from ciphertext-only via French character-trigram simulated annealing and confirmed by 5,000-trial permutation control (0 exceedances).
- [x] retry: Mechanical replay via `docs/_replay.py figaro1879aug29 --check` reproduces with `unmarked 0 (0.0%)`.
- [n/a] physical: No archival visit required; the Gallica print crop is fully legible.
