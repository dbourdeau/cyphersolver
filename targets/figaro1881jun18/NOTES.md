# Notes on figaro1881jun18 (Le Figaro, 1881-06-18, Catalogue #5686)

## Summary

A three-line personal notice under rubric `83.` in *Le Figaro* (18 June 1881), consisting of 16 period-delimited alphanumeric groups (72 signs total, `IC = 0.0736`). Cross-language blind simulated annealing identified the plaintext as **Italian** under a clean 17-letter monoalphabetic substitution (`8=a, 0/o=b, 7=c, 2=d, 4=e, 1=f, 6=g, 3=i, 5=l, b=m, c=n, g=o, d=p, e=r, f=s, h=t, x=u`): *Capito bene, mia adorata Lucia. Compra sempre Figaro sabato e martedì. Ti mando un bacio. T.*

## Transcription doubts
- `o4c4` (word `bene`) - read: `[b]ene` (printer's slip: letter `o` printed for digit `0` = `b`, counted as a marked correction); checked: image, decode, Navarro Leiva.
- `o4c4.` (Line 1 word 2, `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`) - read: `bene` (typesetter `o` for `0`); checked: image, decode; prints lowercase letter `o` instead of digit `0` (whereas `f808hg.` = *sabato* and `0873g.` = *bacio* print digit `0`), both faithfully transcribed and mapped to `b` in `key.tsv`.

## Escalation
- [x] siblings: Standalone Italian notice under rubric `83.`; all 16 words resolve internally without needing sibling notices.
- [x] clear-pages: Every printed character across all three lines is sharp in `(Didier Müller crop linked with SHA-256 in sources.tsv; not republished)`.
- [x] known-keys: Blind Italian simulated annealing recovered the entire key from ciphertext-only; matches the prior proposed reading by Daniel Navarro Leiva (`Samedi 18.6.1881 - 18810618-83.md`).
- [x] print: Verified against Didier Müller's Gallica crop (`18810618-83.jpg`); documented the single `o`/`0` glyph variant in `o4c4`.
- [x] key-rebuild: Built `key.tsv` from scratch directly from the Italian plaintext recovery and verified full mechanical replay.
- [n/a] retry: Not needed; first-pass cross-language simulated annealing broke the Italian plaintext cleanly.
- [n/a] physical: No physical archival visit needed.
