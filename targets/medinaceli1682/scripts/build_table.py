#!/usr/bin/env python3
"""Build frozen table_medinaceli_1682.tsv from alignments_train.tsv."""

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ALIGN_PATH = BASE / "data" / "alignments_train.tsv"
TABLE_PATH = BASE / "data" / "table_medinaceli_1682.tsv"

NULL_VALUES = {"null", "NULL", ""}
SKIP_SIGNS = {".", ",", "[clipped]", "[gutter]", "[left-edge]", "[?]"}


def classify_value(val: str) -> str:
    if val in ("?", ""):
        return "unresolved"
    if val == "null":
        return "null"
    clean = val.replace(".", "").strip()
    if len(clean) == 1 and clean.isalpha():
        return "letter"
    if len(clean) <= 3 and clean.isalpha() and clean.islower():
        # Distinguish short words vs syllables: common Spanish 2-3 letter words can be syllable or word
        if clean in {"y", "a", "o", "e"}:
            return "letter"
        return "syllable"
    return "word"


def sort_key(sign: str):
    m = re.match(r"^(\d+)(.*)$", sign)
    if m:
        return (0, int(m.group(1)), m.group(2))
    return (1, 0, sign)


def main():
    sign_vals = defaultdict(Counter)
    sign_dispatches = defaultdict(lambda: defaultdict(set))
    sign_total_slots = Counter()
    sign_unresolved = Counter()
    sign_notes = defaultdict(list)

    with ALIGN_PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            sign = row["sign"].strip()
            val = row["plaintext"].strip()
            disp = row["dispatch"].strip()
            note = row.get("notes", "").strip()
            if not sign or sign in SKIP_SIGNS or sign.startswith("<del:"):
                continue
            sign_total_slots[sign] += 1
            if val == "?" or val == "":
                sign_unresolved[sign] += 1
            else:
                sign_vals[sign][val] += 1
                sign_dispatches[sign][val].add(disp)
            if note:
                sign_notes[sign].append(f"{disp}:{row['page_line']}:{note}")

    rows = []
    stats = Counter()
    collisions = []

    for sign in sorted(sign_total_slots.keys(), key=sort_key):
        val_counts = sign_vals[sign]
        total = sign_total_slots[sign]
        unres = sign_unresolved[sign]

        if not val_counts:
            value = "?"
            cls = "unresolved"
            d_cnt = 0
            t_cnt = 0
            status = "unresolved"
            notes = f"slots={total}; unresolved_slots={unres}"
        else:
            most_common = val_counts.most_common()
            top_val, top_cnt = most_common[0]
            # Check for genuine conflicts (ignore minor orthographic variants if noted, else flag)
            if len(most_common) > 1:
                others = ", ".join(f"{v}x{c}" for v, c in most_common[1:])
                # If runner-up is >= half of top or top_cnt == 1, mark unresolved unless clearly dominant
                if top_cnt == most_common[1][1]:
                    value = "?"
                    cls = "unresolved"
                    d_cnt = 0
                    t_cnt = 0
                    status = "unresolved"
                    notes = f"CONFLICT: {top_val}x{top_cnt}, {others}; slots={total}"
                    collisions.append((sign, notes))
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
                    notes = f"slots={total}; other_readings={others}"
                    collisions.append((sign, f"dominant={value}x{top_cnt}; {others}"))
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
                notes = f"slots={total}; dispatches={'+'.join(sorted(sign_dispatches[sign][value]))}"
                if unres:
                    notes += f"; unresolved_slots={unres}"

        if sign_notes[sign]:
            notes += "; " + " | ".join(sign_notes[sign][:2])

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

    with TABLE_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "sign",
                "value",
                "class",
                "dispatch_count",
                "token_count",
                "status",
                "notes",
            ],
            delimiter="\t",
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} signs to {TABLE_PATH}")
    print(
        f"  recurring={stats['recurring']}, single_dispatch_multi={stats['single_dispatch_multi']}, "
        f"single={stats['single']}, unresolved={stats['unresolved']}, null_signs={stats['null_signs']}"
    )
    if collisions:
        print(f"  Collisions/variants ({len(collisions)}):")
        for s, n in collisions:
            print(f"    {s}: {n}")


if __name__ == "__main__":
    main()
