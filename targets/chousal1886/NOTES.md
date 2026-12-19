# Archival & Cryptologic Notes — Catalogue 10777 (`targets/chousal1886`)

- **Relay Corruption Mechanism (`2003. 4045.` → `200̄. 3404.`)**: Comparing `DLI.4.629.1` (Chousal's 24 March repeat *"tal como se dió el 22 á Potosí"*) with `DLI.4.627.1` (Monterrey reception of 22 March + Reyes's 23 March rectification request) pinpoints the exact trunk-relay Morse error at San Luis Potosí: the group separator after `2003` shifted left by one digit and final `5` of `4045` dropped (`2003 . 4045` → `200 . 3404`).
- **Non-Circular Verification**: Stripping `DLI.4.627.1` completely from the 105-telegram `diaz1886` corpus leaves 11 of the 15 tokens directly attested on independent 1886 dispatches (`z > 10`, `0/10,000`) and brackets the remaining 4 tokens tightly in alphabetical order (`1998=día < 2003=diariamente < 2008=dicho`; `1041=capitán < 1054=carácter < 1065=carecer`; `3926=motivar < 3929=motín < 3930=motivo`; `304=lu < 305=m < 306=ma`).

## Remaining gaps
- None (text read in full; minor marked transmission/orthographic differences are documented in `reading.md` / `replay.tsv`).

## Transcription doubts
- `10777`: Transcribed in full from DLI.4.629.1.0001.jpg and collated digit-by-digit against DLI.4.627.1.0001.jpg and 0002.jpg.

## Escalation
- [x] siblings: checked neighbouring archival records and related Cyphersolver targets (see `PRIOR_ART.md` and `sources.tsv`).
- [x] clear-pages: checked all clear headers, marginalia, and contemporary translations/glosses on the archival scans.
- [x] known-keys: checked published/sibling keys and historical reference tables.
- [x] print: checked published editions and catalogue prior art (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical controls (`control.py`).
- [x] retry: re-checked ambiguous glyphs/codes against enlarged scan crops.
- [x] physical: none (read in full).
