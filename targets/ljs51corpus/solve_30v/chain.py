"""30v.7 as transcribed in keys_eye/30v.7.json (by-eye inventory on the master TIFF, 27 Nov 2026): 81 signs, 19 shapes,
20 groups. GROUPS is the list of word groups, each a list of sign labels."""
LINES = [
    "S1 S2 S3 S4 S5 | S6 S7 | S8 S6 S9 | S7 S6 S10",
    "| S2 S11 | S6 S7 | S11 S2 S11 S12 S7 S11 S13 |",
    "S8 S13 S4 | S11 S2 S13 S8 S11 S14 S3 | S15 S13 S7 S7",
    "| S12 S11 S15 S2 | S11 S2 S11 S8 S16 S11 S13",
    "| S4 S17 S4 | S15 S5 S8 S2 | S6 S18 S7 S6 | S11",
    "S7 | S14 S8 S4 | S11 S2 S11 S17 S10 S11",
    "S13 | S8 S4 S15 S19 S4 | S11 S7 S18 S11 |",
]
GROUPS = [g.split() for g in ' '.join(LINES).split('|') if g.strip()]
SEQ = [s for g in GROUPS for s in g]
assert len(SEQ) == 81 and len(GROUPS) == 20 and len(set(SEQ)) == 19, (len(SEQ), len(GROUPS), len(set(SEQ)))
