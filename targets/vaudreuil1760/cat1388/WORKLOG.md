# WORKLOG vaudreuil1759a (catalogue 1388)

5 Nov 2026.

- Split from `targets/vaudreuil1760/`: the 1757 table found for catalogue 1391 was tried on this letter (same office, 1759) and fits.
- Fetched the images from the LAC image server (curl -L; retry the requests that return nothing).
- Transcribed the whole letter (3637 groups) into `transcription.txt`; decoded it into `decode.txt`; measured `ct.txt` with `docs/_check_profile.py --measure`.
- Doubtful cells met here: 12 group(s); 0 group(s) cut at the gutter. Cells settled on the four letters together: 452 fret, 301 trou, 133 oit, 367 crai, 195 vrai, 613 cas.
- Not done: reader review of the decode as sentences, English translation, the alphabetical key sheets for the doubtful cells, a clear copy.
- 5 Nov (reader pass on cat. 1389): the written ordinals 1o-4o are figures, not cipher groups; bracketed in transcription.txt, removed from ct.txt (3637 -> 3633 groups, 382 -> 380 distinct); overrides synchronised with cat. 1391. Not reviewed as sentences yet.
- 5 Nov, reader review (Claude Sonnet 5.5): fetched the 13 images again, cut them into half-pages and compared every line with the transcription. 21 groups corrected: 633->635, 329->529 (x3), 303->305, 341->541 (x2), 30->50, 382->582 (x2), 381->581, 303->503, 533->535, 533->553, 255->235 and 301->501 in six places (the hand's 5 has a flat top; cell 301 stays 'trou' where the sense is trouver). Same 301->501 slip fixed in cat. 1389 f.70v.
- Cells settled from this letter: 656 = q, 505 = am, 9 = possession, 289 = os (overrides copied to 1389, 1390, 1391).
- Wrote reading.md, reading_en.md, reading_notes.md; 23 groups unread (the Sulpicians' groups on f.64r are the largest piece, 10). Class changed from 'not read' to 'read' (99.4%); profile.json updated and valid. Not done: outside reader, write-up page, README row, DECODE queue.

- 10 Dec 2026 — Checked Dudout’s readings at ff.60v, 63v and 66r against the manuscript and both key tables. Adopted 509 and 586 in the transcription and restored 161 = obstacle in the shared key. The August occurrence in séduisantes remains conjectural. Regenerated the April 8 numeric export from the accepted transcription.
