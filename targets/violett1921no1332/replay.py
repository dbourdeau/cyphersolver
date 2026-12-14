"""Apply and invert the saved ragged order and check the archived refits."""

import argparse
from collections import Counter
import csv
from functools import lru_cache
from io import StringIO
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
VARIANTS = ("first_fit", "rechecked_fit", "cold", "conservative")
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "evidence/blind-spans.tsv"}


def rows(name):
    with (EVIDENCE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def stream(name):
    return "".join((HERE / name).read_text(encoding="utf-8").split())


def wire_to_plain(length, order):
    return [i for col in sorted(range(len(order)), key=order.__getitem__)
            for i in range(col, length, len(order))]


def decipher(wire, order):
    output = [""] * len(wire)
    for dest, glyph in zip(wire_to_plain(len(wire), order), wire):
        output[dest] = glyph
    return "".join(output)


def invert(plain, order):
    return "".join(plain[i] for i in wire_to_plain(len(plain), order))


@lru_cache(maxsize=1)
def verified():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    order = key["wire_block_for_each_plain_column_zero_based"]
    assert key["width"] == len(order) == 24 and sorted(order) == list(range(24))
    groups = rows("source-groups.tsv")
    assert len(groups) == 102
    for number, group in enumerate(groups):
        assert int(group["start"]) == 5 * number + 1 and int(group["end"]) == 5 * number + 5
        assert all(len(group[name]) == 5 for name in VARIANTS)
        assert (group["part"], group["page"]) == (("7", "14") if number < 59 else ("6", "139"))
    wire = {name: "".join(g[name] for g in groups) for name in VARIANTS}
    assert [wire[name].count("?") for name in VARIANTS] == [37, 19, 29, 71]
    assert wire["rechecked_fit"] == stream("ciphertext.txt")
    plain = {name: decipher(value, order) for name, value in wire.items()}
    assert all(invert(plain[name], order) == wire[name] for name in VARIANTS)
    assert plain["rechecked_fit"] == stream("decryption.txt")

    first, revised, cold, conservative = (plain[name] for name in VARIANTS)
    assert Counter((a == "?", b == "?") for a, b in zip(first, revised) if a != b) == {
        (True, False): 21, (False, True): 3
    }
    assert sum(a != b for a, b in zip(cold, revised)) == 87
    assert sum(a != b for a, b in zip(conservative, revised)) == 53
    assert first[:14] == "KOPIIRXLE?INUX" and revised[:14] == "KOPIIRXLENINUX"
    assert cold[:14] == "KOPIIAXLENINUX" and conservative[:14] == revised[:14]
    assert all(text.endswith("MIHALQSKII") for text in plain.values())

    spans = rows("blind-spans.tsv")
    last = 0
    for span in spans:
        a, b = int(span["first"]), int(span["last"])
        assert a == last + 1 and first[a-1:b] == span["literal"]
        if span["class"] == "exact":
            assert revised[a-1:b] == span["literal"]
        last = b
    assert last == 510
    for probe in rows("reading-probes.tsv"):
        a, b = int(probe["start"]), int(probe["end"])
        for name, text in (("initial", first), ("rechecked", revised)):
            observed = text[a-1:b]
            assert observed == probe[name]
            assert sum(x == y for x, y in zip(observed, probe["proposed"])) == int(probe[f"{name}_exact"])
            assert observed.count("?") == int(probe[f"{name}_masks"])
    return order, groups, spans, wire, plain


def mechanical():
    order, _, spans, _, plain = verified()
    wire_positions = sorted(range(510), key=wire_to_plain(510, order).__getitem__)
    text = plain["rechecked_fit"]
    return [("6820", [[(wire_positions[i] + 1, None if text[i] == "?" else text[i])
                        for i in range(int(s["first"]) - 1, int(s["last"]))] for s in spans])]


def reading():
    _, _, spans, _, _ = verified()
    return {"6820": " ".join(s["literal"] if s["class"] == "exact" else "#" * len(s["literal"]) for s in spans)}


def refit_log(stem, wire):
    job = (EVIDENCE / f"{stem}.jobs").read_text(encoding="utf-8").split()
    label, low, high, controls, steps, restarts = job
    low, high, controls = map(int, (low, high, controls))
    with (EVIDENCE / f"{stem}.tsv").open(encoding="utf-8", newline="") as handle:
        records = list(csv.reader(handle, delimiter="\t"))
    seen = {}
    baseline = {i for i, glyph in enumerate(wire) if glyph == "?"}
    counts = Counter(wire)
    for name, trial, width, score, key, projection in records:
        assert name == label
        width, trial = int(width), int(trial)
        order = list(map(int, key.split(",")))
        assert len(order) == width and sorted(order) == list(range(width))
        reconstructed = invert(projection, order)
        assert Counter(reconstructed) == counts
        assert {i for i, glyph in enumerate(reconstructed) if glyph == "?"} == baseline
        assert trial != 0 or reconstructed == wire
        assert (width, trial) not in seen
        seen[width, trial] = float(score), order, projection
    assert set(seen) == {(w, n) for w in range(low, high + 1) for n in range(controls + 1)}
    return seen


def audit():
    order, groups, _, wire, plain = verified()
    width_screen = refit_log("more", wire["first_fit"])
    real_screen = {w: result[0] for (w, n), result in width_screen.items() if n == 0}
    assert max(real_screen, key=real_screen.__getitem__) == 24
    assert real_screen[24] == 0.328926
    assert max((score, width) for width, score in real_screen.items() if width != 24) == (0.0882064, 32)
    print("Width screen 10–34: best observed width 24 (0.328926), best other width 32 (0.0882064).")
    for stem, name, n, expected in (
        ("fixed", "first_fit", 19, (0.371582, 0.0161022)),
        ("long", "rechecked_fit", 9, (0.384524, -0.0544871)),
    ):
        refits = refit_log(stem, wire[name])
        score, selected_order, selected_plain = refits[24, 0]
        assert selected_order == order and selected_plain == plain[name]
        controls = [refits[24, trial][0] for trial in range(1, n + 1)]
        assert (score, max(controls)) == expected and all(value < score for value in controls)
        print(f"{name}: {score}, {n} matched shuffles, maximum {max(controls)}, zero exceedances.")
    print("All four 510-cell inputs round-trip exactly. Masks: 37, 19, 29, 71.")
    print("Rechecked versus initial: 21 mask resolutions and three new masks.")
    print("Independent and conservative variants differ at 87 and 53 positions, respectively, from the rechecked fit.")

    mapping = StringIO()
    writer = csv.writer(mapping, delimiter="\t", lineterminator="\n")
    writer.writerow(("projection_cell", "source_cell", "part", "page", "row", "group", "pitch", *VARIANTS))
    position = sorted(range(510), key=wire_to_plain(510, order).__getitem__)
    for i, offset in enumerate(position):
        group = groups[offset // 5]
        writer.writerow((i + 1, offset + 1, group["part"], group["page"], group["row"], group["group"],
                         offset % 5 + 1, *(plain[name][i] for name in VARIANTS)))
    return mapping.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="regenerate the text-only position map")
    options = parser.parse_args()
    content = audit().encode("utf-8")
    output = EVIDENCE / "projection-map.tsv"
    if options.write:
        output.write_bytes(content)
    else:
        assert output.read_bytes() == content
