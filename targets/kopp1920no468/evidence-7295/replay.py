"""Replay both Warsaw stocks, the conditional alignment, and all archived fit rows."""
from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
DOCUMENT = "dispatch-7295"
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "evidence/adapter-spans.tsv"}


def read_rows(name):
    with (EVIDENCE / name).open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def ranks(key, length):
    return sorted(range(length), key=lambda cell: (key[cell % len(key)], cell))


def project(wire, key):
    plaintext = [""] * len(wire)
    for glyph, pos in zip(wire, ranks(key, len(wire))):
        plaintext[pos] = glyph
    return "".join(plaintext)


def invert(plaintext, key):
    return "".join(plaintext[pos] for pos in ranks(key, len(plaintext)))


def combine(a, b, mask_conflicts):
    return "".join(y if x == "?" else "?" if mask_conflicts and y not in (x, "?") else x
                   for x, y in zip(a, b))


@lru_cache(maxsize=1)
def load():
    spec = json.loads((HERE / "key.json").read_text())
    key = spec["column_readout_rank_for_each_plaintext_column_zero_based"]
    assert len(key) == spec["width"] == 27 and sorted(key) == list(range(27))
    hand, typed = [(EVIDENCE / f"p{p}-rows.txt").read_text().split() for p in (13, 11)]
    assert len(hand) == len(typed) == 42 and set(map(len, hand)) == {5}
    assert [i+1 for i, group in enumerate(typed) if len(group) != 5] == [12, 22]
    assert typed[11] == "URLY" and typed[21] == "EOOTTI"
    a, b = "".join(hand), "".join(typed)
    assert a.count("?") == 10 and b.count("?") == 1
    typed[11], typed[21] = "URL?Y", "EOTTI"
    c = "".join(typed)
    wire = {
        "agree": combine(a, c, True),
        "raw": a,
        "type": b,
        "merge": combine(a, c, False),
        "tr": c,
        "both": "".join(x if x == y else "?" for x, y in zip(a, c)),
    }
    assert all(len(value) == spec["positions"] == 210 for value in wire.values())
    assert wire["agree"].count("?") == 21 and wire["both"].count("?") == 33
    assert wire["agree"] == (HERE / "ciphertext.txt").read_text().strip()
    plain = {name: project(text, key) for name, text in wire.items()}
    assert all(invert(plain[name], key) == text for name, text in wire.items())
    assert plain["agree"] == (HERE / "decryption.txt").read_text().strip()
    assert dict(line.split() for line in (EVIDENCE / "river.log").read_text().splitlines()) == {
        name: text for name, text in plain.items() if name != "both"
    }

    order = ranks(key, 210)
    evidence_positions = read_rows("cells.tsv")
    assert len(evidence_positions) == 210
    inverse = {plain_pos: wire_pos for wire_pos, plain_pos in enumerate(order)}
    for pos, row in enumerate(evidence_positions):
        assert int(row["plain_pos"]) == pos + 1
        assert int(row["cipher_pos"]) == inverse[pos] + 1
        assert all(row[name] == text[pos] for name, text in plain.items())
    for row in read_rows("spans.tsv"):
        lo, hi = int(row["first"]) - 1, int(row["last"])
        assert all(row[name] == text[lo:hi] for name, text in plain.items())
    spans = read_rows("adapter-spans.tsv")
    previous = 0
    for span in spans:
        lo, hi = int(span["start"]), int(span["end"])
        assert lo == previous + 1
        if span["class"] == "exact":
            assert plain["both"][lo-1:hi] == span["reading"]
        else:
            assert span["class"] == "withheld" and not span["reading"]
        previous = hi
    assert previous == 210
    return key, wire, plain, inverse, spans


def reading():
    _, _, _, _, spans = load()
    return {DOCUMENT: " ".join(s["reading"] or "#" * (int(s["end"]) - int(s["start"]) + 1)
                              for s in spans)}


def mechanical():
    _, _, plain, inverse, spans = load()
    body = plain["agree"]
    return [(DOCUMENT, [
        [(inverse[pos] + 1, None if body[pos] == "?" else body[pos])
         for pos in range(int(s["start"]) - 1, int(s["end"]))]
        for s in spans
    ])]


