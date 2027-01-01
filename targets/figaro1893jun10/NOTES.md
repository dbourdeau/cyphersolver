# Le Figaro Mimi personal cipher notice, 1893-06-10 (Catalogue #7216)

Status: no write-up (read from existing decipherment; by Reinhard, 29 Nov 2026, with reservations, and Daniel Navarro Leiva, 13 Dec 2026). Measured: read in part (3 of 13 words whole and sure, 23.1%; 8 clipped words with supplied letters; `pl` and `lev` left open; `first_break: false`, `read from existing decipherment`).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Overview
- **Source**: *Le Figaro*, 1893-06-10, personal notices (`Mimi`), BnF Gallica `ark:/12148/cb34355551z/date18930610`, Didier Müller crop `18930610-Mimi.jpg` (SHA-256 `4184b3e227ee629e7fb9a9855f5434e0ce822e00cefdbbe3317dae7189b463c1`; linked in `sources.tsv`, not redistributed).
- **Cipher**: Standard 26-letter Caesar shift (encipher `-9`, decipher `+9`).
- **Prior art**: Reinhard read this notice on 29 Nov 2026 (`aureleindicia/figaro-cryptogrammes`, `dechiffrements/preuves/prioreprise-20261129/lectures-p2-suite.tsv` line 9, Caesar +9, with reservations). Daniel Navarro Leiva published it with the same key (`-9`, decipher `+9`) on 13 Dec 2026 (`Dani-Navarr0/Ciphers`, `Solved/Le Figaro/1876-1900 simple keys/Samedi 10.6.1893 - 18930610-Mimi.md`). Didier Müller also lists three earlier *Mimi* notices (26 Apr, 3 and 6 May 1893) decrypted with the same key.

## Reading
- Mechanical output: `te prep lg letp mard a pl lev tad jr e nuit`
- Reading: *Mimi. Te prép[are] l[on]g[ue] let[tre] p[our] mard[i] à pl. lev. [...] ; t'ad[ore] j[ou]r e[t] nuit.* (`letp` = `let[tre] p[our]`, `tad` = `t'ad[ore]`, matching the writer's other ads).

## Transcription doubts
- **L01 `pl lev`**: read: `pl` `lev`, left open; checked: image, decode. Navarro Leiva proposes *pl[us]* or *pl[us tard]* with a question mark; Reinhard leaves it open. Nothing shows that it is a place.
- **L01 telegraphic abbreviations (`prep`, `lg`, `letp`, `mard`, `tad`, `jr`, `e`)**: read: `prep[are] [longue] [lettre] [pour] mard[i] ... [tadore] [jour] e[t]`; checked: image, decode.

## Remaining gaps
- 8 of 13 words are clipped, with supplied letters in brackets, and `pl lev` is open - blocker: too-short; the Caesar shift (decipher `+9`) decodes every printed letter unambiguously, and no fuller expansion is present in the printed notice.

## Escalation
- [x] siblings: Checked earlier *Mimi* notices on Didier Müller's site (26 Apr, 3 and 6 May 1893) and Navarro Leiva's `18930610-Mimi.md` (13 Dec 2026).
- [x] clear-pages: Verified crop hash against live `apprendre-en-ligne.net` file (`4184b3e227ee629e7fb9a9855f5434e0ce822e00cefdbbe3317dae7189b463c1`) and BnF Gallica issue.
- [x] known-keys: Confirmed the same Caesar shift (encipher `-9`) used across the 1893 *Mimi* correspondence.
- [x] print: Checked BnF Gallica *Le Figaro* 1893-06-10 and Navarro Leiva's published transcription.
- [x] key-rebuild: All 26 letters fixed by the Caesar shift (decipher `+9`); 5,000-trial control passes (0/5,000 exceedances).
- [x] retry: Re-examined `letp` (`let[tre] p[our]`) and `tad` (`t'ad[ore]`) against sibling *Mimi* notices.
- [n/a] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
