"""Adapter for docs/_replay.py: Union Cipher Book No. 2 (Bashful route + mssEC 47) on transcription/657765546.txt against reading/657765546.md."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/",
    "reading": "reading/",
}

_spec = importlib.util.spec_from_file_location("beckwith1865_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

NUM_WORDS = {
    "3 P.M.": "three p.m.",
    "3": "three",
    "10. A.M.": "ten a.m.",
}


def mechanical():
    cw = _d.load_codewords()
    res = _d.decode_doc("657765546", cw)
    items = []
    # Emit closing filler ("around" at R9 C7) and punctuation codewords (Period, Parenthesis) as null tokens
    for idx, (raw, val, kind) in enumerate(res["decoded"]):
        if idx == 62 and raw.lower() == "around":
            items.append((raw, ""))
            continue
        if kind == "code" and val in ("Period", "Parenthesis"):
            items.append((raw, ""))
            continue
        # Only exact Book No. 2 codewords substitute key values; phonetic words stay verbatim so replay marks them.
        # For kind == "code_slip" ("exton", missing initial S of Book No. 2 "Sexton"), prefix '#' to mark the dropped
        # leading letter without pre-substituting "Front"; bare "exton" right after "the" hits a 4.0/4.0 DP tie in
        # docs/_replay.py align() that steals the final 'e' of "the".
        if kind == "code":
            out_val = NUM_WORDS.get(val, val)
        elif kind == "code_slip":
            out_val = f"#{raw}"
        else:
            out_val = raw
        parts = [p for p in out_val.split() if any(ch.isalpha() or ch == "#" for ch in p)]
        if not parts:
            continue
        items.append((raw, " ".join(parts)))

    # Group multi-token phonetic words ("Steve hens" -> [Stephens], "Note I fry" -> [notify]) as single word units
    words = []
    i = 0
    while i < len(items):
        if i + 1 < len(items) and items[i][0] == "Steve" and items[i + 1][0] == "hens":
            words.append([items[i], items[i + 1]])
            i += 2
        elif i + 2 < len(items) and items[i][0] == "Note" and items[i + 1][0] == "I" and items[i + 2][0] == "fry":
            words.append([items[i], items[i + 1], items[i + 2]])
            i += 3
        else:
            words.append([items[i]])
            i += 1
    # Emit the 7 pencil-underlined column check words as null tokens so replay covers all 70 cipher units (67 word units)
    for _, _, raw in res["blinds"]:
        words.append([(raw, "")])
    return [("657765546", words)]


def reading():
    raw = open(os.path.join(HERE, "reading", "657765546.md"), encoding="utf-8").read()
    m = re.search(r"## Reading\n\n(.*)$", raw, re.S)
    txt = " ".join(l.strip() for l in m.group(1).splitlines() if l.strip() and not l.strip().startswith("#")) if m else ""
    return {"657765546": txt}
