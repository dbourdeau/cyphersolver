# Notes on figaro1882jul18 (Le Figaro, 1882-07-18, Catalogue #5741)

## Summary

Two uninterrupted mixed-character lines in *Le Figaro* (18 July 1882), using the 1882 *L. R. G.* digit-substitution family (`0=l, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 8=u, 9=o`, matching `targets/figaro1882jul14` from four days earlier, with remaining consonants in clear). The drop-cap `C` is the initial letter of *Comment*. All 80 signs decode cleanly into 17 French words.

## Transcription doubts
- `982` (Line 1, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `[qui]`; checked: image, decode; prints digit `9` (`= o`) instead of plaintext lowercase `q` (`oui` -> `[qui]`), the same typesetter `9`/`q` confusion seen in other L. R. G. notices (`5853`, `5862`).

## Escalation
- [x] siblings: Direct sibling of `targets/figaro1882jul14` (#5740, published four days earlier on 14 July 1882 with the identical `8=u, 9=o` variant of L. R. G.) and `targets/figaro1880jul05` (#5566).
- [x] clear-pages: All 80 printed signs are sharp and unambiguous in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] known-keys: Applied the 1882 *L. R. G.* digit-substitution key; matches the prior proposed reading by Daniel Navarro Leiva (`Mardi 18.7.1882 - 18820718.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18820718.jpg`); documented `982` (`oui` -> *qui*) and literal `s` in `s95` (*son*).
- [x] key-rebuild: Verified every digit and consonant independently without overfitting.
- [n/a] retry: Not needed; first-pass application decoded all 17 words cleanly.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
