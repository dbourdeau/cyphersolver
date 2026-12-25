# Protocol, written 24 Dec 2026 before any alignment of despatch 001 with ZbPop 421 item 039 by us

Known before writing: both images copies of the clear (frozen, SHA-256 in gel_copies.sha256); KubaFracek's PR #3555 (item 039 continues
despatch 001; 13 values paired, 7 by context, with their token places in 001, some of them in our test part); coverage counts of the
older keys on groups_001.txt from token 620 on (1,582 groups; key A 1,258, A+K4 1,481). No alignment has been made by us.
Not blind: the evidence column of #3555 shows about 25 places. The freeze is local (nothing pushed).

Files: cipher `transcription/groups_001.txt` (unchanged, 2,202 groups); clear copy A (ruling on doyscia: copy B, checked on the image).
Keys: A = commonest code-A value of align/pairs_all.tsv (five other despatches of 1791, 001 not among them); K4 = deboli1788/key_K4.tsv.
#3555's 20 values are NOT used in any measurement.
Normalisation: lower case, diacritics off, y and j written i, punctuation and struck words out.
Alignment: align_dp.c; every group takes a span of 0-12 letters; cost = edit distance to its value; group without value: 1 for 1-8 letters,
1.5 for none; punctuation groups take nothing; the cipher start and end are free, the clear is used whole.
Score = share of groups with a (non-empty) value under the tested key whose span is exactly the value.

M1 attachment: key A alone, whole cipher, free start. Controls: 200 shuffles of the values among the groups; and the five other clears of the
   folder cut to the same length. PASS if score >= 0.60 and >= best control + 0.30.
M2 the 1788 values in 1791: score of the groups valued by K4 only (no value in A), alignment with A+K4. Controls: 200 shuffles of the K4 values
   among those groups, A unchanged. PASS if >= 0.60 and >= best control + 0.30.
M3 held out: the zone found by M1 is cut at 60 % of its groups. From the first part (alignment A+K4) a key L is learned: for each group type,
   the commonest span, counted only where the previous and next lettered groups are exact. L ALONE is then measured once on the last 40 %.
   Controls: 200 shuffles of L. PASS if score >= 0.60 and >= best control + 0.30.
   Reported apart, not decisive: the L types with no value in A nor K4 and not in #3555 that occur again in the last 40 %.
Whatever the results they are reported. After M1-M3 the whole zone is aligned again with everything and corrected by hand; that alignment
is a product, not a measurement.
