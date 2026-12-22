# Notes on figaro1882jul14 (Le Figaro, 1882-07-14, Catalogue #5740)

## Summary

Two uninterrupted mixed-character lines in *Le Figaro* (14 July 1882), using the 1879–1882 *L. R. G.* digit-substitution system (`0=l, 1=t, 2=i, 3=s, 4=a, 5=n, 6=e, 7=r, 9=o`, with remaining consonants left in clear). The drop-cap `M` is not a separate rubric but the first letter of *Merci*. Blind French trigram hill-climbing independently recovered the full digit mapping and reproduced all 15 French words.

## Transcription doubts
- `d6o4` (Line 2, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `de la`; checked: image, decode; prints lowercase `o` instead of digit `0` (`= l`), transcribed as `o`; `key.tsv` gives `o` no value, so it is an open code and the reading marks `[l]a`.
- `f92.` (Line 2, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `foi` (*mille foi[s]*); checked: image, decode; final `3` (`= s`) omitted in print.
- `b265` (Line 1, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `bien`; checked: image, decode; slight ink fade on upper loop of `5` (`= n`), confirmed on zoomed crop.

## Escalation
- [x] siblings: Matches the *L. R. G.* 1879–1882 *Le Figaro* family (already documented in `targets/figaro1879aug16` through `targets/figaro1879oct05`).
- [x] clear-pages: All 80 characters are sharp and legible in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] known-keys: Blind hill-climbing independently recovered the exact *L. R. G.* digit key; matches the prior proposed reading by Daniel Navarro Leiva (`Vendredi 14.7.1882 - 18820714-M.md`).
- [x] print: Verified against Didier Müller's Gallica facsimile crop (`18820714-M.jpg`); noted the compositor `o`/`0` substitution in *la* and dropped final `3` in *fois*.
- [x] key-rebuild: Rebuilt the full 18-symbol mapping (`0–7, 9` and 8 cleartext consonants) from scratch via blind French trigram optimization.
- [n/a] retry: Not needed; first-pass optimization recovered 100% of the message.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every glyph.
