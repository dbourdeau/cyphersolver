# Review of the 9 rows (18 Dec 2026), for the merge gate

All rows: BNCF Ginori Conti, Teca images public (`teca.bncf.firenze.sbn.it`, plain HTTP), Manus record linked. `known.py` on each
shelfmark: no hit. None is vetted (Lorenzo de' Medici *Lettere*, Desjardins, Tomokiyo, Lasry, DECODE by correspondent not searched).
Index = position in `candidates.json`.

| # | Date | Shelfmark | Seen | Cls | I/S/D | Verdict for the merge |
|---|---|---|---|---|---|---|
| 5 | 10 Sept 1513 | GC 29.79 cc. 1r-2v (Acciaiuoli, Amiens) | c. 1r, 1v | C | 4/5/2 | Merge. Key test against ASF MdP 190/191 (same orator, Amiens, Oct 1513) first. |
| 0 | 20 Jan 1508 | GC 29.111 cc. 3r-4v (Ridolfi, Blois) | c. 1r, 3r | C | 4/5/2 | Merge. Same system as cc. 1-2, which carry an interlinear decipherment. |
| 6 | 15 Oct 1496 | GC 29.91.e c. 62r-v (Martelli, Rome) | c. 62r | C | 3/5/1 | Merge. Ciphertext-only; long and apparently monoalphabetic. Check that no decipherment slip sits at c. 62v-63r. |
| 1 | 24 Apr [1486?] | GC 29.140 c. 5r-v (Rucellai, Naples) | c. 5r | C | 4/4/2 | Merge. Year to be fixed from Rucellai's Naples embassy dates. |
| 7 | 27 Jan 1491 | GC 29.91.d c. 40r-v (Antonio da Colle) | c. 40r | B | 2/3/3 | Merge as B. |
| 3 | c. 1488-89 | GC 29.137 (cc. 1-39) c. 16r-v | c. 16r | B | 2/3/3 | Merge as B; keep apart from lead 2217 (c. 13r of the same folder). |
| 2 | 14 Oct 1514 | GC 29.107 c. 10r-v (Ser Agostino, Valladolid) | c. 10r | A | 1/2/3 | Optional: one figure line, partly glossed with numbers. |
| 8 | 23 May 1513 | GC 29.105.b c. 27r-v (Bibbiena, Venice) | no | A | 1/2/3 | Optional: one line; view first. |
| 4 | c. 1515 | GC 29.137 (cc. 72-101) c. 96r | c. 96r | A | 1/1/3 | Doubtful: scan shows at most a few code groups. Could be dropped. |

Doubts a skeptic should press:
- Dates in rows 1 and 3 are inferred from the Manus summaries (names and events), not from a dateline.
- "No gloss" is judged at Teca's ~900-1260 px; faint interlinear glosses can be missed. Rows 0 and 5 were checked line by line.
- Row 6: Manus puts "LETTERA CIFRATA" on the 15 Oct piece; the scan matches (the 13 Oct piece on c. 61r is clear).
- Merge note: `merge.py` does not list this folder in `SWEEPS`; add `sweep_2026-12-18_internetculturale` before `--write`.
