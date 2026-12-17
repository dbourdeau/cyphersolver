"""Replay the three full cases. Run directly to print the source positions of every slot."""
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.json", "transcription": "../../research/ww1ciphers_full_cases/cases.jsonl",
           "reading": "texts/*_reading.md (one label per estimated word, repairs marked, unresolved slots masked)"}
DIVIDED = False
POLYPHONY = {}


def text(path):
    return (HERE / path).read_text(encoding="utf-8").strip()


KEY = json.loads(text(SOURCES["key"]))


def cases():
    found = set()
    for row in map(json.loads, text(SOURCES["transcription"]).splitlines()):
        doc = str(row["cat_id"])
        if doc not in KEY["cases"]:
            continue
        body = "".join(row["ct"].split("\n", 1)[1].upper().split())
        spec = KEY["cases"][doc]
        if doc in found or sha256(body.encode("ascii")).hexdigest() != spec["sha256"]:
            raise ValueError(f"{doc}: duplicate or changed body")
        found.add(doc)
        yield doc, spec, body
    if found != set(KEY["cases"]):
        raise ValueError("Missing case")


def undo(source, ranks):
    """Cut columns in rank order. Longer columns occupy the left of the last row."""
    width = len(ranks)
    out = [None] * len(source)
    offset = 0
    for col in sorted(range(width), key=ranks.__getitem__):
        length = len(range(col, len(source), width))
        out[col::width] = source[offset:offset + length]
        offset += length
    return out


def route(n, ranks, passes, nulls):
    if sorted(ranks) != list(range(1, len(ranks) + 1)):
        raise ValueError("Invalid column ranks")
    outer = undo(list(range(n)), ranks)
    if passes == 1 and not nulls:
        return outer, []
    if passes == 2 and 0 < nulls < n:
        return undo(outer[:-nulls], ranks), outer[-nulls:]
    raise ValueError("Unexpected pass or null count")


def decode(doc, spec, body):
    ranks = KEY["ranks"][spec["order"]]
    idx, pad = route(len(body), ranks, spec["passes"], spec["nulls"])
    if sorted(idx + pad) != list(range(len(body))):
        raise ValueError(f"{doc}: incomplete permutation")
    literal = "".join(body[j] for j in idx)
    if literal != text(f"texts/{doc}_decryption.txt"):
        raise ValueError(f"{doc}: literal decryption mismatch")

    def forward(s):
        return "".join(s[j] for j in sorted(range(len(s)), key=lambda j: ranks[j % len(ranks)]))

    check = forward(literal)
    if pad:
        check = forward(check + "".join(body[j] for j in pad))
    if check != body:
        raise ValueError(f"{doc}: round trip failed")
    return idx, pad, literal


def positions(indices):
    return ",".join(str(j + 1) for j in indices)


def aligned():
    for doc, spec, body in cases():
        idx, pad, literal = decode(doc, spec, body)
        words = text(f"texts/{doc}_reading.md").split("## Reading\n", 1)[1].split()
        start = number = 0
        for part in spec["division"]:
            end = start + (part if isinstance(part, int) else 1)
            value = literal[start:end]
            source = positions(idx[start:end])
            if isinstance(part, str):
                if value != part or part not in ("X", "O"):
                    raise ValueError(f"{doc}: separator mismatch at {end}")
                label, word, masked = f"{doc}.sep{end}", "-", "-"
            else:
                number += 1
                label = f"{doc}.{number:02}"
                word = words[number - 1].strip(".,!?")
                if not re.fullmatch(r"(?:[A-Za-zü]|\[[A-Za-z]+\]|\[…\])+", word):
                    raise ValueError(f"{label}: invalid word or hole")
                masked = word.upper().replace("Ü", "UE")
                if "[…]" in masked:
                    prefix, suffix = masked.split("[…]")
                    if not value.startswith(prefix) or not value.endswith(suffix):
                        raise ValueError(f"{label}: partial word does not match")
                    masked = "[…]"
                else:
                    # Each repair replaces letters in place. Check every unmarked
                    # letter before passing brackets to the shared comparator.
                    pattern = re.sub(r"\[([A-Z]+)\]", lambda m: "." * len(m[1]), masked)
                    if not re.fullmatch(pattern, value):
                        raise ValueError(f"{label}: supplied letter must be marked")
            yield label, f"{start+1}-{end}", source, value, word, masked
            start = end
        if start != len(literal) or number != len(words):
            raise ValueError(f"{doc}: incomplete alignment")
        if pad:
            yield f"{doc}.nulls", "-", positions(pad), "".join(body[j] for j in pad), "-", "-"


def mechanical():
    for label, _, source, value, _, masked in aligned():
        if masked != "-":
            yield label, [[(source, value)]]


def reading():
    # Separate labels prevent a run of holes absorbing adjacent words.
    return {label: masked for label, _, _, _, _, masked in aligned() if masked != "-"}


if __name__ == "__main__":
    print("slot\tplain\tcase_positions\tliteral\treading\treplay")
    for row in aligned():
        print(*row, sep="\t")
