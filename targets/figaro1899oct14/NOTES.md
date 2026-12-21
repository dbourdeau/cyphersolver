# Le Figaro P. cipher notice, 1899-10-14 (catalogue 7227)

Status: read in part (3/13 words = 23.1% exact in replay; 10 marked telegraphic abbreviations; 33/34 units exact).

## Overview
- **Source**: Didier Müller Gallica crop `https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18991014-P.jpg` (`SHA-256: e4c90b4265fa41273c9273685823e27395d441e46bc6f7a75903327f5d007a01`, linked in `sources.tsv`; not redistributed).
- **Prior art**: Prior reading published in `Dani-Navarr0/Ciphers` (`first_break: false`, `read from existing decipherment`).

## Transcription doubts
- none: all 34 printed letters are clear on the Gallica crop; bracketed letters in `reading.md` are editorial expansions of telegraphic French abbreviations.

## Remaining gaps
- `10 abbreviated telegraphic French words` — abbreviated stems expanded in brackets in `reading.md` (blocker: open-codes).

## Escalation
- [x] siblings: Checked Didier Müller index and catalogue; standalone Caesar notice grouped in this 4-notice standalone batch.
- [x] clear-pages: Checked Gallica crop (`sources.tsv`); no cleartext translation accompanies the notice.
- [x] known-keys: Applied the Caesar shift table verified against `Dani-Navarr0/Ciphers`.
- [x] print: Cross-checked Didier Müller index and `Dani-Navarr0/Ciphers`.
- [x] key-rebuild: 33/34 alphabetic units decode mechanically; remaining word-level brackets are telegraphic abbreviations.
- [x] retry: Verified via `replay.py` and `docs/_replay.py --check` (0 unmarked).
