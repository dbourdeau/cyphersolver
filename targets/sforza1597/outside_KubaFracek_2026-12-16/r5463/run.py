"""Decode DECODE R5463 from the public transcription with a reviewed key.

The transcription, key and earlier decode belong to prabal-rje and are fetched at
a pinned commit. No image is needed here and none is stored in the repository.
"""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = ROOT / "data/processed/r5463_reading.tsv"
BASE = ("https://raw.githubusercontent.com/prabal-rje/branicki-1757/"
        "8adfb9ea0159dda5f4910bb3876f976a57e7a63f/sforza-1597/")
SOURCE = {
    "transcription/R5463_p_signs.txt":
        ("transcription_R5463_p_signs.txt", "d301b24c1fdc407ced796a45b15fa05525d345bd7b55451709ad41bafb0220db"),
    "r5463/second-read/key.tsv":
        ("r5463_second-read_key.tsv", "8c9c51561c7ec4fa81b433496e9310c9cb67a632afd5b77c608c18ba86d5753e"),
    "r5463/second-read/decryption.txt":
        ("r5463_second-read_decryption.txt", "3c4117ea3f42eb6cc0114ddfa1f257629850cbd11409fe616e204f6440241d8d"),
}
KEY_CHANGES = {"G094": "(con)", "G112": "(et)", "G047": "(et)"}
UNITS = re.compile(r"\(con\)|\(et\)|[a-z]")


def load(folder, fetch):
    data = {}
    for rel, (name, digest) in SOURCE.items():
        path = folder / name
        if not path.exists() and fetch:
            with urlopen(BASE + rel, timeout=30) as resp:
                content = resp.read()
            if sha256(content).hexdigest() != digest:
                raise ValueError(rel)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        content = path.read_bytes()
        if sha256(content).hexdigest() != digest:
            raise ValueError(rel)
        data[name.split("R5463_")[-1].split("second-read_")[-1]] = content.decode("utf8")
    return data


def parse_signs(text):
    """Map row number to the first sign label of every cell."""
    rows = {}
    for line in text.splitlines():
        if re.match(r"L\d\d ", line):
            label, *cells = line.split()
            rows[int(label[1:])] = [re.search(r"G\d{3}", c).group() for c in cells]
    return rows


def parse_public(text):
    return {int(m[1]): m[2] for m in re.finditer(r"^R5463 P L(\d\d) \| (\S+)$", text, re.M)}


def read_corrections(path=HERE / "corrections.tsv"):
    with path.open(encoding="utf8", newline="") as handle:
        return {(int(r["line"]), int(r["token"])): r for r in csv.DictReader(handle, delimiter="\t")}


def read_edition(path=HERE / "edition.txt"):
    return {int(s[:2]): s[3:] for s in path.read_text(encoding="utf8").splitlines()}


def decode(rows, key, corrections):
    """Return one record per token; a correction must match the letter it replaces."""
    revised = {**key, **KEY_CHANGES}
    records, used = [], set()
    for line, signs in sorted(rows.items()):
        for token, sign in enumerate(signs, 1):
            value, basis = revised.get(sign, "?"), "key"
            if sign in KEY_CHANGES:
                basis = "key change"
            fix = corrections.get((line, token))
            if fix:
                if fix["public"] != value:
                    raise ValueError(f"L{line:02}.{token}: {value} is not {fix['public']}")
                value, basis = fix["ours"], fix["basis"]
                used.add((line, token))
            records.append(dict(line=line, token=token, sign=sign,
                                public_key=key.get(sign, "?"), ours=value, basis=basis))
    if used != set(corrections):
        raise ValueError("Correction outside the transcription")
    return records


def summary(records, public):
    live = [r for r in records if r["ours"]]
    shown = {(n, j): c for n, s in public.items() for j, c in enumerate(s, 1)}
    compare = Counter()
    for r in live:
        c = shown[r["line"], r["token"]]
        compare["no letter" if c in "·…" else "same" if c == r["ours"] else "different"] += 1
    return dict(tokens=len(records), read=len(live), values=sorted({r["ours"] for r in live}),
                con=sum(r["ours"] == "(con)" for r in live),
                et=[f"{r['line']:02}.{r['token']}" for r in live if r["ours"] == "(et)"],
                basis=dict(Counter(r["basis"] for r in records)), against_public=dict(compare))


def table(records):
    buf = StringIO()
    # The sign labels and the public key stay with their author.
    writer = csv.DictWriter(buf, ["line", "token", "ours", "basis"], delimiter="\t",
                            lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    writer.writerows(records)
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, default=ROOT / "scratch/e26")
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = load(args.folder, args.fetch)
    key = {r["sign"]: r["letter"] for r in csv.DictReader(StringIO(data["key.tsv"]), delimiter="\t")}
    rows, public = parse_signs(data["p_signs.txt"]), parse_public(data["decryption.txt"])
    if [len(rows[n]) for n in rows] != [len(public[n]) for n in rows]:
        raise ValueError("Rows of the transcription and the public decode differ")
    records = decode(rows, key, read_corrections())
    for line, words in read_edition().items():
        ours = [r["ours"] for r in records if r["line"] == line and r["ours"]]
        if UNITS.findall(words) != ours:
            raise ValueError(f"Edition L{line:02} departs from the decode: {''.join(ours)}")
        print(f"{line:02} {''.join(ours)}")
    result = summary(records, public)
    for name, value in result.items():
        print(f"{name}: {value}")
    print("distinct values:", len(result["values"]))
    text = table(records)
    if args.write:
        OUT.write_text(text, encoding="utf8", newline="\n")
    elif OUT.read_text(encoding="utf8") != text:
        raise ValueError("Saved table differs")


if __name__ == "__main__":
    main()
