AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# DEPARTURE_H1_D1 v1.0 5Dec2026: the held-out unit is the physical sheet, wherever it is photographed

Written, frozen and stamped before the held-out draw and before any key work (PREREG_H1 s6). It changes how the held-out pages are kept apart. It does not change the walk order, the seeds, the 120-group window, the 65% bar or the controls.

**What was found.** The book's pages carry loose slips laid over one another, and successive scans photograph the same slip with other slips lifted. The p.l.r. slip on scan 60 (right page) is also photographed on scans 56, 57, 58 and 59. An image match at 1/4 scale scored 0.75 to 0.82 on those scans against at most 0.41 on any other scan (blockmatch.py, template s60 x1770-3010 y540-800). So excluding one scan, as PREREG_H1 s2 says, would leave a held-out sheet visible in key-work scans.

**Change.**
1. A held-out block is a physical sheet. When a side qualifies in the walk, a template box over the first lines of its top block is matched against all 165 scans with blockmatch.py (ink pattern at 1/4 scale, normalised cross-correlation; no group is read). Every scan scoring 0.60 or more shows that sheet. All of those scans are excluded whole from key work, and the list goes in HELDOUT_H1.tsv.
2. The walk passes over a side whose top block is a sheet already seen (the s60 sheets and the s285 sheet) or a sheet already held out, judged by the same match.
3. "Each from a different scan" in PREREG_H1 s2 becomes "each a different sheet, sharing no scan with another held-out sheet".
4. Headerless continuation sheets in scans 5-158 and 285-294 count as "in a letter so headed": upstream catalogue work places the French p.l.r. series on those scans. A side whose header shows another series (for example a Polish-language annex) is passed over.
5. The test transcription is made from the scan in which the held-out sheet is drawn; where its lines are covered there, the matched scan that shows them best is used. That choice is made from thumbnails, before any group is read.

The checks were done with AI tools and no person checked each record by hand.
