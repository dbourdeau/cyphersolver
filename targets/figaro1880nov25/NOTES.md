# Notes on figaro1880nov25 (Le Figaro, 1880-11-25, Catalogue #5580)

## Summary

A two-line personal notice under rubric `7.` in *Le Figaro* (25 November 1880), mixing abbreviated French cleartext (`Ec. seul. 1 ... G. J. ... N'écrir. p. jam. let.`) with 15 enciphered alphabetic tokens (49 ciphertext letters total). Blind simulated annealing recovered a clean **25-letter French Atbash** (reverse alphabet `a–z` omitting `w`: `a↔z, b↔y, c↔x, d↔v, e↔u, f↔t, g↔s, h↔r, i↔q, j↔p, k↔o, l↔n, m↔m`).

## Transcription doubts
- `j'zhf.` (Line 2, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `part` (*part lundi*); checked: image, decode; the original prints an apostrophe between `j` and `zhf`, while under 25-letter Atbash `jzhf` decodes mechanically to `part` with zero character alteration.
- `G. J.` (Line 2, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `G. J.` (cleartext initials); checked: image, decode; capitalized initials with periods preserved as cleartext framing (under Atbash they would yield `S. P.`).
- `nqs.`, `zttuxf.`, `zef.` (`(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `lig`, `affect`, `aut`; checked: image, decode; standard French telegraphic abbreviations (*ligne*, *affectueusement*, *autant*).

## Escalation
- [x] siblings: Checked the *Le Figaro* rubric `7` notices (e.g. 1880-08-07); the August notice uses a separate system, while this 25 November notice is self-contained under 25-letter Atbash.
- [x] clear-pages: All 49 enciphered letters and cleartext framing are sharp and fully legible in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] known-keys: Blind simulated annealing independently recovered the 25-letter French Atbash; matches the prior proposed reading by Daniel Navarro Leiva (`Jeudi 25.11.1880 - 18801125-7.md`).
- [x] print: Checked against Didier Müller's Gallica facsimile crop (`18801125-7.jpg`); no print damage or missing glyphs.
- [x] key-rebuild: Rebuilt the full 25-letter Atbash involution from scratch and verified all 16 observed ciphertext letters against the exact reverse alphabet omitting `w`.
- [n/a] retry: Not needed; first-pass simulated annealing and exact involution check reproduced all 15 cipher words (100%).
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character cleanly.
