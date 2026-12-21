# Notes on figaro1879sep02 (Le Figaro, 1879-09-02, Catalogue #5853)

## Overview
Printed personal notice under rubric `L. R. G.` in *Le Figaro* (1879-09-02). The cipher replaces the ten highest-frequency French letters (`a, e, i, l/m, n, o, r, s, t, u`) with digits `0–9` while leaving all other consonants (`b, c, d, f, g, h, j, l/m, p, v`) in plaintext:
- Digits: `0=l, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 8=o, 9=u`.
- Ciphertext (37 signs, 14 distinct): `7h9m6p47399606178236c72347c4ch85p8316`
- Reading: Rhume, pars [q]ue le trois, écris Arcachon poste.

## Prior art
Daniel Navarro Leiva (`daniel-navarro-leiva`) published a proposed reading of the 1879–1882 L. R. G. family (`Mardi 2.9.1879 - 18790902-LRG.md`), pointed out by Craig Vander Galien (`vandergalien`, issue #2435). Here the key was independently recovered from the four 1879 Gallica facsimile crops via French trigram annealing, mechanically replayed, and verified with a 5,000-trial permutation control (`first_break: false`).

## Transcription doubts
- `996` (position 10, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `[q]ue`; checked: image, decode; position 10 prints digit `9` (`u`) instead of plaintext letter `q`, a standard typesetter confusion between `9` and `q`, faithfully transcribed as `9` and marked `[q]ue` in `reading.md`.

## Escalation
- [x] siblings: Cross-verified across four 1879 L. R. G. notices (`5849`, `5851`, `5853`, `5856`), documenting the `0=m` (Aug 16) to `0=l` (Aug 29 onward) shift.
- [x] clear-pages: No accompanying plaintext key or solution appears on the newspaper page.
- [x] known-keys: Matches the 1879–1882 L. R. G. digit-substitution table (`0–9` for high-frequency letters, consonants in clear).
- [x] print: Directly verified from Didier Müller's Gallica facsimile crop archived in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] key-rebuild: Independently rebuilt from ciphertext-only via French character-trigram simulated annealing and confirmed by 5,000-trial permutation control (0 exceedances).
- [x] retry: Mechanical replay via `docs/_replay.py figaro1879sep02 --check` reproduces with `unmarked 0 (0.0%)`.
- [n/a] physical: No archival visit required; the Gallica print crop is fully legible.
