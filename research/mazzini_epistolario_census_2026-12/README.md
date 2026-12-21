# Mazzini Epistolario census of numeric cipher passages (Dec 2026)

Moved here from `targets/mazzini1859_lugano/` (PR #1935) because a survey of 57 volumes is not a single target. A census of numeric cipher passages in the 57 volumes of the Edizione Nazionale of Mazzini's Epistolario on archive.org (OCR): 476 rows, 429 unique passages, 253 bare, 8 with a note, 168 with an inline reading. AI work (Claude Opus sub-agents); no person checked each record by hand.

- `census/`: design (frozen before the download), scripts (`census.py`, `summarise.py`), the row table, the controls (3 of 3), and the review of the 26 bare L-band passages (`REVIEW_L_BAND_v1_0.md`: 20 bare L-band Mazzini letters plus one non-Mazzini passage).
- `timestamps/s1_freeze`, `timestamps/s2_census`: the stage copies with their own stamps (MANIFEST.sha256 and the Sectigo RFC 3161 tokens).

Status: the 20 bare L-band passages are leads, not target material and not catalogue entries. They have not been vetted (prior art: DECODE, Tomokiyo, Lasry, Cryptiana; the vetting bar in README Conventions) and are not yet in `candidates.json`. One of them, vol. 65 p. 216, is the target `mazzini1859_lugano`. Another, 82:280 (letter VMMMCCIII of 20 July 1866, vol. LXXXII pp. 267-268), was read in part by Hasan Aktürk with the Carmagnola-chorus key (issue #2778, 20 Dec 2026; 10 of 14 cipher words) and is lead 11389 in `research/leads.json` (closed partly_read; target and write-up owed).
