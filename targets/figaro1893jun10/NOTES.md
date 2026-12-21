# Le Figaro Mimi cipher notice, 1893-06-10 (Catalogue #7216)

Status: read in part (3/12 words = 25.0% exact in replay, 9 marked telegraphic French abbreviations; 32/32 alphabetic units exact; first break of Caesar +9 key).

## Overview
- **Source**: *Le Figaro*, 10 June 1893, *Correspondances personnelles* (`Mimi.`), Didier Müller crop `18930610-Mimi.jpg` (`https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930610-Mimi.jpg`, `SHA-256: 1b264fe6d57e64217a819604b6345162377adf7ae1375bcdb058049661d3d481`, linked in `sources.tsv`; not redistributed).
- **Cipher**: Standard 26-letter Caesar shift (encrypt `-9`, decrypt `+9 mod 26`), recovered ciphertext-only via exhaustive 26-shift sweep.
- **Prior art**: None — listed as unresolved on Didier Müller's index, vetted open in catalogue #7216, and verified absent from `Dani-Navarr0/Ciphers` and `aureleindicia/figaro-cryptogrammes`.
- **Mechanical output**: `te prep lg letp mard a pl lev tad jr e nuit`
- **Expanded French**: *Mimi. Te prép[are] l[on]g le t[em]p[s], mard[i] à pl[ace] lev[er] ta[r]d, j[ou]r e[t] nuit.*

## Transcription doubts
- `givg cx cvkg driu gc cvm kru ai v` (L01, 9 abbreviated words) - read: `prep[are]`, `l[on]g`, `le t[em]p[s]`, `mard[i]`, `pl[ace]` (or `pl[us]`), `lev[er]`, `ta[r]d`, `j[ou]r`, `e[t]`; checked: image, decode (all 32 printed letters are crisp on the Gallica crop; bracketed letters represent editorial expansions of telegraphic French abbreviations, so `pl` and `lev` admit alternate expansions).

## Remaining gaps
- `9 telegraphic French abbreviations` (`prep`, `lg`, `letp`, `mard`, `pl`, `lev`, `tad`, `jr`, `e`) — abbreviated French stems expanded in brackets in `reading.md` (blocker: open-codes).

## Escalation
- [x] siblings: Checked Didier Müller index and catalogue #7216 vetting notes; other *Mimi* notices on different dates use different ciphertexts.
- [x] clear-pages: Checked Gallica crop `18930610-Mimi.jpg`; only the heading `Mimi.` is cleartext.
- [x] known-keys: Exhaustive 26-shift Caesar sweep uniquely yields shift `+9` (no other shift produces French words).
- [x] print: Verified absent from `Dani-Navarr0/Ciphers` and `aureleindicia/figaro-cryptogrammes`.
- [x] key-rebuild: All 32/32 cipher letters decode mechanically under the fixed Caesar `+9` shift; remaining word-level brackets are telegraphic abbreviations.
- [x] retry: Verified via `replay.py` and `docs/_replay.py --check` (`0` unmarked).
