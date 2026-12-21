# Le Figaro personal advertisement (AF), 1895-07-11 (catalogue 6178)

Status: read in part (3/11 words = 27.3% exact in replay; 8 marked telegraphic abbreviations; 27/32 units exact).

## Overview
- **Source**: Didier Müller Gallica crop `https://www.apprendre-en-ligne.net/crypto/Figaro/1895/18950711-AF.jpg` (`SHA-256: c50f31bf0261376d55be1a403a0983b2719d2f6d14e7e30986ffd00fef801528`, linked in `sources.tsv`; not redistributed).
- **Prior art**: Prior reading published in `Dani-Navarr0/Ciphers` (`first_break: false`, `read from existing decipherment`).

## Transcription doubts
- none: all 32 printed letters are clear on the Gallica crop; bracketed letters in `reading.md` are editorial expansions of telegraphic French abbreviations.

## Remaining gaps
- `8 abbreviated telegraphic French words` — abbreviated stems expanded in brackets in `reading.md` (blocker: open-codes).

## Escalation
- [x] siblings: Checked Didier Müller index and catalogue; standalone Caesar notice grouped in this 4-notice standalone batch.
- [x] clear-pages: Checked Gallica crop (`sources.tsv`); no cleartext translation accompanies the notice.
- [x] known-keys: Applied the Caesar shift table verified against `Dani-Navarr0/Ciphers`.
- [x] print: Cross-checked Didier Müller index and `Dani-Navarr0/Ciphers`.
- [x] key-rebuild: 27/32 alphabetic units decode mechanically; remaining word-level brackets are telegraphic abbreviations.
- [x] retry: Verified via `replay.py` and `docs/_replay.py --check` (0 unmarked).
