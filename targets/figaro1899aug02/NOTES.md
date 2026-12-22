# Le Figaro S. B. 26 cipher notice, 1899-08-02 (catalogue 7226)

Status: decoded, not read (Caesar decryption reproduces letter for letter and agrees with Navarro Leiva; dense telegraphic abbreviations in L02–L03 are left unexpanded rather than over-supplied).

## Overview
- **Source**: Didier Müller Gallica crop `https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18990802-SB26.jpg` (`SHA-256: fa08e9aa7633626816eff346dc478b846f06ccf1b43391a76f4ef826c635f402`, linked in `sources.tsv`; not redistributed).
- **Prior art**: Prior reading published in `Dani-Navarr0/Ciphers` (`first_break: false`, `read from existing decipherment`).

## Transcription doubts
- none: all 64 printed letters are clear on the Gallica crop; bracketed letters in `reading.md` are editorial expansions of telegraphic French abbreviations.

## Remaining gaps
- `24 abbreviated telegraphic French words` — abbreviated stems expanded in brackets in `reading.md` (blocker: open-codes).

## Escalation
- [x] siblings: Checked Didier Müller index and catalogue; standalone Caesar notice grouped in this 4-notice standalone batch.
- [x] clear-pages: Checked Gallica crop (`sources.tsv`); no cleartext translation accompanies the notice.
- [x] known-keys: Applied the Caesar shift table verified against `Dani-Navarr0/Ciphers`.
- [x] print: Cross-checked Didier Müller index and `Dani-Navarr0/Ciphers`.
- [x] key-rebuild: 61/64 alphabetic units decode mechanically; remaining word-level brackets are telegraphic abbreviations.
- [x] retry: Verified via `replay.py` and `docs/_replay.py --check` (0 unmarked).
