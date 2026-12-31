#!/usr/bin/env python3
"""Offline route-transposition and crib-proven codebook decoder for the 1872-1877 U.S. War Department cipher book (41 telegrams).

Usage:
    python3 targets/wardept1872/decode.py          # print decoded texts
    python3 targets/wardept1872/decode.py --write  # regenerate decryption/*.txt and work/counts.tsv
    python3 targets/wardept1872/decode.py --check  # verify decryption/*.txt and counts match
"""
import argparse
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ('092-0954', '035-0181', '035-0185', '035-0189', '035-0211', '035-0219', '035-0241', '035-0254', '035-0265', '035-0271', '035-0298', '035-0323', '035-0344', '035-0349', '035-0356', '035-0367', '035-0368', '035-0371', '035-0375', '094-0103', '094-0106', '035-0581', '035-0838', '035-0887', '035-0925', '035-1029', '094-0498', '036-0944', '036-0986', '036-0988', '036-1001', '036-1002', '036-1013', '036-1014', '036-1043', '036-1063', '036-1065', '036-1130', '037-0095', '037-0335', '037-0377')
FILLER_COUNTS = {'094-0498': 2, '035-0265': 1}

# Positions (0-based in routed message stream, excluding trailing fillers) of open unattested code words,
# spine-clipped word (035-1029 pos 8), or clerk-reversed lower-half spans (037-0377).
OPEN_POSITIONS = {k: set(v) for k, v in {
    "092-0954": [2, 6, 9, 12, 27, 31, 33, 35],
    "035-0181": [1, 9, 22],
    "035-0185": [1, 2, 9, 12, 14, 21, 22],
    "035-0189": [12, 13, 14],
    "035-0211": [3, 10, 13, 18, 25, 27, 33, 34],
    "035-0219": [0, 1, 2, 9, 10, 12, 13, 16, 20, 21, 31, 33, 35, 45, 46],
    "035-0241": [0, 2, 9, 11, 16, 17, 20, 26, 33, 38, 40, 43, 48, 52, 55, 57, 58, 63, 64, 66, 69, 80, 94, 97],
    "035-0254": [1, 2, 4, 7, 14, 35],
    "035-0265": [1, 2, 12, 16, 22, 31, 39, 43, 49, 52, 62, 64, 75, 78, 80, 82, 90, 91],
    "035-0271": [],
    "035-0298": [0, 3, 7, 8, 15, 23, 24, 28, 30],
    "035-0323": [2, 5, 6, 7, 8, 9, 14],
    "035-0344": [1, 2, 4, 9, 11],
    "035-0349": [1, 3, 6, 8, 10, 14],
    "035-0356": [1, 3, 4, 5, 7, 9],
    "035-0367": [1, 10, 14, 17, 19, 20, 24, 26, 28, 34, 50, 52, 53, 57, 61, 66, 68, 71, 75, 80, 89, 94, 95, 101, 110, 112, 115, 121, 126, 130, 131, 139, 142, 146, 148, 149, 150, 151, 152],
    "035-0368": [11],
    "035-0371": [1, 14, 18, 21, 34, 35, 42, 46, 47, 48, 49],
    "035-0375": [1, 14, 26, 38, 39],
    "094-0103": [2, 4, 6, 8, 13, 19, 22, 24, 27, 31, 33, 37, 42, 45, 51, 54, 55],
    "094-0106": [4, 7, 23],
    "035-0581": [0, 3, 5, 11, 21, 25, 28, 30, 34, 53, 54, 56, 58],
    "035-0838": [3, 7, 8, 11, 13, 14, 19, 21, 23, 24, 26, 28, 30, 32, 33, 37, 39, 41, 42, 44, 48, 58, 59],
    "035-0887": [0, 1, 5, 16, 18, 26, 28, 29],
    "035-0925": [0, 2, 8, 14, 18, 25, 27, 31, 33, 35, 39],
    "035-1029": [0, 1, 5, 8, 12, 13, 19, 20, 22, 23, 24],
    "094-0498": [0, 5, 10, 12, 15, 18, 25],
    "036-0944": [4, 7, 8, 11, 13, 19, 20, 31, 33, 40, 41, 42, 45],
    "036-0986": [0, 1, 2, 6, 17, 18, 21],
    "036-0988": [10, 18, 19, 21, 22, 25, 32, 34, 36, 37],
    "036-1001": [0, 3, 5, 6, 7, 9, 14, 15, 17, 18, 28, 30, 38],
    "036-1002": [3, 4, 6, 10, 11, 16],
    "036-1013": [1, 5, 7, 8],
    "036-1014": [1, 5, 7, 10, 15, 16, 25, 32, 37, 39],
    "036-1043": [5, 6, 12, 14, 16, 18, 20, 23, 26, 29, 32, 38, 39],
    "036-1063": [1, 2, 4, 5, 9, 12, 17],
    "036-1065": [5, 7, 11, 12, 13, 15, 22, 23, 26, 29, 33, 36, 37, 41, 42, 43, 46, 51, 53, 54, 58, 59, 72, 83, 90, 95, 97, 102],
    "036-1130": [1, 2, 5, 7, 9, 10, 11, 12, 16, 17, 18, 20, 23, 28, 30],
    "037-0095": [1, 2, 7, 9, 11, 32, 34, 37, 39, 43, 50, 52, 55, 56, 67, 70, 72, 81, 104, 108, 122, 123, 124, 125],
    "037-0335": [22, 42, 53, 61, 76],
    "037-0377": [0, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 22, 29, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 51, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 72, 79, 85, 92, 93, 96, 97],
}.items()}


