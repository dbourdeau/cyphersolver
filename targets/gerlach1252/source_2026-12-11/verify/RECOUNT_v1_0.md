# RECOUNT v1.0: independent recount of Gerlach against Aureum vellus 1598 "Modus procedendi"

Written 11 Dec 2026 14:42 AEST by an independent recount agent (Claude). Rule frozen first in FREEZE_v1_0.md and stamped (manifest sha256 cfaf4c63d65168c5f3dda897acd766cf211b0770fb314a6136be428e12fefc73, Sectigo RFC 3161 11 Dec 2026 04:41:50 GMT; FreeTSA HTTP 500; OpenTimestamps submitted). av_ngram.log, av_ngram.py and check_v1_0/scripts/ngram.py were not opened. AI tools only; no person checked each record by hand. Counted against poor OCR.

## Bottom line

**The recount agrees on the picture; it does not reproduce the addendum's figures exactly.** [measured]
- Pp.69-98 share far more 4-word runs with the 1598 "Modus procedendi" than any of 17 control slices: 115 runs, 35.8 per 1,000 (controls 0 to 3). The addendum gave 87, 26.6. Same finding; my rate is about 35% higher, outside the 20% band I set in the freeze. Cause, most likely: my normalisation levels spelling harder (c->k, inner h dropped, doubled letters collapsed). [derived]
- Pp.20-29 and pp.40-68 stand above every control too, but on small counts made of stock phrases and one Latin quotation. Weak, not evidence of the same wording. [measured; reading derived]
- Pp.99-106 (multiplicatio): 1 shared run, at control level. Agrees with the addendum's statement that Aureum vellus does not carry the Arcanum. [measured]
- Pp.107-178: 0. Agrees. [measured]

## Command

```
python3 -I verify_av.py check_v1_0/gerlach_reading_pages.json prior2_v1_0/raw/aureumvellusoder01tris.txt verify/run_v1_0
```
Inputs: Aureum vellus OCR sha256 64e9f84c...0825a9 (same file as the addendum); Gerlach reading JSON sha256 34d73403da523a20cf5f5c09534a6279ac0eddceea0ace5f22d559a4053b3a14. Target = OCR lines 14995-15823, 5,784 normalised words (book 116,767 words; target at words 83,609-89,393).

## Result (run_v1_0/verify_av.log)

| Section | Gerlach words | shared runs | distinct | per 1,000 | 17 control slices (5,784 words each) | control max | above every control |
|---|---|---|---|---|---|---|---|
| A pp.20-29 | 990 | 10 | 7 | 10.1 | 0,1,1,0,0,1,5,1,1,0,0,2,0,0,0,0,1 | 5 | yes (weak) |
| B pp.30-38 | 743 | 5 | 4 | 6.7 | 1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1 | 1 | yes (weak) |
| C pp.40-68 | 1,625 | 12 | 12 | 7.4 | 0,0,0,1,1,0,0,0,0,0,0,0,2,1,0,1,0 | 2 | yes (weak) |
| D pp.69-98 | 3,212 | 115 | 115 | 35.8 | 0,1,0,2,1,1,2,0,0,3,2,2,0,3,0,1,1 | 3 | **yes** |
| E pp.99-106 | 767 | 1 | 1 | 1.3 | 0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0 | 1 | no |
| F pp.107-178 | 3,242 | 0 | 0 | 0.0 | 1,0,1,0,1,0,1,1,1,0,1,0,1,2,0,0,1 | 2 | no |

Arithmetic, D: 115 / 3,212 x 1,000 = 35.80. A: 10 / 990 x 1,000 = 10.10. C: 12 / 1,625 x 1,000 = 7.38. E: 1 / 767 x 1,000 = 1.30. [derived]

What the small counts are made of [measured, run log]:
- A: "und seze es in", "seze es in ein", "es in ein balneum", "bis es sik ales", "leder ein mal oder", "reine glas skalen und" (6 pages, stock recipe wording). The highest control slice (words 39,704-45,488) shares 5 runs with A, including "bis auf die olitet" and "mit dem sigilo hermetis": the gold-process vocabulary is common in this book.
- C: 8 of 12 on p.45, one Latin passage ("complexio eius est temperata ... frigiditate humiditate et siccitate nec in eo aliquid"), plus 4 on pp.49-50.
- D: 19 pages; densest pp.74-85 (5 to 14 each: p.78 14, p.85 12, p.76 11, p.80 11, p.84 11). Includes "darumb ist die sel ein bant ...", the example the addendum gives.

## Against the addendum (Finding A table)

| Section | Addendum count / per 1,000 | Recount | Verdict |
|---|---|---|---|
| A pp.20-29 | 9 / 8.9 | 10 / 10.1 | agree |
| B pp.30-38 | 5 / 6.7 | 5 / 6.7 | agree (same) |
| C pp.40-68 | 5 / 3.0 | 12 / 7.4 | count differs; both small, both above control |
| D pp.69-98 | 87 / 26.6 | 115 / 35.8 | same finding; rate 35% higher than the addendum |
| pp.99-106 | not given | 1 / 1.3 | agrees with "AV does not carry the Arcanum" |
| pp.107-178 | 0 / 0.0 | 0 / 0.0 | agree |
| Controls | 6 slices, max 2 | 17 slices, max 5 (A), 3 (D) | same picture |

The addendum's strongest pages (pp.74-84) and its pp.78/82/83 point are reproduced: p.78 14, p.82 8, p.83 3. [measured]

## Points for the filing

1. Say pp.69-98 (densest pp.74-85) for the Aureum vellus match. Do not cite pp.20-29 or pp.40-68 as matching Aureum vellus: their shared runs are stock phrases and a Latin quotation. [derived]
2. Give the figure as a range across two independent counts: 26.6 to 35.8 shared 4-word runs per 1,000 words (controls 0 to 3 per slice). [derived]

## Files

FREEZE_v1_0.md, verify_av.py, run_v1_0/verify_av.log, run_v1_0/verify_av.json, stamps_freeze/ (the freeze stamp). The result stamps are listed in ../SOURCE_IDENTIFICATION.md.
