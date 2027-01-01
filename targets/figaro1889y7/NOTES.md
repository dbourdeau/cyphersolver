# Le Figaro Y7 personal cipher notices (November 1889, cat. 6167, 6168, 6169)

Status: no write-up (read in part from existing decipherment; 16 of 52 cipher words sure = 30.8%)

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Count: the replay gives 22 of 52 words equal to the key output and 30 marked. Six of the 22 are initials or names in braces ({ppl}, P, T, {Jun}; {T}, {B}) and are holes: 16 of 52 (`#6167` 3 of 12, `#6168` 9 of 28, `#6169` 4 of 12). Of the 147 symbols, 145 agree with the reading.

## Overview
- **Cipher system**: 25-letter French Caesar shift omitting `W` (`a..v, x..z`; encrypt `+11`, decrypt `+14 mod 25`), with cursive ciphertext `m` (= `b`) typeset as `3` (`a3pt=obei`, `3lx=bal`, `l3ef=abst`, `3lt=bai`; confirmed by literal `amp=obe` in `#6169`).
- **Prior art**: Previously read by Reinhard (`aureleindicia/figaro-cryptogrammes`, `CATALOGUE.md` lines 397–399, 29 Nov 2026) and Daniel Navarro Leiva (`Solved/Le Figaro/1889 Y7 family/`, 7 Dec 2026), and listed as decrypted on Didier Müller's site.

## Notices
| Cat. | Date | Crop (SHA-256) | Tokens | Reading |
|---|---|---|---|---|
| `#6167` | 1889-11-08 | `18891108-Y7.jpg` (`c6e72b11bca7bc56…`) | 27 | *Supp[lie] ven[ir] p[our] {ppl} [heure], t'y sav[oir] s[ans] [moi?] ; t'ado[re].* |
| `#6168` | 1889-11-11 | `18891111-Y7.jpg` (`636c8ea9c9e7e7aa…`) | 91 | *Tr[ès] tris[te] t[e] sav[oir] {PT} obéi, sauf bal {Jun} ; abst[enir] compro[mettre] impru[dence] p[ou]r on. Partir après ; voeu ard[ent], tris[te] anniv[ersaire]. N'ose env[oyer] fl[eurs] ; mil[le] tend[res] bai[sers].* |
| `#6169` | 1889-11-15 | `18891115-Y7.jpg` (`645c0135f99fe978…`) | 29 | *Ai cr[u] t[e] cont[enter] ; {T} obé[i] furi[eux], plains {B}. Je t'ad[ore].* |

## Transcription doubts
- **#6167 `3at` (`boi`)**: read: `[moi?]` (uncertain; likely author/compositor slip between `b` and `m`); checked: image, decode.
- **#6167 `bbx` (`ppl`), #6168 `B. F.` (`PT`) & `Ugz` (`Jun`), #6169 `F.` (`T`) & `3.` (`B`)**: read: proper-name initials retained in braces; checked: image, decode.
- **#6169 `Bxltze`**: read: `plains` (plain `e` on crop decodes to `s`, not accented `é`); checked: image, decode.
- **#6169 `amp`**: read: `obe` (literal `m` = `b`, confirming `3` = `m` -> `b` across the series); checked: image, decode.

## Remaining gaps
- 36 of 52 words across 147 tokens are marked telegraphic abbreviations (30, with the uncertain `[moi?]` in `#6167`) or initials and names in braces (6) - blocker: too-short; the 25-letter Caesar `+14` key decodes all 147 symbols unambiguously.

## Escalation
- [x] siblings: Consolidated all three November 1889 `Y7` notices (`#6167`, `#6168`, `#6169`) into one folder.
- [x] clear-pages: Verified all three crops against Didier Müller's Gallica images (SHA-256 in `sources.tsv`).
- [x] known-keys: Confirmed shared 25-letter Caesar `+14` shift and `3` = `m` -> `b` convention across all three notices.
- [x] print: Cross-checked against Reinhard (`CATALOGUE.md` lines 397–399) and Daniel Navarro Leiva (`1889 Y7 family/`).
- [x] key-rebuild: All 25 letters fixed; 5,000-trial controls pass (0/5,000 exceedances).
- [x] retry: Corrected `#6169` `Bxltze` -> `plains` and `amp` -> `obe`, marked `[moi?]` uncertain.
- [ ] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
