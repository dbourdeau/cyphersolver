"""30v.7 re-read on the master TIFF (0084_0065), 2 Dec 2026. The earlier inventory (chain.py, keys_eye/30v.7.json as of
27 Nov) put twelve ayn-like signs under three labels (S6, S10, S15). At 2x they are five shapes:
  S6   angular head, like the numeral 4 of the Arabic hand or a sigma (g2.1, g6.1, g10.1, g11.3, g15.4)
  S10  ayn-like head over a closed ring (g4.3, g14.1, g18.5)
  S15  ayn-like head with an open sweeping tail (g19.3); may be a loose S10
  S20  rounded head with a small loop, on a flat base line (g4.2, g15.1)
  S21  small loop on top of a long straight base line (g3.2)
(gN.M = group N, sign M.) A blind grouping of the twelve crops by a second reader gave the same classes
(REPORT.md). All other labels are those of the earlier inventory. With the two rows at the top of f. 4r (13 signs, found after the
81 signs of f. 30v were read): 94 signs, 21 shapes, 23 groups."""
NAME = '30v.7 (re-read)'
LINES = {
    '30v07': "S1 S2 S3 S4 S5 | S6 S7 | S8 S21 S9 | S7 S20 S10",
    '30v08': "| S2 S11 | S6 S7 | S11 S2 S11 S12 S7 S11 S13 |",
    '30v09': "S8 S13 S4 | S11 S2 S13 S8 S11 S14 S3 | S6 S13 S7 S7",
    '30v10': "| S12 S11 S6 S2 | S11 S2 S11 S8 S16 S11 S13",
    '30v11': "| S4 S17 S4 | S10 S5 S8 S2 | S20 S18 S7 S6 | S11",
    '30v12': "S7 | S14 S8 S4 | S11 S2 S11 S17 S10 S11",
    '30v13': "S13 | S8 S4 S15 S19 S4 | S11 S7 S18 S11 |",
    # the block runs on at the top of f. 4r (image 0084_0012), which followed f. 30 before the leaves were disordered
    '4r01': "S6 S7 | S20 S6 S2 S18 | S11 S2 S11 S2 S9",
    '4r02': "S11 S13 |",
}
GROUPS = [g.split() for g in ' '.join(LINES.values()).split('|') if g.strip()]
SEQ = [s for g in GROUPS for s in g]
assert len(SEQ) == 94 and len(GROUPS) == 23 and len(set(SEQ)) == 21, (len(SEQ), len(GROUPS), len(set(SEQ)))
# The line the cipherer had written in clear on the same page (30v l.5), without its first word مولانا
CRIB = 'الشيخ من وسط نجد لا من الاكناف'.split()
KEY = {'S1': 'ا', 'S2': 'ل', 'S3': 'ش', 'S4': 'ي', 'S5': 'خ', 'S6': 'م', 'S7': 'ن', 'S8': 'و', 'S9': 'ط', 'S10': 'د',
       'S11': 'ا', 'S12': 'ك', 'S13': 'ف', 'S14': 'ح', 'S15': 'د', 'S16': 'ص', 'S17': 'ر', 'S18': 'ه', 'S19': 'ع',
       'S20': 'ج', 'S21': 'س'}
WORDS = [''.join(KEY[s] for s in g) for g in GROUPS]
# The compiler's own solution, 4r l.4-7 (found 2 Dec 2026 after the reading; the chain record had it under 3v.12)
SOLUTION_4R = 'الشيخ من وسط نجد لا من الاكناف وفي الفواحش مفنن كامل الاوصاف يري دخول جهنم ان حوي الارداف ويدعي انها من جمله الالطاف'
assert ' '.join(WORDS) == SOLUTION_4R
