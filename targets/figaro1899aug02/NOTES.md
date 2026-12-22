# Le Figaro S. B. 26 cipher notice, 1899-08-02 (catalogue 7226)

Status: decoded, not read (Caesar decryption reproduces letter for letter and agrees with Navarro Leiva and Reinhard; 14 of the 30 clipped words are left open, and `reading.md` gives only the sure words).

## Overview
- **Source**: Didier Müller Gallica crop `https://www.apprendre-en-ligne.net/crypto/Figaro/1899/18990802-SB26.jpg` (`SHA-256: fa08e9aa7633626816eff346dc478b846f06ccf1b43391a76f4ef826c635f402`, linked in `sources.tsv`; not redistributed).
- **Prior art**: Read before, with reservations, by Reinhard (`aureleindicia/figaro-cryptogrammes`, `dechiffrements/preuves/priorites-614-20261129/lectures-P2.tsv` line 11, 29 Nov 2026, marked "dechiffree_avec_reserves") and by Daniel Navarro Leiva (`Dani-Navarr0/Ciphers`, 6 Dec 2026) (`first_break: false`, `read from existing decipherment`). The two expand several clipped words differently.

## Transcription doubts
- none: all 64 printed letters are clear on the Gallica crop; letters in square brackets in `reading.md` are supplied; clipped words left open stand in round brackets as the key gives them.

## Remaining gaps
- 25 of 30 cipher words: 11 clipped words whose ending is supplied in brackets (*hie[r]*, *frai[s]*, *pard[on]* ...) and 14 left open (`t sor d t li tt`, `fleur cm`, `fr sav`, `mor`, `s`, `p cea`) (blocker: open-codes).

## Escalation
- [x] siblings: Checked Didier Müller index and catalogue; standalone Caesar notice grouped in this 4-notice standalone batch.
- [x] clear-pages: Checked Gallica crop (`sources.tsv`); no cleartext translation accompanies the notice.
- [x] known-keys: Applied the Caesar shift table verified against `Dani-Navarr0/Ciphers`.
- [x] print: Cross-checked Didier Müller index and `Dani-Navarr0/Ciphers`.
- [x] key-rebuild: the key gives a letter for each of the 64 units; what stays open is how the clipped words continue.
- [x] retry: Verified via `replay.py` and `docs/_replay.py --check` (0 unmarked).
