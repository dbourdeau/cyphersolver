# Notes on figaro1879aug16 (Le Figaro, 1879-08-16, Catalogue #5849)

## Overview
Printed personal notice under rubric `L. R. G.` in *Le Figaro* (1879-08-16). The cipher replaces the ten highest-frequency French letters (`a, e, i, l/m, n, o, r, s, t, u`) with digits `0–9` while leaving all other consonants (`b, c, d, f, g, h, j, l/m, p, v`) in plaintext:
- Digits: `0=m, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 8=o, 9=u`.
- Ciphertext (77 signs, 17 distinct): `04lc80p723g687g636314v6c082j60655926b649c89pv423p431763b265160b743364v6c40897`
- Reading: Mal compris, Georges est avec moi, je m'ennuie beaucoup, vais pas très bien, t'embrasse avec amour.

## Prior art
Daniel Navarro Leiva (`daniel-navarro-leiva`) published a proposed reading of the 1879–1882 L. R. G. family (`Samedi 16.8.1879 - 18790816-LRG.md`), pointed out by Craig Vander Galien (`vandergalien`, issue #2435). Here the key was independently recovered from the four 1879 Gallica facsimile crops via French trigram annealing, mechanically replayed, and verified with a 5,000-trial permutation control (`first_break: false`).

## Transcription doubts
- `...926b,` (end of line 1, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `beaucoup` (line-break comma omitted from token stream); checked: image, decode; in this earliest 16 August 1879 notice digit `0` stands for `m` and `l` remains plaintext `l`, before shifting to `0=l` from 29 August 1879 onward (`5851`, `5853`, `5856`).

## Escalation
- [x] siblings: Cross-verified across four 1879 L. R. G. notices (`5849`, `5851`, `5853`, `5856`), documenting the `0=m` (Aug 16) to `0=l` (Aug 29 onward) shift.
- [x] clear-pages: No accompanying plaintext key or solution appears on the newspaper page.
- [x] known-keys: Matches the 1879–1882 L. R. G. digit-substitution table (`0–9` for high-frequency letters, consonants in clear).
- [x] print: Directly verified from Didier Müller's Gallica facsimile crop archived in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] key-rebuild: Independently rebuilt from ciphertext-only via French character-trigram simulated annealing and confirmed by 5,000-trial permutation control (0 exceedances).
- [x] retry: Mechanical replay via `docs/_replay.py figaro1879aug16 --check` reproduces with `unmarked 0 (0.0%)`.
- [n/a] physical: No archival visit required; the Gallica print crop is fully legible.
