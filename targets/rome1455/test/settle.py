"""Build the settled transcription: start from reading B (the blind helper) and apply the settlement decisions made on
enlarged image crops (img/settle/*), keyed by line and B token index (0-based, braces and '|' excluded).
Decisions are listed in SETTLEMENT_<rec>.tsv: line, B index, action (set/insert_before/delete), value, reason."""
import sys, re, csv


def main(rec, pb, tsv, out):
    lines = {}
    order = []
    for ln in open(pb):
        if not ln.startswith("L"):
            continue
        tag, rest = ln.rstrip("\n").split(" ", 1)
        order.append(tag)
        lines[tag] = rest
    edits = {}
    for row in csv.DictReader(open(tsv), delimiter="\t"):
        edits.setdefault(row["line"], []).append(row)
    with open(out, "w") as f:
        f.write(f"# {rec}: settled transcription (blind helper's reading B with the image settlements of {tsv}).\n")
        for tag in order:
            rest = lines[tag]
            m = re.match(r"(\{[^}]*\}\s*)?(.*)", rest)
            head, body = (m.group(1) or ""), m.group(2)
            toks = body.split()
            idx = [k for k, t in enumerate(toks) if t != "|"]
            ops = sorted(edits.get(tag, []), key=lambda r: -int(r["b_index"]))
            for r in ops:
                k = idx[int(r["b_index"])] if int(r["b_index"]) < len(idx) else len(toks)
                if r["action"] == "set":
                    toks[k] = r["value"]
                elif r["action"] == "delete":
                    toks[k] = None
                elif r["action"] == "insert_before":
                    toks.insert(k, r["value"])
            toks = [t for t in toks if t is not None]
            f.write(f"{tag} {head}{' '.join(toks)}\n")


if __name__ == "__main__":
    main(*sys.argv[1:5])
