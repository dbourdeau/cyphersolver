# rubio1920 (Catalogue #13013)

Status: read in part. 65 of 72 cipher words come straight from the key (90.3%). Six words have a wrong number on the sheet and one has a number blacked out.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Identification
- **Catalogue ID:** 13013
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 53–55.
- **Date:** 17 or 18 April 1920, No. 4 (the receiving office stamp at Ciudad Bravos reads `ABR 17 1920`, and the `8` on the form is written in darker ink).
- **Correspondents:** Major M. Rubio (Chilapa, Guerrero) → General Fortunato Maycotte (Ciudad Bravos, Guerrero).
- **Cipher named on sheet:** `"Clave Gral. Maycotte con Mayor Estrada"`.
- **Two independent solutions:** Tarruck Wheeler (issue #4683, first to post: solution) and Feng-Yi (Hamilton) Wang (PR #4725: verification, and the folder).
- **Status:** read in part (65/72 cipher words exact = 90.3%, 7 holes; 395/402 legible units exact = 98.3% + 1 blacked-out token, 0.0% unmarked).

## Priority & Overlap
- **Issue #4683** (Tarruck Wheeler, with Claude) was opened on `2026-12-28T16:57:38Z` — 18 minutes before PR #4725 — with an independent ciphertext-only recovery of the same 3×10 homophonic grid (including `34 = ch`) and the same 65/72 exact cipher-word reading.
- **PR #4725 review** (`@bdudout`, Brice Dudout) compared our initial submission against issue #4683 and flagged the discrepancies. Re-checking zoomed crops of PDF pp. 53–55 confirmed every point:
  - `34 = ch` (`18 71 34 15` = `fecha`, giving `aplaze fecha hacer`, not `[ll]eva[r]`)
  - p. 53, line 3: `94` (not `95`) → `jefe voluntarios` (no `jefes [v]oluntarios`)
  - p. 53, line 4: `31` (not `37`) → `este` (exact)
  - p. 53, line 5: blacked-out token (`??`) between `71` and `65` (not `12`)
  - p. 53, line 7: `30` (not `35`) and `28` (not `25`) → `revolucionario` (exact)
  - p. 54, line 5: `75` (not `45`) → `para` (exact)
  - p. 54, line 9: `42` (not `12`) → `alarmante` (exact)
  - p. 54, line 14: cleartext word is `punto` (not `junto`), and `entrevisté a` is entirely inside cipher run 7 (not repeated in cleartext).

## Cipher System
A **3×10 homophonic Polybius grid** with three interchangeable tens-digit row labels per row (row `5_` unused):
- **Row 0 (`0/6/9`):** `0=u`, `1=y`, `3=x`, `4=v`, `5=s`, `7=t`, `8=z`
- **Row 1 (`1/3/7`):** `0=c`, `1=e`, `2=i`, `3=d`, `4=ch`, `5=a`, `6=g`, `7=b`, `8=f`, `9=h`
- **Row 2 (`2/4/8`):** `0=l`, `2=r`, `3=n`, `4=m`, `5=j`, `6=p`, `8=o`, `9=q`

Collapsing the 69 two-digit codes via the three row triples reduces the ciphertext to 25 cells with monoalphabetic Spanish IC = `0.06865`.

## Historical Context
Major Rubio at Chilapa reports directly to General Maycotte on Governor Francisco Figueroa's circular regarding the Sonora rising (compare `perez1920`, catalogue `#13015`, in the same expediente), stating that he asked the local volunteer chief to postpone making the text known to the towns to avoid public unrest while awaiting Maycotte's orders.

## Transcription doubts

- the blacked-out number between 71 and 65 (p. 53, line 5) - read: `??`; checked: image, decode, transcription; it cannot be seen; the sense needs *n* and then *en*.
- the six places where the two copies differed - read: as in transcription.txt; checked: image, decode, transcription; the scan agrees with issue #4683.
- the day in the date (17 or 18 April, in clear) - read: open; checked: image, decode; no cipher word settles it; the stamp has 17, and the 8 on the form is in darker ink.

## Remaining gaps

- e[n], [d]e[f]ina, cono[c]er, [p]úblico, h[o]y, [je]fe (third time), co[n]ocimiento (second time) - blocker: no-key-material; wrong, missing or blacked-out numbers on the only copy; the sense gives the words.

## The seven words

1. `e[n]` (Run 2, p. 53 line 5): the token between `71` (`e`) and `65` (`s`) is physically blacked out under pencil hatching and pen strokes (`??`).
2. `[d]e[f]ina` (Run 3, p. 53 lines 9–10): clear `43` (`n`, slip for `d`) and `88` (`o`, slip for `f`).
3. `cono[c]er` (Run 4, p. 54 line 5): clear `40` (`l`, slip for `30`/`10`/`70` `c`).
4. `[p]úblico` (Run 6, p. 54 line 14): clear `36` (`g`, slip for `26`/`46`/`86` `p`).
5. `h[o]y` (Run 7, p. 54 line 14): clear `18` (`f`, slip for `28`/`48`/`88` `o`).
6. `[je]fe` (Run 7, p. 55 line 1): clear `95` (`s`, slip for `85` `j`) with one `e` omitted before `38 31` (`fe`).
7. `co[n]ocimiento` (Run 8, p. 55 line 4): clear `24` (`m`, slip for `23`/`43`/`83` `n`).

## Escalation

- [x] siblings: the other Guerrero telegrams of April 1920 in this volume (Pérez, Noriega) were tried; they have other keys.
- [x] clear-pages: no clear copy was found by the two contributors; the neighbouring pages were not searched page by page in the review.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; none fits.
- [x] print: one search by each contributor; no printed text was found.
- [x] key-rebuild: every number that stands on the sheet has a value.
- [x] retry: all seven words were looked at again on the scan by the author of PR #4725; the slips are on the sheet.

## Verification
- `docs/_replay.py rubio1920 --check`: 65/72 cipher words exact (90.3%, 7 marked holes), 395/402 legible units exact (98.3%, 1 blacked-out open code), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials on 402 legible tokens; real score `1.2311` vs null `-0.6302 +/- 0.1882` (`Z = 9.89`, `p <= 0.0005`, `0/2000 >= real`).
