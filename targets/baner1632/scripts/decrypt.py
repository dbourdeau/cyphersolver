#!/usr/bin/env python3
"""Mechanical replay of Field Marshal Johan Banér's 16 July 1632 German cipher (R0000623_00219R)."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    key = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or s.startswith("code\t"):
            continue
        parts = s.split("\t")
        key[parts[0]] = parts[1]
    return key


def main():
    key = load_key(HERE / "key.tsv")
    in_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "transcription.txt"
    tot = mapped = damaged = unmapped = 0
    for raw in in_path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or ":" not in s:
            continue
        lid, rest = s.split(":", 1)
        out = []
        for part in re.split(r"(\{[^}]*\})", rest):
            if not part:
                continue
            if part.startswith("{") and part.endswith("}"):
                out.append(" " + part + " ")
                continue
            for tok in part.split():
                tot += 1
                if "?" in tok:
                    damaged += 1
                    out.append(f"[{tok}]")
                elif tok in key:
                    mapped += 1
                    out.append(key[tok])
                else:
                    unmapped += 1
                    out.append(f" [{tok}] ")
        print(f"{lid}\t{re.sub(r'\\s+', ' ', ''.join(out)).strip()}")
    print(
        f"# Summary: {mapped}/{tot} tokens mapped ({100*mapped/max(tot,1):.2f}%): "
        f"{mapped} letter tokens, {unmapped} nomenclator tokens, {damaged} physically obscured/blotted",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
