# Leads from contributors' issues (1 Dec 2026)

Not an archive sweep. Five leads reported in GitHub issues and filed as leads by decision of Daniel Bourdeau,
1 Dec 2026. The rows were written by the maintainers' agent (Claude Opus 5.5) from the contributors' reports; the
project has not seen any of the images, and none of the rows is vetted. `candidates.json` was merged into
`research/leads.json` with `research/archive_sweep_2026-10/merge.py --write` (ids 3945-3949).

| Lead | Item | From | What the report gives |
|---|---|---|---|
| 3945 | ASF, Mediceo avanti il Principato, filza LXXII, c. 215: cipher letter with period interlinear glosses ("Bernardo de' Rossi", 6 April 1514) | issue #1124, Brice Dudout (side find of his check of LXXII cc. 189-216 for catalogue 2385) | a cipher/clear pair for the Medici ciphers of 1513-14; extent not reported |
| 3946 | Rigsarkivet, TKUA "Chiffer" (unit 260610), images 131-132: Danish despatch from Moscow, 26 Feb 1658 | issue #1129 item 1, Brice Dudout | about 90 code values and 12 letters rebuilt from the contemporary glosses; about 10 unglossed words and 4 sign groups open |
| 3947 | unit 260610, images 241-243: Danish despatch from The Hague, winter 1659-60 | issue #1129 item 2, Brice Dudout | key rebuilt from the glosses (20 letters / 36 homophones, 17 codes, 3 names); 2 names open |
| 3948 | Rigsarkivet, TKUA Polen B, Relationer, units 262319 (1704) and 261420 (1705) | issue #1129 item 4, Brice Dudout | 80-entry table from the glosses (38 sure), not yet enough for the unglossed despatches |
| 3949 | TNA SP 78/13 f. 16r, Stafford to Burghley, 25 Jan 1584/5 | issue #1042, Andrew Beling | four cipher words and code 76 read with SP 106/2 by two AI agents, after a failed frozen test; no person's check |

Notes:

- 3945-3948 are glossed at the time (contemporary decipherments, "existing"). SWEEP.md treats a glossed cipher as read,
  not a lead; they are filed because the decision takes them as key material for unglossed letters of the same
  systems, and because each has an unglossed remainder or an unglossed sibling to look for. Their keys rebuilt from
  the glosses are the contributor's work.
- Item 3 of #1129 (unit 260610 images 254-260, "not solved") is not filed: it was overtaken the same day by #1130,
  which reads the same images as the 1701 treaty of Birsen with key "S" (images 230-232).
- 3946 and 3947 were flagged in the biermann1675 key-volume sweep (`targets/biermann1675/keyhunt.md`, 26 Oct 2026) as
  glossed letters outside the 1675 range, not tested; a pointer to these leads is in `targets/biermann1675/NOTES.md`.
- 3949 is also recorded in `targets/stafford1586/NOTES.md`, the nearest Stafford material on file.

Searches run here: `known.py` on each shelfmark, the image ids and the names (1 Dec 2026): no catalogue entry, lead or
target for any of the five, apart from the stafford1586 and biermann1675 notes named above. DECODE, Tomokiyo, Lasry
and the editions were not searched for these rows.
