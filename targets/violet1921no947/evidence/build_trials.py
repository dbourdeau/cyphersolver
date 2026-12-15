"""Build source-indexed 907-position hypotheses. '?' always occupies one position."""
P6_REREADS = {69: "OUUOO"}
BASE_EDITS = {
    41: ("AXHTT", "AXHTT", "Repartition the ten written letters at p. 6 positions 41–42"),
    42: ("NTPOT", "NTPOT", "Repartition the ten written letters at p. 6 positions 41–42"),
    66: ("MN?OP", "MNTOP", "Third letter looks overstruck on p. 6"),
    70: ("IIJI?", "IIJIU", "Station 17.1.5 supplies a fifth letter; final n/u uncertain"),
    71: ("OPBSI", "OPBSI", "Repartition OPBSIOI SSI; station 17.2.1–2 supports boundary"),
    72: ("OISSI", "OISSI", "Repartition OPBSIOI SSI; station 17.2.1–2 supports boundary"),
    80: ("T?NKT", "TNNKT", "Printed THNNKT has six; station 17.3.3 also has an uncertain middle"),
    119: ("AT?DX", "ATODX", "Station 17.9.3 shows an inked letter between t and d"),
    120: ("LZA??", "LZALI", "Printed LZAD; station 17.9.4 supplies a five-letter alternative"),
    165: ("SI???", "SIUSV", "Printed SINW; station 18.4.7 appears five-letter, with different ending"),
}
AFTER = {
    42: [("IIRKO", "IIRKO", "16.7.7")],
    69: [("STIJS", "STIJS", "17.1.4")],
    70: [("IAA?K", "IAAUK", "17.1.6")],
    127: [("IRI?D", "IRIBD", "17.10.5")],
}
BLOCK = [
    ("DKPUK", "DKPUK", "17.11.3"),
    ("EEGUI", "EEGUI", "17.11.4"),
    ("EEGUI", "EEGUI", "17.11.5"),
    ("IIXRY", "IIXRY", "17.11.6"),
    ("KHIAE", "KHIAE", "17.11.7"),
]
P16_EXTRA = ("?????", "LXARE", "16.10.3")
TRIALS = {
    "907-a": (False, True),
    "907-b": (True, False),
    "912-both": (True, True),
    "902-neither": (False, False),
}


def splice(groups, include_p16, keep_repeat):
    for position, group in enumerate(groups, 1):
        if position == 132:
            for masked, hypothesis, station in BLOCK:
                if station != "17.11.5" or keep_repeat:
                    yield masked, hypothesis, "132*", station, "Station block replacing printed DKIOE"
            continue
        masked, hypothesis, note = BASE_EDITS.get(position, (group, group, "Typescript"))
        if position in P6_REREADS:
            note = "Typescript re-read from scan"
        yield masked, hypothesis, str(position), "-", note
        if position == 58 and include_p16:
            yield *P16_EXTRA[:2], "-", P16_EXTRA[2], "Unresolved apparent XARE sequence given one slot"
        for addition, filled, station in AFTER.get(position, []):
            yield addition, filled, "-", station, "Station-only group"
