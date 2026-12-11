"""Write validation.tsv for docs/_validate.py: each cipher token of the four letters with the letter(s) key.json gives
it (frozen R5523 key plus the graded post_freeze values; pairs 2+o / 2+w read u; '-' a null or point; '?' no value;
divider strokes 'sl' left out). Run from this folder: python make_validation.py"""
import json, re
from pathlib import Path
K = json.load(open("key.json"))
val = dict(K["frozen_key"]["values"])
for s, d in K["post_freeze"].items():
    val[s] = d["value"]
out = ["# model: it-cinquecento", "# source: transcription_R5535/R5537/R5520/R5541.txt with key.json (first values)",
       "# note: the values the readings rest on; second values (key.json second_values) not used here"]
for rec in ("R5535", "R5537", "R5520", "R5541"):
    for ln in Path(f"transcription_{rec}.txt").read_text().splitlines():
        if not ln.startswith("L"):
            continue
        toks = [x.rstrip("?") if x != "?" else x for x in ln.split()[1:]]
        k = 0
        while k < len(toks):
            t = toks[k]
            if t == "sl":
                k += 1; continue
            if t == "2" and k + 1 < len(toks) and toks[k + 1] in ("o", "w"):
                out.append(f"{t}{toks[k + 1]}\tu"); k += 2; continue
            v = val.get(t)
            v = "-" if v in ("", "·") else (v if v else "?")
            out.append(f"{t}\t{v}"); k += 1
Path("validation.tsv").write_text("\n".join(out) + "\n")
print(len(out) - 3)
