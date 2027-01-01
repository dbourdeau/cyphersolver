# Le Figaro P. cipher notice, 1899-10-14 (catalogue 7227)

Status: no write-up (read from existing decipherment; by Reinhard, 29 Nov 2026, with reservations, and Daniel Navarro Leiva, 6 Dec 2026). Measured: read in part (3/13 words = 23.1% exact in replay; 10 marked telegraphic abbreviations; 33/34 units exact).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Overview
- **Source**: Didier Müller Gallica crop `https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18991014-P.jpg` (`SHA-256: 14bb10c1f619b8f13afebf1cfcb03fa7493d989ef206f456dc8a0da871a20e9e`, linked in `sources.tsv`; not redistributed).
- **Prior art**: Read before, with reservations, by Reinhard (`aureleindicia/figaro-cryptogrammes`, `dechiffrements/preuves/priorites-614-20261129/lectures-P2.tsv` line 10, 29 Nov 2026, marked "dechiffree_avec_reserves") and by Daniel Navarro Leiva (`Dani-Navarr0/Ciphers`, 6 Dec 2026) (`first_break: false`, `read from existing decipherment`).

## Transcription doubts
- none: all 34 printed letters are clear on the Gallica crop; bracketed letters in `reading.md` are editorial expansions of telegraphic French abbreviations.

## Remaining gaps
- `10 abbreviated telegraphic French words` — abbreviated stems expanded in brackets in `reading.md` (blocker: open-codes). `ce tai` is uncertain: Reinhard leaves it open, Navarro Leiva takes it as *ce [que] t'ai*.

## Escalation
- [x] siblings: Checked Didier Müller index and catalogue; standalone Caesar notice grouped in this 4-notice standalone batch.
- [x] clear-pages: Checked Gallica crop (`sources.tsv`); no cleartext translation accompanies the notice.
- [x] known-keys: Applied the Caesar shift table verified against `Dani-Navarr0/Ciphers`.
- [x] print: Cross-checked Didier Müller index and `Dani-Navarr0/Ciphers`.
- [x] key-rebuild: 33/34 alphabetic units decode mechanically; remaining word-level brackets are telegraphic abbreviations.
- [x] retry: Verified via `replay.py` and `docs/_replay.py --check` (0 unmarked).
