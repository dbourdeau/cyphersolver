"""98v.10 as in keys_eye/98v.10.json (checked against the master at 1.2x on 2 Dec 2026: no change). 51 signs, 17 shapes, 12 groups."""
NAME = '98v.10'
LINES = ["S1 S2 | S3 S4 S5 S6 | S1 S7 | S8 S4 S9 S6 S8 |", "S10 S5 S1 S8 | S11 S12 S1 S13 | S12 S4 S9 S6 S8 | S12 S13",
         "S2 S14 S6 | S15 S16 S4 S13 S6 S8 | S3 S8 S12", "S11 S16 | S5 S4 S17 S13 | S8 S4 S9 S6 S8 |"]
GROUPS = [g.split() for g in ' '.join(LINES).split('|') if g.strip()]
SEQ = [s for g in GROUPS for s in g]
assert len(SEQ) == 51 and len(GROUPS) == 12 and len(set(SEQ)) == 17
