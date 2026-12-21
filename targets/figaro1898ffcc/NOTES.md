# Le Figaro FFCC cipher notice, 1898-09-03 (Catalogue #6140)

Status: no write-up (read from existing decipherment; 4/4 words = 100.0% exact, 26/26 letters, 0 holes)

## Overview
- **Source**: *Le Figaro*, 1898-09-03, personal notices (`FFCC.`), BnF Gallica `ark:/12148/cb34355551z/date18980903`, Didier Müller crop `18980903-FFCC.jpg` (SHA-256 `f30532160720ef8606448df0ae67d46738016ec93f5c7d84555a32cb1d7b151d`; linked in `sources.tsv`, not redistributed).
- **Cleartext framing**: `FFCC. Trist. ss. nouv. de t. Pens. te quit. pas. Libr. 18. Paris. ... Tds.`
- **Cipher**: 25-letter Caesar shift (W omitted; encrypt `+5`, decrypt `-5`).
- **Prior art**: Pointer via issue `#2466` to Daniel Navarro Leiva (`Dani-Navarr0/Ciphers`, `18980903-FFCC.md`), who published the key and the reading; no line for this notice was found in Reinhard's `aureleindicia/figaro-cryptogrammes` (CATALOGUE.md and transcriptions.tsv at 06406c39); `first_break: false`. This target supplies the visual transcription verified against Müller's crop, explicit `key.tsv`, mechanical replay (`replay.py`), and 5,000-trial control (`z = 6.62`, 0/5,000 exceedances).

## Reading
- Ciphertext: `Xfxjhtaxz. hqjxrtsz js fxltssj.`
- Mechanical output: `rarecourt clermont en argonne`
- Modernized French: *Rarécourt, Clermont-en-Argonne.* (adjacent communes in Meuse, France).

## Transcription doubts
- None; all 26 letters on `18980903-FFCC.jpg` are crisp and unambiguous.

## Remaining gaps
- not-attempted: 6138 (1898-05-12), the FFCC sibling with the same key, not yet in the folder.

## Escalation
- [x] Checked sibling *Le Figaro* `FFCC` notices: `#6138` of 1898-05-12 (15 cipher letters, the same key in Navarro Leiva's FFCC family) is not yet in the folder. The key is published and shared, so it needs no permutation test; it is listed under Remaining gaps.
- [x] Verified against Didier Müller's Gallica crop (full SHA-256 in `sources.tsv`; crop not redistributed).
- [ ] Physical archive inspection (not applicable; printed newspaper available on BnF Gallica).
