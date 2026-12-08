# Brice Dudout, issue #1519 (8 Dec 2026): 13 leads from the TAMIS visual sweep, 2-8 Dec 2026

Recorded 8 Dec 2026 (maintainer review, round 26) from the issue text only. No image was opened here, and the
finder sent no files beyond the JSON rows in the issue. `candidates.json` holds 12 of the 13 rows, merged into
`research/leads.json` as 6940-6951. The ids may be renumbered when the parallel branches are integrated. The rows
are the finder's, with these additions: cls, why, scores, verify where it was missing, links (the issue and the
archive record), regions and periods mapped to the merge vocabulary, and a re-check note in `status` where this
checkout holds a related item.

## Dedupe (8 Dec 2026)

Each row was checked with `research/archive_sweep_2026-10/known.py` against catalogue.json, research/leads.json,
targets/, the research notes and the DECODE harvest, on shelfmark, archive id (PARES, Gallica ark, NA inventory,
NARA frame) and names.

| Row | Lead | Result |
|---|---|---|
| Yale Beinecke Mellon MS 27 (alchemical miscellany) | **not merged** | **Known:** DECODE R2874 (`Yale_Beinecke_Mellon_MS_27`, receiver Martin Roesel of Rosenthal) has status "Decrypted", simple substitution, graphic signs and numbers (record opened 8 Dec 2026). `research/us_beinecke_folger/README.md` had already left it out for that reason. The issue says that it is not in DECODE. |
| NARA M1085 roll 302 frame 0442 (San Juan telegram, 1917) | 6940 | New. Roll 302 itself is in catalogue 698 (frames 39 and 42, the Kolbeck/de Visser message), which is a different item. |
| AHN Diversos-Títulos_Familias 3549-3551 (Baracaldo and others to Riánsares) | 6941 | New. A sibling unit (PARES 1353704) was seen in `sweep_2026-11_spain_nobility_aca` and left out as a partial existing decipherment. |
| AGS Guerra y Marina leg. 19 (PARES 4735509) | 6942 | New. |
| BL Cotton Galba B VIII (Spinelly to Wolsey, 1522) | 6943 | New. Related target: `spinelly1516` (Galba B V). |
| BnF NAF 6638 (Seure and Nicot, Lisbon) | 6944 | New. Related target: `seure1558` (fr. 3151). |
| BnF fr. 15955 (France-Holland despatches) | 6945 | New. |
| BnF fr. 15954 (Russy 1609, Du Maurier 1623) | 6946 | New. |
| BnF fr. 15952 (Buzanval and others, outside the Aerssen pages) | 6947 | New. The same volume as target `aerssens1607` (views 112-118 only). |
| NA 2.01.08 inv. 260 (Bourdeaux, Berlin 1806-07) | 6948 | New. Related targets: `bourdeaux1799`, `bourdeaux1808`. |
| NA 2.01.08 inv. 313 (Buys, Stockholm 1800) | 6949 | New. Buys's St Petersburg despatches of 1801-02 (inv. 317-318) are named in `targets/toulon1803/NOTES.md`. |
| NA 2.01.08 inv. 347 (Van Dedem, Constantinople 1802-03) | 6950 | New as a lead. `targets/toulon1803/NOTES.md` describes inv. 347 as a seven-series code with double overbars and rules it out for that target. Related: `dedem1799` (inv. 346). |
| Louis XIV to d'Aumont, 12 June 1667 (Sotheby's 2021, lot 64) | 6951 | New. Private collection; scans needed. |

The finder dropped one row from the draft himself (NA 2.01.08 inv. 320, Six van Oterleek 1809). Van Kampen's
HistoCrypt 2026 work on the Oterleek codebook probably covers it, and it is not recorded here.

Brice Dudout (with AI agents, Claude Opus 5.5); recorded by Claude (AI agent) for Daniel Bourdeau.
