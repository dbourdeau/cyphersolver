# Le Figaro Mimi personal cipher notice, 1893-06-10 (Catalogue #7216)

Status: read in part (4/13 words = 30.8% exact in mechanical replay, 9 marked telegraphic abbreviations; `first_break: false`, `read from existing decipherment`).

## Overview
- **Source**: *Le Figaro*, 1893-06-10, personal notices (`Mimi`), BnF Gallica `ark:/12148/cb34355551z/date18930610`, Didier Müller crop `18930610-Mimi.jpg` (SHA-256 `4184b3e227ee629e7fb9a9855f5434e0ce822e00cefdbbe3317dae7189b463c1`; linked in `sources.tsv`, not redistributed).
- **Cipher**: Standard 26-letter Caesar shift (encrypt `+9` / decrypt `-9`).
- **Prior art**: Daniel Navarro Leiva published this notice with the same `-9` key on 13 Dec 2026 (`Dani-Navarr0/Ciphers`, `Solved/Le Figaro/1876-1900 simple keys/Samedi 10.6.1893 - 18930610-Mimi.md`). Didier Müller also lists three earlier *Mimi* notices (26 Apr, 3 and 6 May 1893) decrypted with the same key.

## Reading
- Mechanical output: `te prep lg letp mard a pl lev tad jr e nuit`
- Reading: *Mimi. Te prépare longue lettre pour mardi à {pl.} {lev.} ; t'adore jour et nuit.* (`letp` = `let[tre] p[our]`, `tad` = `t'ad[ore]`, matching the writer's other ads).

## Transcription doubts
- **L01 `pl lev`**: read: `{pl.} {lev.}` (abbreviated location/place name, left unexpanded); checked: image, decode.
- **L01 telegraphic abbreviations (`prep`, `lg`, `letp`, `mard`, `tad`, `jr`, `e`)**: read: `prep[are] [longue] [lettre] [pour] mard[i] ... [tadore] [jour] e[t]`; checked: image, decode.

## Remaining gaps
- 9 of 13 words are marked telegraphic abbreviations or the unexpanded location `pl lev` - blocker: too-short; the 26-letter Caesar `-9` key decodes every printed letter unambiguously, and no fuller expansion is present in the printed notice.

## Escalation
- [x] siblings: Checked earlier *Mimi* notices on Didier Müller's site (26 Apr, 3 and 6 May 1893) and Navarro Leiva's `18930610-Mimi.md` (13 Dec 2026).
- [x] clear-pages: Verified crop hash against live `apprendre-en-ligne.net` file (`4184b3e227ee629e7fb9a9855f5434e0ce822e00cefdbbe3317dae7189b463c1`) and BnF Gallica issue.
- [x] known-keys: Confirmed same `-9` Caesar shift used across the 1893 *Mimi* correspondence.
- [x] print: Checked BnF Gallica *Le Figaro* 1893-06-10 and Navarro Leiva's published transcription.
- [x] key-rebuild: All 26 letters fixed by the Caesar `-9` shift; 5,000-trial control passes (0/5,000 exceedances).
- [x] retry: Re-examined `letp` (`let[tre] p[our]`) and `tad` (`t'ad[ore]`) against sibling *Mimi* notices.
- [ ] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
