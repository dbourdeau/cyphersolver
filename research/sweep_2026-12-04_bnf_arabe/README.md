# BnF Arabe sweep (4 Dec 2026): ark inventory and guided page screening

Cloud session, no Chrome. `gallica.bnf.fr`, `catalogue.bnf.fr` and `archivesetmanuscrits.bnf.fr` are 403 from this network;
`openapi.bnf.fr` IIIF works, and archive.org works through `/stream/<id>/<id>_djvu.txt` (the `/download/` redirect is blocked).

**State: not merged.** `candidates.json` has 1 lead row, no vetting block. Nothing here is in `leads.json` or `catalogue.json`.
**Result: no new target meeting the vetting bar. The sweep is not complete** (see "Left").

## Route (reusable)
- `mf.py A B` generates `btv1b<n><NOID check>` for n in A..B and prints the shelfmark label and view count from the v3
  manifest (`openapi.bnf.fr/iiif/presentation/v3/ark:/12148/<ark>/manifest.json`). 14 threads gave about 5 a second.
- The BnF manuscripts block is `btv1b11000000` to `btv1b11005250` (Grec, Coislin, Supplément grec and Arabe mixed; nothing
  at 10999xxx or from 11005250). `ark_inventory.tsv` lists all 5,218 manifests (ark, shelfmark, views): 4,051 Arabe.
  Other Arabe volumes (Arabe 5000+, Supplément arabe) are outside this block and were not located.
- `sheet.py ARK FIRST LAST WIDTH COLS OUT` makes a contact sheet; `/f<N>/full/<w>,/0/default.jpg` for a single view.
- De Slane's catalogue text: `archive.org/stream/cataloguearabes00bibluoft/cataloguearabes00bibluoft_djvu.txt`.

## What was screened (page by page, contact sheets at 250-360 px, suspects at 1,000-1,400 px)
| Volume | Views | Finding |
|---|---|---|
| Arabe 1222 (btv1b110012430) | 1-48 | Maghrebi magic manual: prayers, magic squares, short sign groups in margins (views 1-2, 5-6, 9-10, 18-19). No sustained cryptogram. Views 49-69 sheet made, not read. |
| Arabe 1220 (btv1b11001492c) | all 82 | Talisman booklet: ff. 1-73 carry 2-5 underlined lines a page of letter/numeral strings between prayers (hayakil 1-7). Lead row 0; probably charakteres, not cipher. |
| Arabe 2727 (btv1b11002604n) | all 49 | ff. 4-11 are the pen alphabets (qalam of Hermes, Shihyus, Qaynan ... "on abjad order") with Arabic letter glosses: **key material**, not ciphertext. Views 20-24 sign grids, 28-30 magic diagrams. |

## Closed on the printed catalogue (de Slane, re-read for wider terms)
Terms beyond the 15 Nov pass (cabalistique, caractères/alphabets magiques, hiéroglyphes, signes, indéchiffrable) give magic
volumes: 197, 270, 1176 (secret alphabets ff. 81v, 89: a table), 1223, 1227, 1228, 2594 (signs and "alphabets de convention"),
2713, 2726, 3187, 2623 (three cabalistic lines). Shelfmarks from an OCR parse are uncertain by one or two; 2726, 2594, 2713, 197, 270 were
not found in the inventory under those numbers (blocks elsewhere) and were not opened. 1176 and 3187 not opened.

## Left
- The whole of Blochet (nouvelles acquisitions) and Vajda volumes: no full text on archive.org, notices only in Archives et
  manuscrits (blocked here). Needs Chrome: search "chiffre", "écriture secrète", "caractères" and read the hits.
- Arabe 1176, 2594, 2623, 3187, 2726, 2713, 197, 270 and the unread sheet of 1222.
- Blind page screening of ~4,000 volumes is not feasible without a text filter: about 200 views a volume.

## Follow-up (4 Dec 2026)
Arabe 1220 was opened as a target: `targets/arabe1220/` (NOTES.md, profile.json). Observed: seven hayakil sections (ff. 56-64) and about 50 pages of underlined letter/digit lines, with grey glosses under some lines on f. 1-2 that may be Quranic opening letters. Not transcribed, not solved.