def load_key():
    routes = {}
    with open(HERE / "key_routes.tsv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            ncols = int(row["ncols"])
            rstr = row["route"].strip()
            routes[row["indicator"]] = (ncols, rstr)
            if row["indicator"] == "Edinburgh":
                routes["Edinburg"] = (ncols, rstr)
    codewords = {}
    with open(HERE / "key_codewords.tsv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            codewords[row["codeword"].lower()] = row["plaintext"]
    return routes, codewords


def load_tokens(doc_id):
    text = (HERE / "transcription" / f"{doc_id}.txt").read_text(encoding="utf-8")
    lines = [l.strip() for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    return [w.strip(".,;:") or w for w in " ".join(lines).split()]


def apply_route_spec(body, ncols, rstr):
    assert len(body) % ncols == 0, (len(body), ncols, rstr)
    nrows = len(body) // ncols
    rows = [body[r * ncols : (r + 1) * ncols] for r in range(nrows)]
    routed = []
    for step in rstr.split():
        if "@" in step:
            col_dir, rng = step.split("@")
            col1, direction = int(col_dir[:-1]), col_dir[-1]
            a, b = [int(x) for x in rng.split("..")]
            if a <= b:
                r_idx = range(a - 1, b)
            else:
                r_idx = range(a - 1, b - 2, -1)
            routed.extend(rows[r][col1 - 1] for r in r_idx)
        else:
            col1, direction = int(step[:-1]), step[-1]
            col = [r[col1 - 1] for r in rows]
            routed.extend(col if direction == "d" else col[::-1])
    return nrows, rows, routed


def decode_doc(doc_id, routes, codewords):
    toks = load_tokens(doc_id)
    indicator = toks[0]
    body = toks[1:]
    ncols, rstr = routes[indicator]
    nrows, rows, routed = apply_route_spec(body, ncols, rstr)
    nfill = FILLER_COUNTS.get(doc_id, 0)
    msg = routed[: len(routed) - nfill] if nfill else routed
    fillers = routed[len(routed) - nfill :] if nfill else []
    open_pos = OPEN_POSITIONS[doc_id]
    annotated = []
    plain_count = 0
    crib_count = 0
    for i, w in enumerate(msg):
        if i in open_pos:
            annotated.append(f"[{w}]")
        elif w.lower() in codewords:
            val = codewords[w.lower()]
            annotated.append(val)
            crib_count += 1
        else:
            annotated.append(w)
            plain_count += 1
    return {
        "doc": doc_id,
        "indicator": indicator,
        "nrows": nrows,
        "ncols": ncols,
        "route_str": rstr,
        "rows": rows,
        "routed": routed,
        "msg": msg,
        "fillers": fillers,
        "annotated": annotated,
        "open_count": len(open_pos),
        "plain_count": plain_count,
        "crib_count": crib_count,
        "read_count": plain_count + crib_count + len(fillers),
        "grid_words": len(body),
    }


def format_decryption(res):
    lines = [
        f"# Mechanical route-transposition and crib-proven codebook decode for {res['doc']}",
        f"# Indicator: {res['indicator']} ({res['nrows']} rows x {res['ncols']} columns = {res['grid_words']} grid words; route: {res['route_str']})",
        "",
        "== Grid (cipher words written row by row)",
    ]
    for i, r in enumerate(res["rows"], 1):
        lines.append(f"R{i}: " + " ".join(r))
    lines.extend([
        "",
        "== Routed stream (crib-proven code words substituted; open code words in brackets)",
        " ".join(res["annotated"]),
    ])
    if res["fillers"]:
        lines.extend(["", "== Trailing fillers", " ".join(res["fillers"])])
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="write decryption/*.txt and work/counts.tsv")
    ap.add_argument("--check", action="store_true", help="verify decryption/*.txt and counts")
    args = ap.parse_args()

    routes, codewords = load_key()
    tot_grid = tot_plain = tot_crib = tot_fill = tot_open = 0
    ok = True
    count_rows = []
    for doc_id in DOCS:
        res = decode_doc(doc_id, routes, codewords)
        tot_grid += res["grid_words"]
        tot_plain += res["plain_count"]
        tot_crib += res["crib_count"]
        tot_fill += len(res["fillers"])
        tot_open += res["open_count"]
        count_rows.append((
            doc_id, res["indicator"], f"{res['nrows']}x{res['ncols']}",
            res["grid_words"], res["plain_count"], res["crib_count"],
            len(res["fillers"]), res["read_count"], res["open_count"],
            f"{res['read_count']/res['grid_words']:.4f}",
        ))
        rendered = format_decryption(res)
        out_path = HERE / "decryption" / f"{doc_id}.txt"
        if args.write:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(rendered, encoding="utf-8")
        elif args.check:
            if not out_path.exists() or out_path.read_text(encoding="utf-8") != rendered:
                print(f"FAIL: {out_path.name} differs from decoder output", file=sys.stderr)
                ok = False
        else:
            print(f"=== {doc_id} ({res['indicator']}, {res['nrows']}x{res['ncols']}) ===")
            print(" ".join(res["annotated"]))
            print()

    if args.write:
        cpath = HERE / "work" / "counts.tsv"
        cpath.parent.mkdir(parents=True, exist_ok=True)
        with open(cpath, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t", lineterminator="\n")
            w.writerow(["doc", "indicator", "grid", "grid_words", "plain_words", "crib_codewords", "fillers", "read_words", "open_words", "read_share"])
            w.writerows(count_rows)

    tot_read = tot_plain + tot_crib + tot_fill
    if args.check:
        if not ok:
            sys.exit(1)
        print(
            f"PASS: {len(DOCS)} telegrams, {tot_grid} grid words (+{len(DOCS)} indicators = {tot_grid + len(DOCS)} tokens), "
            f"{tot_read} read ({tot_read/tot_grid:.4f}: {tot_plain} plain + {tot_crib} crib-proven codewords + {tot_fill} fillers), "
            f"{tot_open} open"
        )


if __name__ == "__main__":
    main()
