#!/usr/bin/env python3
"""Mechanical replay of the Christian Pentz 1636 cipher key (catalogue #2543)."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "code":
            continue
        if len(parts) >= 2 and parts[3] != "unused":
            key[parts[0]] = parts[1]
    return key


def decrypt_line(content: str, key: dict[str, str]):
    out = []
    stats = {"total": 0, "letters": 0, "nulls": 0, "unmapped": 0}
    parts = re.split(r"(\{[^}]*\})", content)
    for part in parts:
        if not part:
            continue
        if part.startswith("{") and part.endswith("}"):
            out.append(" " + part + " ")
            continue
        for tok in part.split():
            if tok == ".":
                continue
            clean = tok.rstrip("?")
            if not clean.isdigit():
                continue
            stats["total"] += 1
            val = key.get(clean)
            if val == "NULL":
                stats["nulls"] += 1
                out.append(" ")
            elif val is not None:
                stats["letters"] += 1
                out.append(val)
            else:
                stats["unmapped"] += 1
                out.append(f" [{clean}] ")
    text = re.sub(r"\s+", " ", "".join(out)).strip()
    return text, stats


def main():
    in_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "transcription.txt"
    key = load_key(HERE / "key.tsv")
    totals = {"total": 0, "letters": 0, "nulls": 0, "unmapped": 0}
    for line in in_path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or ":" not in s:
            continue
        lid, rest = s.split(":", 1)
        dec, st = decrypt_line(rest, key)
        for k in totals:
            totals[k] += st[k]
        print(f"{lid}\t{dec}")
    mapped = totals["letters"] + totals["nulls"]
    print(
        f"# Summary: {mapped}/{totals['total']} tokens mapped ({100*mapped/totals['total']:.2f}%): "
        f"{totals['letters']} letters, {totals['nulls']} switch/null markers, "
        f"{totals['unmapped']} unmapped nomenclator codes",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
