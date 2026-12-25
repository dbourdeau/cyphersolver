# Protocol: Bü 707 views 451-456 (No 74 and its annex, June 1801) and Bü 404 views 11-12 (No 5 to Batz, 31 July 1802)

Written on 25 December 2026 before any table was applied to these pieces. Known beforehand: the author has seen the sheets on small screen captures (731 and 1126 px for a double page) and the calibration of `seckendorf1801`; no group had been looked up.

Fixed tables, unchanged: `key_batz.tsv` (Bü 402), `key_ligny_517.tsv` (Normann, October-November 1801), `key_abel.tsv` (Abel, 1797-1799).

Copies: two new agents (A, B) copy each cipher from the same enlarged captures by shape, with no table, no other copy and no word about the content. Both copies are hashed before a table is applied. The number of agreeing groups is given.
Measure 1 (which table): `test_short.py` on copy A and on copy B, each piece apart, 10000 shuffled tables, thresholds as in `seckendorf1801`: score above every control, 10 triples or more, 90 % of the groups in the table. A table is taken only if it passes on both copies.
Measure 2 (words): among the letter codes where A and B agree, the share that is in the table.
No value of any table may be changed.

Reading, if a table passes. Where A and B agree, the group is kept. Where they differ, the image is looked at again and the choice is listed with its ground. A choice between two copied forms that rests on the sense, or a group read otherwise than by both copies, is not counted as read: its word is a hole. Text in clear between the groups is copied by A and B too and is not counted. "Read" only in the sense of the repository (`docs/_check_profile.py`), counted in cipher words.

Clear of the time: none seen for No 74 by the survey of the bundle (views 438-512); this is a survey on the screen, not a proof.
