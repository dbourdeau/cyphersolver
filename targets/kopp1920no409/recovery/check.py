"""Independently rescore saved rows and verify their inverse wire patterns."""
from array import array
from collections import Counter
import csv
from contextlib import redirect_stdout
from hashlib import sha256
from pathlib import Path
import sys
from io import StringIO
import json
from random import Random

HERE = Path(__file__).resolve().parent


def read_trials(path):
    with path.open(encoding="ascii", newline="") as handle:
        return sorted(csv.reader(handle, delimiter="\t"))


def read_model(path):
    model = path.read_bytes()
    assert sha256(model).hexdigest() == (HERE / "model-hash.txt").read_text().split()[0]
    weights = array("f")
    weights.frombytes(model)
    if sys.byteorder != "little":
        weights.byteswap()
    assert len(weights) == 27 ** 4
    return weights


def objective(projection, weights):
    state = 27 ** 3 - 1
    total = 0.0
    for glyph in projection:
        index = state * 27 + (26 if glyph == "?" else ord(glyph) - ord("A"))
        total += weights[index]
        state = index % 27 ** 3
    return total / len(projection)


def verify(weights, regenerated=None):
    raw = (HERE.parent / "ciphertext.txt").read_text(encoding="ascii").strip()
    scores = {}
    common = {}
    for stem, widths, trial_count in (("e", range(11, 36), 2), ("f", (23,), 40)):
        records = read_trials(HERE / (stem + ".tsv"))
        assert sorted((int(r[2]), int(r[1])) for r in records) == [
            (w, trial) for w in widths for trial in range(trial_count)]
        if regenerated is not None:
            assert records == read_trials(regenerated / (stem + ".tsv")), stem
        scores[stem] = []
        for label, trial, width, saved, key, projection in records:
            width, trial = int(width), int(trial)
            order = list(map(int, key.split(",")))
            assert label == "6893ink" and sorted(order) == list(range(width))
            cipher = "".join(projection[order.index(rank)::width] for rank in range(width))
            assert len(cipher) == len(raw) == 284
            assert Counter(cipher) == Counter(raw)
            assert [i for i, c in enumerate(cipher) if c == "?"] == [i for i, c in enumerate(raw) if c == "?"]
            if trial == 0:
                assert cipher == raw
            calculated = objective(projection, weights)
            assert abs(calculated - float(saved)) < 6e-6
            scores[stem].append((calculated, width, trial))
            if width == 23 and trial in (0, 1):
                common[stem, trial] = (key, projection, cipher)
        observed = max(row for row in scores[stem] if row[2] == 0)
        other = max(row for row in scores[stem] if row[2] != 0)
        selected_null = max(row for row in scores[stem] if row[1] == 23 and row[2] != 0)
        print(f"{stem}: {len(records)} rows; top original {observed[0]:.9f} w{observed[1]}; "
              f"highest shuffle {other[0]:.9f} w{other[1]}; w23 maximum {selected_null[0]:.9f}")
        assert observed[1] == 23
    assert all(common["e", trial] == common["f", trial] for trial in (0, 1))
    expected = (HERE.parent / "decryption.txt").read_text(encoding="ascii").strip()
    assert common["f", 0][1] == expected
    alternate = max(row for row in scores["e"] if row[1] != 23 and row[2] == 0)
    print(f"Best other observed width {alternate[1]} at {alternate[0]:.9f}. "
          "The selected real and trial-1 shuffle rows are shared.")
    # Scores of visual alternatives under the same column order, without refitting.
    rank = list(map(int, common["f", 0][0].split(",")))
    order = sorted(range(len(raw)), key=lambda i: (rank[i % len(rank)], i))
    plain_index = {i: p for i, p in enumerate(order)}
    for replacement in ("NMR", "UMR", "NMZ", "NUR", "NNR"):
        variant = list(expected)
        for position, letter in zip((6, 184, 246), replacement):
            variant[plain_index[position - 1]] = letter
        print(f"Fixed order, proposed ink {replacement}: {objective(''.join(variant), weights):.9f}")



def longest_exact(a, b):
    # For a length n, stop when no visible substring occurs in both strings.
    length = 1
    while True:
        snippets = {a[i:i + length] for i in range(len(a) - length + 1)
                    if "?" not in a[i:i + length]}
        if not any(b[j:j + length] in snippets for j in range(len(b) - length + 1)):
            return length - 1
        length += 1


def context_control(weights):
    sys.path.insert(0, str(HERE.parent))
    from replay import ranked_projection

    target = HERE.parent
    proof = target / "evidence/cold-proof"
    old = (target / "decryption.txt").read_text().strip()
    cold = (proof / "6893-cold.txt").read_text().strip()
    reviewed = (proof / "6893-reviewed.txt").read_text().strip()
    rank = json.loads((target / "key.json").read_text())["wire_block_for_each_plain_column_zero_based"]
    context = json.loads((target / "evidence/context-7295.json").read_text())
    new = ranked_projection(reviewed, rank)[0]
    other = context["projection"]
    data = [
        ("409 stored", old), ("409 reviewed", new), ("409 cold", ranked_projection(cold, rank)[0]),
        ("7295 stored", other), ("7295 key on 409", ranked_projection(reviewed, context["rank"])[0]),
        ("409 key on 7295", ranked_projection(context["wire"], rank)[0]),
    ]
    report = StringIO()
    with redirect_stdout(report):
        for name, plain in data:
            print(f"{name}\t{len(plain)}\t{objective(plain, weights):.6f}")
        print("Original 409 recorded fit score and maximum selected-width null")
        archived = read_trials(HERE / "f.tsv")
        real, = [row for row in archived if row[1] == "0"]
        print(real[3], max(float(r[3]) for r in archived if r[1] != "0"))
        result = longest_exact(new, other)
        random = Random(68937295)
        original = list(other)
        visible = [i for i, ch in enumerate(original) if ch != "?"]
        draw = [original[i] for i in visible]
        controls = Counter()
        for _ in range(999):
            random.shuffle(draw)
            for i, ch in zip(visible, draw):
                original[i] = ch
            controls[longest_exact(new, "".join(original))] += 1
        print("Longest shared literal", result, "control histogram", sorted(controls.items()))
        print("Control at least as long", sum(n for length, n in controls.items() if length >= result), "/", 999)
    assert report.getvalue() == (proof / "controls.stdout").read_text()
    print(report.getvalue(), end="")




if __name__ == "__main__":
    table = read_model(Path(sys.argv[1]))
    verify(table)
    context_control(table)