def score_archive(stem, inputs):
    jobs = [line.split() for line in (EVIDENCE / f"{stem}.jobs").read_text().splitlines()]
    want = {
        (name, width, trial)
        for name, low, high, controls, *_ in jobs
        for width in range(int(low), int(high) + 1)
        for trial in range(int(controls) + 1)
    }
    seen = {}
    with (EVIDENCE / f"{stem}.tsv").open(newline="") as stream:
        for name, trial_text, width_text, score, perm, output in csv.reader(stream, delimiter="\t"):
            width, trial = int(width_text), int(trial_text)
            perm = list(map(int, perm.split(",")))
            assert sorted(perm) == list(range(width))
            wire = invert(output, perm)
            expected = inputs[name]
            assert Counter(wire) == Counter(expected)
            assert [i for i, c in enumerate(wire) if c == "?"] == [i for i, c in enumerate(expected) if c == "?"]
            assert trial != 0 or wire == expected
            assert (name, width, trial) not in seen
            seen[name, width, trial] = float(score), perm, output
    assert set(seen) == want
    return seen


def checks_after_freeze(key, baseline):
    folder = EVIDENCE / "cold"
    later = {}
    for variant in ("cold", "reviewed"):
        body = []
        for page in (13, 11):
            groups = (folder / f"p{page}.rows.txt").read_text().split()
            if variant == "reviewed":
                tape = (folder / f"p{page}-reviewed.txt").read_text().strip()
                pos = 0
                for i, group in enumerate(groups):
                    groups[i] = tape[pos:pos + len(group)]
                    pos += len(group)
                assert pos == len(tape)
            if page == 11:
                assert groups[11] == "URLY" and groups[21] == "EOOTTI"
                later[variant, "type"] = "".join(groups)
                groups[11], groups[21] = "URL?Y", "EOTTI"
            body.append("".join(groups))
        a, b = body
        later[variant, "hand"] = a
        later[variant, "tr"] = b
        later[variant, "agree"] = combine(a, b, True)

    with (folder / "fixed-order.tsv").open(newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert len(rows) == len(later)
    for row in rows:
        wire = later[row["reading"], row["stream"]]
        projection = project(wire, key)
        assert len(wire) == 210 and invert(projection, key) == wire
        assert int(row["masks"]) == wire.count("?")
        assert int(row["equal_visible_in_fit"]) == sum(x == y != "?" for x, y in zip(projection, baseline))
        assert projection == row["projection"]
    print("Eight cold and image-reviewed alternatives preserve their fixed-order projections.")



def main():
    key, wire, plain, _, _ = load()
    checks_after_freeze(key, plain["agree"])
    inputs = {
        "7295type": wire["type"],
        "7295joint": combine(wire["raw"], wire["type"], False),
        "7295mask": combine(wire["raw"], wire["type"], True),
        "7295tr": wire["tr"], "7295merge": wire["merge"], "7295agree": wire["agree"],
    }
    joint = score_archive("joint", inputs)
    align = score_archive("align", inputs)
    river = score_archive("river", inputs)
    assert joint["7295joint", 27, 0][1] != key
    assert align["7295agree", 27, 0] == river["7295agree", 27, 0] == (0.792177, key, plain["agree"])
    max_null = max(row[0] for (name, width, trial), row in river.items() if trial)
    assert max_null == 0.585265 and river["7295agree", 27, 23][0] == max_null
    print("210 positions, width 27. Both literal stocks and four conditional streams round-trip.")
    print("Strict agreement: 177 shared letters. Conditional agreement: 189 letters, 21 masks.")
    print("Position map and all recorded reading spans reproduced.")
    print(f"Archived trials: {len(joint)} unnormalized, {len(align)} aligned, {len(river)} fixed-width.")
    print(f"Rechecked fit: 0.792177 vs {max_null:.6f} maximum of 39 retrospective shuffles.")


if __name__ == "__main__":
    main()
