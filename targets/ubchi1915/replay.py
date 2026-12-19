"""Read the existing cases by ID. Run directly to print the complete word alignment."""
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "route.json", "transcription": "../../research/ww1ciphers_full_cases/cases.jsonl",
           "reading": "texts/*_reading.md (one label per estimated word, conjectures masked)"}
DIVIDED = False
POLYPHONY = {}


def text(path):
    return (HERE / path).read_text(encoding="utf-8").strip()


ROUTE = json.loads(text(SOURCES["key"]))


def cases():
    found = set()
    for row in map(json.loads, text(SOURCES["transcription"]).splitlines()):
        doc = str(row["cat_id"])
        if doc not in ROUTE["cases"]:
            continue
        groups = row["ct"].split("\n", 1)[1].upper().split()
        body = "".join(groups)
        spec = ROUTE["cases"][doc]
        if doc in found or sha256(body.encode("ascii")).hexdigest() != spec["sha256"]:
            raise ValueError(f"{doc}: duplicate or changed input")
        found.add(doc)
        yield doc, spec, body, groups
    if found != set(ROUTE["cases"]):
        raise ValueError("Missing case")


def route(n, width, grid):
    return [j for c in range(width) for j in range(c, grid, width)] + list(range(grid, n))


def decode(doc, spec, body):
    idx = route(len(body), ROUTE["columns"], spec["grid_slots"])
    if sorted(idx) != list(range(len(body))):
        raise ValueError(f"{doc}: incomplete permutation")
    literal = "".join(body[j] for j in idx)
    if literal != text(f"texts/{doc}_decryption.txt"):
        raise ValueError(f"{doc}: decryption differs from source")
    if doc == "3138":
        full = "".join(body[c::ROUTE["columns"]] for c in range(ROUTE["columns"]))
        if full != text("texts/3138_original_layout.txt"):
            raise ValueError("3138: original layout mismatch")
    return idx, literal


def aligned():
    for doc, spec, body, groups in cases():
        idx, literal = decode(doc, spec, body)
        coords = [f"{g}.{k}" for g, group in enumerate(groups, 1) for k in range(1, len(group) + 1)]
        prose = text(f"texts/{doc}_reading.md").split("## Reading\n", 1)[1].split("## Notes")[0]
        words = prose.strip().split()
        start = number = 0
        for part in spec["division"]:
            end = start + (1 if part == "X" else part)
            value = literal[start:end]
            source = idx[start:end]
            changes = []
            if part == "X":
                if value != "X":
                    raise ValueError(f"{doc}: expected separator at {end}")
                label, word, masked = f"{doc}.X{end}", "-", "-"
            else:
                number += 1
                label = f"{doc}.{number:02}"
                word = words[number - 1].strip(".,!?")
                if not re.fullmatch(r"\[…\]|\[\?[a-zA-Z]+\]|[a-zA-Zü]+", word):
                    raise ValueError(f"{label}: unrecognized word or hole")
                masked = "[…]" if word.startswith("[") else word.upper().replace("Ü", "UE")
                if word != "[…]":
                    proposed = word.strip("[]?").upper().replace("Ü", "UE")
                    for k, (a, b) in enumerate(zip(value, proposed, strict=True)):
                        if a != b:
                            changes.append(f"{start+k+1}/{source[k]+1}/{coords[source[k]]} {a}→{b}")
            positions = ",".join(str(j + 1) for j in source)
            yield label, f"{start+1}-{end}", positions, value, word, masked, ", ".join(changes) or "-"
            start = end
        if start != len(body) or number != len(words):
            raise ValueError(f"{doc}: incomplete alignment")


def mechanical():
    # A separate label prevents a run of adjacent holes consuming the same letters.
    for label, _, positions, value, _, masked, _ in aligned():
        if masked != "-":
            yield label, [[(positions, value)]]


def reading():
    return {label: masked for label, _, _, _, _, masked, _ in aligned() if masked != "-"}


if __name__ == "__main__":
    print("slot\tplain\tcase_positions\tliteral\treading\tstrict\tchanges (plain/case/group.offset)")
    for row in aligned():
        print(*row, sep="\t")
