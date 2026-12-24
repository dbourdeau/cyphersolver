#!/usr/bin/env python3
"""Independent mechanical replay of the four 55-letter Schleswig-Holstein triangular transposition telegrams (cat. 647)."""
import json
import os
import re

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

HERE = os.path.dirname(os.path.abspath(__file__))


def _tagged(name):
    """{telegram: letters} from the lines "TGn: ..." of a text file."""
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return {m[1]: m[2].replace(" ", "") for m in re.finditer(r"^(TG\d): (.+?)\s*$", f.read(), re.M)}


def _cases():
    """(telegram, key, letters sent, plaintext, marked positions), read from transcription.txt, key.tsv and decryption.txt."""
    sent, plain = _tagged("transcription.txt"), _tagged("decryption.txt")
    out = []
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        for line in f.read().splitlines()[1:]:
            tid, _date, key, _algorithm, errors = line.split("\t")
            m = re.match(r"pos (\d+)(?:-(\d+))?", errors)
            marked = set(range(int(m[1]), int(m[2] or m[1]) + 1)) if m else set()
            out.append((tid, key, sent[tid], plain[tid], marked))
    return out


CASES = _cases()


def _order_coords(key_str):
    key_digits = [int(ch) for ch in key_str]
    coords = []
    for d in range(10):
        c = key_digits.index(d)
        for r in key_digits:
            if c <= r:
                coords.append((r, c))
    return coords


def encrypt_triangle(pt, key_str):
    rows = []
    idx = 0
    for r in range(10):
        rows.append(list(pt[idx:idx + r + 1]))
        idx += r + 1
    return "".join(rows[r][c] for r, c in _order_coords(key_str))


def decrypt_triangle(ct, key_str):
    rows = [[""] * (r + 1) for r in range(10)]
    for ch, (r, c) in zip(ct, _order_coords(key_str)):
        rows[r][c] = ch
    return "".join("".join(row) for row in rows)


def mechanical():
    for tid, key_str, ct_sent, _pt, _marked_pos in CASES:
        pt_mech = decrypt_triangle(ct_sent, key_str)
        yield tid, [[(f"{tid}:{i + 1}", ch.lower()) for i, ch in enumerate(pt_mech)]]


def reading():
    out = {}
    for tid, key_str, ct_sent, pt_exp, _marked_pos in CASES:
        pt_mech = decrypt_triangle(ct_sent, key_str)
        pieces = []
        for m, e in zip(pt_mech.lower(), pt_exp.lower()):
            pieces.append(e if m == e else f"[{e}]")
        out[tid] = "".join(pieces)
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    tsv = ["telegram\tpos\tct_sent\tct_by_key\tstatus"]
    exact = marked = unmarked = 0
    for tid, key_str, ct_sent, pt, marked_pos in CASES:
        ct_calc = encrypt_triangle(pt, key_str)
        assert len(ct_calc) == 55
        for i, (s, c) in enumerate(zip(ct_sent, ct_calc)):
            if s == c:
                status = "exact"
                exact += 1
            elif i in marked_pos:
                status = "marked"
                marked += 1
            else:
                status = "unmarked_diff"
                unmarked += 1
            tsv.append(f"{tid}\t{i}\t{s}\t{c}\t{status}")
    total = exact + marked + unmarked
    with open(os.path.join(here, "replay.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(tsv) + "\n")
    summary = {
        "folder": "schleswigholstein1939",
        "sources": SOURCES,
        "word_basis": "55-letter triangular transposition characters",
        "result": "reproduces" if unmarked == 0 else "fails",
        "units": {
            "exact": exact,
            "i/y": 0,
            "polyphony": 0,
            "marked": marked,
            "silent": 0,
            "dropped": 0,
            "unread": 0,
            "no-value": 0,
            "added": 0,
            "counted": total,
            "exact_pct": round(100.0 * exact / total, 2),
            "exact_iy_pct": round(100.0 * exact / total, 2),
            "exact_iy_polyphony_pct": round(100.0 * exact / total, 2),
            "unmarked_pct": round(100.0 * unmarked / total, 2),
        },
        "lines_without_reading": [],
        "reading_lines_without_transcription": [],
        "declared_polyphony": {},
        "values_read_per_sign": {},
        "most_values_on_one_sign": 1,
        "values_read_per_sign_3_times_or_more": {},
        "most_values_on_one_sign_3_times_or_more": 1,
        "folding": "uppercase A-Z, 4 marked transmission slips across 220 letters",
    }
    with open(os.path.join(here, "replay.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, indent=1)
        f.write("\n")
    print(f"Replay: exact={exact}, marked={marked}, unmarked={unmarked}/{total} ({summary['units']['unmarked_pct']}%) -> {summary['result']}")


if __name__ == "__main__":
    main()
