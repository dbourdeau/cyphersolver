# PREREG - hand key of portion A of C2 99, tested on ANOM COL F5A 45 (24 Dec 2026)
Written after the hand alignment (aligned_A.txt, K_hand_A.tsv frozen below), before any F5A 45 text was opened in this session.
- Learning: portion A only (views 086, 087, 089 top). The 27 published values and four more named in MESURES.md (14, 72, 480, 657) were known
  beforehand; they and all codes seen in those lists are marked seen_before = yes and are NOT scored.
- View 088 is not a test: it was measured three times on 21 Dec, used for table v2, and read by the author of the alignment today.
- Test: F5A 45, pieces A (25 June 1775) and B1 (27 June 1776, first part): `F5A_A_train.txt`, `F5A_B1_train.txt`. They trained the draft key K_AB;
  no value of the hand key comes from them. B2 was measured in an earlier session, so it is reported apart, without a verdict.
- One run of `test_F5A.py`. Success (values carry over): primary hit rate >= 0.60 AND >= best of 2000 controls + 0.20. A window hit is weaker than a
  word-by-word reading: success validates the values as a set, not each value.
- Second, descriptive: hand key + published values against view 088 with the old measure.py, labelled "spent, in-sample for the reader".
