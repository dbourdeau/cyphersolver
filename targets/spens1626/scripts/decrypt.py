#!/usr/bin/env python3
"""Mechanical replay of the Sir James Spens 1626 Latin cipher key (Riksarkivet R0002227)."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent


def load_key(path: pathlib.Path):
    letters, nom = {}, {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split("\t")
        if parts[0] == "code":
            continue
        if parts[2] == "letter":
            letters[parts[0]] = parts[1]
        else:
            nom[parts[0]] = parts[1]
    return letters, nom


def decrypt_file(path: pathlib.Path, letters: dict, nom: dict):
    tot2 = hit2 = tot3 = hit3 = 0
    out_lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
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
                clean = tok.rstrip("?")
                base, *suf = clean.split("^")
                if not base.isdigit():
                    continue
                val = int(base)
                if 16 <= val <= 87:
                    tot2 += 1
                    ch = letters.get(base)
                    if ch is not None:
                        hit2 += 1
                        out.append(ch)
                    else:
                        out.append(f"[{tok}]")
                else:
                    tot3 += 1
                    w = nom.get(base)
                    if w is not None:
                        hit3 += 1
                        suffix = ("-" + suf[0]) if suf else ""
                        out.append(f" [{w}{suffix}] ")
                    else:
                        out.append(f" [{tok}] ")
        line_out = re.sub(r"\s+", " ", "".join(out)).strip()
        out_lines.append(f"{lid}\t{line_out}")
    return out_lines, (hit2, tot2, hit3, tot3)


def main():
    letters, nom = load_key(HERE / "key.tsv")
    in_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "transcription_059.txt"
    lines, (h2, t2, h3, t3) = decrypt_file(in_path, letters, nom)
    for l in lines:
        print(l)
    print(
        f"# {in_path.name}: 2-digit letters {h2}/{t2} ({100*h2/max(t2,1):.2f}%), "
        f"3-digit nomenclators mapped {h3}/{t3} ({100*h3/max(t3,1):.2f}%), "
        f"overall {h2+h3}/{t2+t3} ({100*(h2+h3)/max(t2+t3,1):.2f}%)",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
