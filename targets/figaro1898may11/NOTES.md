# Le Figaro personal advertisement (unheaded cipher), 1898-05-11 (catalogue 6137)

Status: no write-up (read from existing decipherment; by Reinhard and Daniel Navarro Leiva). Measured: read in part (4/13 words = 30.8% exact in replay; 9 marked telegraphic abbreviations; 30/30 units exact).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Overview
- **Source**: Didier Müller Gallica crop `https://www.apprendre-en-ligne.net/crypto/Figaro/1898/18980511.jpg` (`SHA-256: 7c70e56844ecb02f5a47ef2fb20d7d9f68250d8b07bb7d48a740cc20d85c0ee9`, linked in `sources.tsv`; not redistributed).
- **Prior art**: Read before by Reinhard (`aureleindicia/figaro-cryptogrammes`, `dechiffrements/CATALOGUE.md` line 293) and by Daniel Navarro Leiva (`Dani-Navarr0/Ciphers`) (`first_break: false`, `read from existing decipherment`).

## Transcription doubts
- none: all 30 printed letters are clear on the Gallica crop; bracketed letters in `reading.md` are editorial expansions of telegraphic French abbreviations.

## Remaining gaps
- `9 abbreviated telegraphic French words` — abbreviated stems expanded in brackets in `reading.md` (blocker: open-codes). The closing `T. a. l.` is also open.

## Escalation
- [x] siblings: Checked Didier Müller index and catalogue; standalone Caesar notice grouped in this 4-notice standalone batch.
- [x] clear-pages: Checked Gallica crop (`sources.tsv`); no cleartext translation accompanies the notice.
- [x] known-keys: Applied the Caesar shift table verified against `Dani-Navarr0/Ciphers`.
- [x] print: Cross-checked Didier Müller index and `Dani-Navarr0/Ciphers`.
- [x] key-rebuild: 30/30 alphabetic units decode mechanically; remaining word-level brackets are telegraphic abbreviations.
- [x] retry: Verified via `replay.py` and `docs/_replay.py --check` (0 unmarked).
