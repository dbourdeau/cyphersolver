# Franziska ("Fränz") Braun to Fritz Salmen, New Year Clover Postcard (1 January 1902; Catalogue #7175 / HCPortal 930)

Status: read (37 of 41 cipher words read verbatim, `0.974`; 191 cipher code units, 1 marked haplography `[Mitternacht]` counted as 1 hole; `first_break: false`, `read with known key`). Completes the full 12-line New Year message on the unresized 3410×2265 master scan, resolving the previously unread six-line rhyming middle stanza (`L03`–`L08`: *Um Mit[t]ernacht die Glocken klingen / in feierlichem Schall; / ein neues Jahr hebt seine Schwingen, / o möge es dir Segen bringen, / dir und [dein] deinen all!*).

## 1. Archival & Postal Context
- **Object:** Embossed four-leaf clover New Year postcard printed *Glückliches 1902*, Tobias Schrödel collection, HCPortal 930 (`cpc_1902-01-01_DE_Dortmund_DE_Dortmund_fritzsalmen-21`), Cyphersolver catalogue `#7175`.
- **Addressee & Postmark:** Addressed in Kurrent to *Herrn Fritz Salmen, Dortmund, am Hafen*, dated *D. 1. 1. 1902* at the foot of the message face and postmarked Dortmund on 2 January 1902.
- **Prior Art:** The shared 25-letter `I/J=9` Dortmund numerical alphabet (`A=1 .. I/J=9 .. Z=25` with two-dot umlaut marks above `1`, `14`, `20`) was identified on the 1900 Salmen cards by Gerry and Lisa (January–February 2020) and printed with an opening/closing partial for HCPortal 930 by `offgramercy` (8 September 2026), which left the middle stanza unresolved.

## 2. Cryptographic & Paleographic Findings
1. **Four-Line Rhymed New Year Stanza (`L03`–`L08`):** Direct stroke-level segmentation of the unsplit period-terminated digit strings recovers a traditional German New Year quatrain (*klingen / Schwingen / bringen*, *Schall / all!*).
2. **Orthographic & Self-Correction Features:**
   - In `L03` group 2 (`129195171313819.`), Franziska wrote a single `19` (`t`) in `miternacht` (*Mit[t]ernacht*), marked explicitly in `reading.md`.
   - In `L08`, she first wrote `45913.` (*dein*) with a small ink blot over the `4`, then immediately wrote out the inflected dative plural `45913513.` (*deinen*) followed by five vertical strokes `11111!` (`1` + `11` + `11` = *all!*).
   - In `L11`, the three dotted single-letter cipher groups `4. 9. 11.` stand for the standard German intimate closing abbreviation *d[ich] i[nnig] l[iebenden]* ("your dearly loving Fränz").

## Transcription doubts
- `129195171313819.` (`L03` group 2) - read: `Mit[t]ernacht`; checked: image, decode, transcription; the manuscript has only one `19` (`t`) between `9` (`i`) and `5` (`e`), reflecting haplography of doubled `t` in cipher.
- `45913.` (`L08` group 3) - read: `dein`; checked: image, decode, transcription; the leading `4` is slightly blotted where the writer hesitated before writing the full dative plural `45913513.` (`deinen`) right after it.
- `11111!` (`L08` group 5) - read: `all!`; checked: image, decode, transcription; five consecutive vertical `1` strokes segment uniquely as `1` (`a`) + `11` (`l`) + `11` (`l`) rhyming with `183811111.;` (`Schall;`) in `L05`.

## Escalation
- [x] siblings: cross-checked Dortmund siblings `targets/salmen1901` (`#7176`), `targets/salmen1902` (`#7177`), `targets/braun1901` (`#7179`), and Batch 7 siblings `#7178` and `#7180` confirming identical umlaut and period-separator habits
- [x] clear-pages: inspected full 3410×2265 master scans of both faces (`media/2850` and `media/2851`); only printed *Glückliches 1902*, *D. 1. 1. 1902*, and postal address are in clear
- [x] known-keys: applied the published 25-letter `I/J=9` Dortmund numerical alphabet (`first_break: false`, `offgramercy` credited)
- [x] print: verified against catalogue vetting records for CrackCiphers problem 134 solution 1, HCPortal AI Register, and `JOPPA5/hcsolve` (no prior reading of the middle stanza)
- [n/a] key-rebuild: full 25-letter alphabet is already established across the correspondence; all 191 units decode without unassigned codes
- [x] retry: verified multi-stroke `1`-runs (`183811111.;` = *Schall;*, `11111!` = *all!*) on zoomed crops (`(linked via HCPortal URL in sources.tsv; scan not republished)`)
- [n/a] physical: all 41 cipher words are legible on the unresized 3410×2265 master scan without physical obstruction
