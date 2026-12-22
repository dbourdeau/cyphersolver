# Notes on figaro1879oct05 (Le Figaro, 1879-10-05, Catalogue #5863)

## Overview
Printed personal notice under rubric `L. R. G.` in *Le Figaro* (1879-10-05). The cipher replaces the ten highest-frequency French letters (`a, e, i, l, n, o, r, s, t, u`) with digits `0–9` while leaving all other consonants in plaintext:
- Digits: `0=l, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 8=o, 9=u`.
- Ciphertext (37 signs, 14 distinct): `76c90611763v42b2656c72p4723m200b42367`
- Reading: Reçu lettres, vai[s] bien, écri[s] Paris, mill[e] baiser[s].

## Prior art
Daniel Navarro Leiva (`daniel-navarro-leiva`) published a proposed reading of the 1879–1882 L. R. G. family (`Dimanche 5.10.1879 - 18791005-LRG.md`), pointed out by Craig Vander Galien (`vandergalien`, issue #2435). Here the notice was independently transcribed from the Gallica facsimile crop, mechanically decoded with the verified L. R. G. key, and confirmed with a 5,000-trial permutation control (`first_break: false`).

## Transcription doubts
- `v42`, `6c72`, `m200`, `b42367` (`(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `vai[s]`, `ecri[s]`, `mill[e]`, `baiser[s]`; checked: image, decode; all 37 printed signs are sharp and unambiguous, with silent final letters intentionally elided by the sender to fit one paid line and marked with bracketed editorial expansions in `reading.md`.

## Escalation
- [x] siblings: Cross-verified across the 1879–1880 L. R. G. sequence (`5849`, `5851`, `5853`, `5856`, `5862`, `5863`, `5566`), confirming the stable `0=l` table from 29 August 1879 onward.
- [x] clear-pages: No accompanying plaintext key or solution appears on the newspaper page.
- [x] known-keys: Matches the 1879–1882 L. R. G. digit-substitution table (`0–9` for high-frequency letters, consonants in clear).
- [x] print: Directly verified from Didier Müller's Gallica facsimile crop archived in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] key-rebuild: Independently confirmed via French character-trigram scoring and 5,000-trial permutation control (0 exceedances).
- [x] retry: Mechanical replay via `docs/_replay.py figaro1879oct05 --check` reproduces with `unmarked 0 (0.0%)`.
- [n/a] physical: No archival visit required; the Gallica print crop is fully legible.
