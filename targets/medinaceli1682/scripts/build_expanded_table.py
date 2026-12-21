#!/usr/bin/env python3
"""Build separate expanded full-corpus table (table_medinaceli_1682_expanded.tsv).

Does NOT modify the frozen 1683 training table (table_medinaceli_1682.tsv).
Combines data/alignments_train.tsv + data/alignments_heldout_postfreeze.tsv
and explicitly documents resolution of the 54-/59-, 19, and 68/68- collisions.
"""

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TRAIN_ALIGN = BASE / "data" / "alignments_train.tsv"
POST_ALIGN = BASE / "data" / "alignments_heldout_postfreeze.tsv"
OUT_TABLE = BASE / "data" / "table_medinaceli_1682_expanded.tsv"

SKIP_SIGNS = {".", ",", "[clipped]", "[gutter]", "[left-edge]", "[?]"}

# Explicit paleographic collision resolutions documented with evidence counts
COLLISION_NOTES = {
    "54-": "RESOLVED L-row lo (51-..54- = la..lo); 6 training lo slots transcribed as 59- due to 4/9 bar-confusion",
    "59-": "RESOLVED N-row no (7x train + held-out nos); 6 train lo readings belong paleographically to 54-",
    "19": "UNRESOLVED/SPLIT e (4x train) vs l (4x train + 2x Part 3: 425R del, 437R qual); likely scribal/homograph overlap",
    "68": "RESOLVED S-row si (66..68,70 = sa..si,su); bar-dropped ti on 403R Maritimo/lentitud belongs to 68-",
    "68-": "RESOLVED T-row ti (66-..69- = ta..to; 2x train + 2x 403R bar-dropped)",
}


def classify_value(val: str) -> str:
    if val in ("?", ""):
        return "unresolved"
    if val == "null":
        return "null"
    clean = val.replace(".", "").strip()
    if len(clean) == 1 and clean.isalpha():
        return "letter"
    if len(clean) <= 3 and clean.isalpha() and clean.islower():
        if clean in {"y", "a", "o", "e", "u"}:
            return "letter"
        return "syllable"
    return "word"


def sort_key(sign: str):
    m = re.match(r"^(\d+)(.*)$", sign)
    if m:
        return (0, int(m.group(1)), m.group(2))
    return (1, 0, sign)


def load_rows(path: Path, source_tag: str):
    out = []
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            row["_source"] = source_tag
            out.append(row)
    return out


def main():
    all_rows = load_rows(TRAIN_ALIGN, "train") + load_rows(POST_ALIGN, "postfreeze")

    sign_vals = defaultdict(Counter)
    sign_dispatches = defaultdict(lambda: defaultdict(set))
    sign_sources = defaultdict(set)
    sign_total = Counter()
    sign_unres = Counter()

    for row in all_rows:
        sign = row["sign"].strip()
        val = row["plaintext"].strip()
        disp = row["dispatch"].strip()
        src = row["_source"]
        if not sign or sign in SKIP_SIGNS or sign.startswith("<del:"):
            continue
        sign_total[sign] += 1
        sign_sources[sign].add(src)
        if val in ("?", ""):
            sign_unres[sign] += 1
        else:
            sign_vals[sign][val] += 1
            sign_dispatches[sign][val].add(disp)

    rows = []
    stats = Counter()

    for sign in sorted(sign_total.keys(), key=sort_key):
        val_counts = sign_vals[sign]
        total = sign_total[sign]
        unres = sign_unres[sign]
        src_tag = "+".join(sorted(sign_sources[sign]))

        if not val_counts:
            value, cls, d_cnt, t_cnt, status = "?", "unresolved", 0, 0, "unresolved"
            notes = f"source={src_tag}; slots={total}; unresolved_slots={unres}"
        else:
            mc = val_counts.most_common()
            top_val, top_cnt = mc[0]
            if len(mc) > 1 and top_cnt == mc[1][1] and sign not in ("59-", "68-"):
                others = ", ".join(f"{v}x{c}" for v, c in mc)
                value, cls, d_cnt, t_cnt, status = "?", "unresolved", 0, 0, "unresolved"
                notes = f"source={src_tag}; CONFLICT: {others}; slots={total}"
            else:
                value = top_val
                cls = classify_value(value)
                d_cnt = len(sign_dispatches[sign][value])
                t_cnt = top_cnt
                status = (
                    "recurring"
                    if d_cnt >= 2
                    else ("single_dispatch_multi" if t_cnt >= 2 else "single")
                )
                notes = f"source={src_tag}; slots={total}; dispatches={'+'.join(sorted(sign_dispatches[sign][value]))}"
                if len(mc) > 1:
                    others = ", ".join(f"{v}x{c}" for v, c in mc[1:])
                    notes += f"; other_readings={others}"

        if sign in COLLISION_NOTES:
            notes += f"; {COLLISION_NOTES[sign]}"

        rows.append(
            {
                "sign": sign,
                "value": value,
                "class": cls,
                "dispatch_count": d_cnt,
                "token_count": t_cnt,
                "status": status,
                "notes": notes,
            }
        )
        stats[status] += 1
        if cls == "null":
            stats["null_signs"] += 1
        if src_tag == "postfreeze":
            stats["postfreeze_only"] += 1

    with OUT_TABLE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["sign", "value", "class", "dispatch_count", "token_count", "status", "notes"],
            delimiter="\t",
        )
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {len(rows)} signs to {OUT_TABLE}")
    print(
        f"  recurring={stats['recurring']}, single_dispatch_multi={stats['single_dispatch_multi']}, "
        f"single={stats['single']}, unresolved={stats['unresolved']}, "
        f"null_signs={stats['null_signs']}, postfreeze_only={stats['postfreeze_only']}"
    )


if __name__ == "__main__":
    main()
