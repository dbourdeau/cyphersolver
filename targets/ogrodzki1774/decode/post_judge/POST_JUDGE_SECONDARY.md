# POST-JUDGE SECONDARY decode (exposed: made after the blind judge's score and after reading its error notes). NOT the figure of record.
Figure of record: blind strict judge, 457/636 = 71.9 % sense (s589 74.1 %, s587 63.8 %), on the v2-key decode of the frozen transcriptions.
Inputs here: key v4 (keySpa/key_spa_v4.tsv, md5 bb259bf96f98c1f46e87e61c04550999, frozen 14:56:06Z) and tx v2 (frozen 14:56:30Z).
Mechanical counts (decode.py, dash rule = cut):
- s587L: 145 groups, 4 nulls, 141 non-null; S 139/141 = 98.6 % (v2 record: 130/141 = 92.2 %); N 1 ([688] at L03).
- s589L: 512 groups, 10 nulls, 502 non-null; S 492/502 = 98.0 % (record 480/502 = 95.6 %); N 2 ([688] at L07, [5] at L23).
- s586R (working, not held-out): 551 groups, 8 nulls, 543 non-null; S 526/543 = 96.9 % (v2/tx v1: 492/539 = 91.3 %).
Readings changed: s587L02 "[687] ego Dworu" -> "swoyego Dworu"; s587L04/L06 "oyci" -> "ości" (dotychczas ... "Jegomości"); s589L04 "[083]" -> "że" (sense-guided, '?');
s589L01 "M ą" -> "Maj ą" (v3 Major); s589L23 "stan" -> "stwo" (v3).
Made worse: 688 removed (v4) leaves [688] at s587L03 and s589L07 where v2 'swoi' read plausibly ("a la swoi..."). s589's hand writes a plain 8, so 688 is really used:
the table may hold both 687 and 688, or the clerk used 688. Open; a key v5 should not be made from this without new key evidence.
Sense was NOT re-judged here; no new sense percentage is claimed.

## s589 non-null count: 502, and the judge's 495
Enumeration (decode.py ledger): 512 groups - 10 nulls = 502 non-null. Of these, 12 decode to an EMPTY string because the cut rule removes the whole value:
mid-line: L01 69_a (d cut 1), L07 683_f, L13 683_f; line-initial dashed groups: L04 186^, L11 453_c^, L13 364_a^, L14 361^, L15 350^, L16 377^, L18 834^, L19 379^, L27 97^.
In the printed decode the mid-line ones show as double spaces (L01, L07, L13) and the line-initial ones as leading spaces, so a reader sees 502 - 12 = 490 tokens.
The judge's 495 = 502 - 7. I cannot reproduce 7 exactly from the files (judge/ not opened); the most likely cause is that some empty-valued groups were counted
and others (double spaces) were not. 636 - 495 = 141 matches s587L non-null exactly, so the whole difference is on s589.
