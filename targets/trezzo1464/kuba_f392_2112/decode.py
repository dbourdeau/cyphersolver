"""Deterministic sign-by-sign replay of BnF italien 1590, f. 392 (c392_v2.txt)
using key_cremona_1464.tsv (Cremona Albertoni 97 f. 101v + sibling key_full_v1.json).
No language model, no regesto input, zero heuristics.

Run from anywhere:
    python targets/trezzo1464/kuba_f392_2112/decode.py
"""
import collections
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
CIPHER = HERE / "c392_v2.txt"
KEY = HERE / "key_cremona_1464.tsv"
OUT = HERE / "decryption.txt"


def load_key(path):
    table = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        parts = raw.split("\t")
        if parts[0] == "sign":
            continue
        sign, value, source = parts[0].strip(), parts[1].strip(), parts[2].strip()
        table[sign] = (value, source)
    return table


def main():
    table = load_key(KEY)
    counts = collections.Counter()
    out_lines = [
        "# Unedited deterministic output of kuba_f392_2112/decode.py",
        "# Input: c392_v2.txt (8 image-verified corrections over ../c392.txt)",
        "# Key:   key_cremona_1464.tsv (Cremona Albertoni 97 f. 101v + ../key_full_v1.json)",
        "# Note:  No word division, no language model, no regesto input.",
        "#        Tokens marked <...> are unresolved; [SUA/MS] = la Maesta sua, [SV] = la S.V.",
        "",
    ]

    for raw in CIPHER.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        head, body = s.split(" ", 1)
        toks = body.split()
        rendered = []
        for tok in toks:
            base = tok.rstrip("?")
            if base == "[blot]":
                rendered.append("[blot]")
                counts["unresolved"] += 1
                continue
            if base not in table:
                rendered.append(f"<{tok}>")
                counts["missing"] += 1
                continue
            val, src = table[base]
            counts[src] += 1
            if src == "unresolved":
                rendered.append(f"<{tok}>")
            elif val == "la Maesta sua":
                rendered.append("[SUA/MS]")
            elif val == "la S.V.":
                rendered.append("[SV]")
            else:
                rendered.append(val)
        out_lines.append(f"{head} {' '.join(rendered)}")

    total = sum(counts.values())
    resolved_tok = total - counts["unresolved"] - counts["missing"]
    out_lines.append("")
    out_lines.append(
        f"# Summary: {total} tokens | table-mapped: {resolved_tok} ({100*resolved_tok/total:.1f}%)"
        f" [incl. lumped kv1 shapes p/q/o~/o-/pz; NOT % prose read]"
        f" | both={counts['both']}, cremona={counts['cremona']}, kv1={counts['kv1']},"
        f" resolved={counts['resolved']}, tentative={counts['tentative']},"
        f" unresolved={counts['unresolved']}, missing={counts['missing']}"
    )
    text = "\n".join(out_lines) + "\n"
    OUT.write_text(text, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(text, end="")
    return 0 if counts["missing"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
