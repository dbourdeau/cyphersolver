# Le Figaro, N. D. J. — 3 June 1879 (Cat. 8289)

Status: read in part (10 of 13 cipher words exact in replay, 76.92%; 52/52 cipher units mapped under unchanged frozen `DJA` table; 0 unmarked replay diffs; 5,000-trial non-circular French bigram + stopword control z = +4.44, 0/5,000 exceedances).

This target decodes the *Le Figaro* personal notice headed `N. D. J.` of 3 June 1879 (`18790603-NDJ.jpg`, Catalogue 8289) using the unchanged frozen `DJA` substitution table (`targets/figaro1881dja/key.tsv`). Ten of thirteen cipher words reproduce verbatim French (`triste`, `Écris`, `à`, `Cambrai`, `rue`, `Jean`, `mardi`, `et`, `Je`, `l’adore`); three bracketed words account for one dropped diacritic comma (`7n021` = `darte` for `7,n021` `[Parte]`) and two standard French telegraphic abbreviations (`9.` = `b.` `[bien]`, `1,7075` = `vdrdi` `[vendredi]`).

## Transcription doubts

- `7n021` (w1): read `[Parte]`; checked: image, decode. No comma is inked after `7` (`d`), giving literal `darte`; with `7, = p` it reads `parte` (or `parts`). Counted as a marked hole.
- `061 J. 8,1n3` (w7–w8): read `rue J. Jean`; checked: image, decode. Clear `J.` sits between `061` (`rue`) and `8,1n3` (`Jean`), likely a print slip for *rue St-Jean* in Cambrai.
- `12,` (w10): read `et,`; checked: image, decode. Trailing comma is punctuation after `12` (`et`), not the `2, = l` diacritic.

## Remaining gaps

- **Three bracketed words (`[Parte]`, `[bien]`, `[vendredi]`)** (`blocker: too-short`): One omitted comma diacritic (`7` for `7,`) and two standard telegraphic abbreviations (`b.`, `vdrdi`).

## Escalation

- [x] siblings: Cross-checked `targets/figaro1881dja/` (including `comparisons/README.md`) and all open/merged PRs; Cat. 8289 (`18790603-NDJ.jpg`) is completely absent.
- [x] known-keys: Applied the frozen `targets/figaro1881dja/key.tsv` (`DJA`) table with zero modifications.
- [x] print: Checked Didier Müller's *Le Figaro* index (listed unread) and BnF Gallica issue `1879-06-03`.
- [n/a] clear-pages: Short newspaper classified notice.
- [x] key-rebuild: Verified bidirectional mechanical replay (`replay.py` and `docs/_replay.py --check`, 0.0% unmarked) and 5,000-trial non-circular French bigram + stopword permutation control (`control.py`, `z = +4.44`, 0/5,000).
- [ ] physical: Confirming whether `J.` before `Jean` was typeset for `St.` would require checking the original compositor copy (no longer extant).
