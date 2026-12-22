# Le Figaro MI personal cipher notices (Sept–Oct 1893, cat. 6088, 6112, 8424, 6090)

Status: read in part (16/34 words = 47.1% exact in mechanical replay, 18 holes; `#8424` marked `decoded, not read`; `first_break: false`, `read from existing decipherment`).

## Overview
- **Cipher system**: Reciprocal letter involution on `a..r <-> r..a` (`C + P = 17`, with uppercase `B` consistently printed for `q`) paired with a 27-complement numeric tail `9=r, 8=s, 7=t, 6=u, 5=v, 4=w, 3=x, 2=y, 1=z`.
- **Prior art**: Daniel Navarro Leiva published all four Sept–Oct 1893 `MI` notices (`#6088`, `#6112`, `#8424`, `#6090`) with this key on 7 Dec 2026 (`Dani-Navarr0/Ciphers`, `Solved/Le Figaro/1893 MI family/`). Lance Skarada independently submitted the same key and readings in issue `#2950`.

## Notices
| Cat. | Date | Crop (SHA-256) | Mechanical output | Reading |
|---|---|---|---|---|
| `#6088` | 1893-09-14 | `18930914-MI.jpg` (`5c231c586fccc075…`) | `tembr de la tete tux rieds av long / arret a deux stations qui md manq beauc` | *Je t'embrasse de la tête aux pieds, avec long arrêt à deux stations qui me manquent beaucoup.* |
| `#6112` | 1893-09-23 | `18930923-MI.jpg` (`aa22014d4db0c346…`) | `esr nouv let` | *{MI — Bar — Dra de sam —} [espère] [nouvelles], [lettre] {— Bran.}* |
| `#8424` | 1893-09-29 | `18930929-MI.jpg` (`9a4ba20c9dfe7a91…`) | `q bon te ret ru vied vit` | *{Mi. Dra sam — Coal 2 —} [que] bon te [retour] ; [rue], [viendrai] [vite].* |
| `#6090` | 1893-10-04 | `18931004-MI.jpg` (`8f569bff69fc937c…`) | `etant sel jusq samedi siquid / mar? non` | *Navré, étant seul jusqu'à samedi, {siquid}, [mardi], non.* |

## Transcription doubts
- **#6088 `763` (`tux` -> `[aux]`)**: read: `[aux]` (printed `7` for `r`); checked: image, decode.
- **#6088 `ajno8` (`rieds` -> `[pieds]`)**: read: `[pieds]` (printed `a` for `c`; compositor slip); checked: image, decode.
- **#6088 `fo` (`md` -> `[me]`)**: read: `[me]` (printed `o` for `n`); checked: image, decode.
- **#6088 `in` / `7nfq9` (`tembr`)**: read: `[tembrasse]` (`in` is cipher (`i=j, n=e` -> `je`), not clear text; included in `transcription.txt` and replay); checked: image, decode.
- **#6112 `n8a` (`esr` -> `[espere]`)**: read: `[espere]` (printed `a` for `c` = `p`, same slip as `ajno8` in `#6088`); checked: image, decode.
- **#6090 `n7re7 8ng` (`etant sel`)**: read: `[etant] [seul]` (printed with a space `n7re7 8ng`, omitted `6=u` in `seul`); checked: image, decode.
- **#6090 `fr90` (`mar?` -> `[mardi]`)**: read: `[mardi]` (printed `0` outside `1..9` tail, left open `?` in `key.tsv`); checked: image, decode.

## Remaining gaps
- 18 of 33 words across the four notices are marked telegraphic abbreviations, compositor slips, or the open digit `0` in `#6090` `fr90` - blocker: too-short; the key is completely fixed across the four notices and no fuller text appears in print.

## Escalation
- [x] siblings: Consolidated all four Sept–Oct 1893 `MI` notices (`#6088`, `#6112`, `#8424`, `#6090`) into one folder.
- [x] clear-pages: Verified all four crops against Didier Müller's Gallica images (SHA-256 in `sources.tsv`).
- [x] known-keys: Confirmed shared reciprocal involution + 27-complement digit key across all four notices.
- [x] print: Cross-checked against Daniel Navarro Leiva's `1893 MI family/` (7 Dec 2026) and BnF Gallica issues.
- [x] key-rebuild: All active letters and digits 1–9 are fixed; only digit `0` in `#6090` `fr90` remains open.
- [x] retry: Added `#6112` and `#8424`, corrected `n7re7 8ng` spacing and `ajno8` slip note.
- [ ] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
