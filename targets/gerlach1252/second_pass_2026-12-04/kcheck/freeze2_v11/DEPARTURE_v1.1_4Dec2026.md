# KCHECK crop set v1.1 (4 Dec 2026): departure from PREREG_KCHECK v1.0 section 4

Decided by the coordinator before any judge ran (option A in the v1.0 crop-set report). The v1.0 crop-set freeze
(FREEZE_CROPSET_KCHECK_v1.0.txt, sha256 5b39f60e5f935f9f62501a8a3ce781fe8eac59cf0ed3722890fabe7e82d4bd6a, stamped
04:17:58Z) was never posted and is superseded by this one. The PREREG v1.0 post on #1023 is issuecomment-7400792256.

- Departure: PREREG section 4 names the judge folders `/home/claude/kcheck_judge_J1`, `_J2`, `_J3`. The string
  "kcheck" appeared in each judge's INSTRUCTIONS.md (which prints its folder path) and could be read as a cue toward k.
  The folders are now `/home/claude/sj_a` (judge 1), `/home/claude/sj_b` (judge 2), `/home/claude/sj_c` (judge 3).
  The old folders were deleted before any judge ran.
- Nothing else changed: crops, ids, reference sheet, box table, sealed id map, judge orders (seed 20261204 + 100*j for
  j = 1, 2, 3, mapped to sj_a, sj_b, sj_c), the prompt text and the scoring rule are byte-identical to v1.0 apart from
  the folder path substituted into INSTRUCTIONS.md. Checked by cmp/diff: id map, REFERENCE.jpg, BOXES, all 63 crops,
  and each folder's crops and ORDER.txt identical to its v1.0 counterpart.
- Judge-visible scan (every file name, path and INSTRUCTIONS.md/ORDER.txt text in sj_a, sj_b, sj_c): no "kcheck",
  "check", "gerlach", "Wellcome", "cipher", "German", "MS.309", "disputed" or "control"; the letters under test appear
  only in the six-letter choice list (k, g, o, l, h, d), twice per INSTRUCTIONS.md, and as the row labels of
  REFERENCE.jpg. File names in the folders: INSTRUCTIONS.md, ORDER.txt, REFERENCE.jpg, crops/X###.jpg only. JPEGs
  carry no metadata beyond the JFIF header.
- Built by `build_kcheck_v1_1.py` (v1.0 with the folder names changed).
