# noriega1920 (Catalogue #13012)

Status: read (`25/26` cipher words exact = `96.2%`, `1` hole; `148/149` cipher tokens exact = `99.3%`, `0.0%` unmarked; single slip `97` (`g`) for `91` (`a`) in `c[a]mpaña` marked in brackets).

## Identification
- **Catalogue ID:** 13012
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 43–44.
- **Date:** 14 April 1920 (No. 4 / 264)
- **Correspondents:** Col. Luis Noriega C. (Tlapa, Guerrero) → General Fortunato Maycotte (Ciudad Bravos, Guerrero).

## Priority & Collation Notes
- **Priority:** PR `#4727` (`targets/noriega1920`) was opened 18 seconds ahead of issue `#4729` (Tarruck Wheeler, same telegram `#13012`); the two independent readings agree in full.
- **Scan re-check of 6 differing numbers (vs `#4729` and `research/sweep_2026-12-27_ahsedena_4815/transcriptions.txt`):** Zoomed crops of PDF pp. 43–44 confirmed all six figures and removed the three non-table homophones (`52`, `85=s`, `98`) from our earlier draft of `key.tsv`:
  1. **p. 43, L6 no. 1 (`el cabecilla`):** `52` → **`22`** (`l`). The first digit has a closed top loop and curved bottom-left foot identical to the `2` in `N° 264` at the top of p. 43 (read as `92` in `transcriptions.txt`, and independently recognized as `22` in `#4729`).
  2. **p. 43, L6 no. 7 (`Enrique`):** `71` → **`41`** (`u`). Unmistakable open-top `4` matching `24` directly below it (both `41` and `71` map to `u` in row `4/7`, col `1`).
  3. **p. 43, L7 no. 1 (`Rodríguez`):** `98` → **`28`** (`r`). Unmistakable cursive `2` matching `25` directly below it.
  4. **p. 44, L1 no. 2 (`voluntarios`):** `65` → **`85`** (`o`). Clear figure-8 `8` (row `2/6/8`, col `5` = `o`).
  5. **p. 44, L2 no. 6 (`voluntarios`):** `85` → **`89`** (`s`). Clear `89` before `conocedores` (row `2/6/8`, col `9` = `s`).
  6. **p. 44, L6 no. 1 (`citado`):** `65` → **`85`** (`o`). Clear `85` before `Resp.`.
  - On p. 44 L4 no. 3 (`c[a]mpaña`), the scan has `97` (`g`, crossed by a descender loop from the line above) where `91` (`a`) is needed; kept as `97` and bracketed as `c[a]mpaña`.
  - Clear-text re-check on p. 43–44 also confirmed `San Luis Allende` (split across the line break as `Allen / de` under the folio stamp `40`) and `aprovechar[án] su ayuda` (ending under a dark pen flourish).

## Cipher System
Two-digit homophonic substitution arranged as a 3-row alphabetical table (second digit = column `1..9, 0`; first digit = row), with all 39 attested codes fitting the table cleanly (zero non-table homophones). Tarruck Wheeler (issue `#4729`) gave the table in this form first:

```
          1 2 3 4 5 6 7 8 9 0
1 5 9     a b c d e . g . i j
2 6 8     . l m n o p q r s t
4 7       u v . . z
```

`ñ` in `montaña` and `campaña` is encoded as `n` (`24`, `84`), and `ll` in `cabecilla` as two `l`s (`22 62`).

## Verification
- `docs/_replay.py noriega1920 --check`: `148/149` units exact (`99.3%`), `25/26` cipher words exact (`96.2%`, `1` marked word `c[a]mpaña`), `0.0%` unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Transcription doubts

- `97` in *c[a]mpaña* (p. 44, line 4) - read: 97; checked: image, decode, transcription; a stroke from the line above crosses it; the key needs 91.
- the six numbers listed above - read: 22, 41, 28, 85, 89, 85; checked: image, decode, transcription; the scan agrees with issue #4729.

## Correction of 28 December 2026

- p. 44, third written line, clear text: *y aprovechar[án] su ayuda*, not *en ayuda*. Brice Dudout (model review on PR #4727) compared the sheet; no cipher word changes.
- The first figure of p. 43, line 6 can be taken for 52, 92 or 22; the table needs 22 (same review).
