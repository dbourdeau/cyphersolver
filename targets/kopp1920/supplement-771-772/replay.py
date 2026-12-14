"""Replay the two fitted column orders and check the archived controls."""
from argparse import ArgumentParser
from array import array
from collections import defaultdict
from csv import DictReader
from hashlib import sha256
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
THRESHOLD = 0.35
CONTROL_DRAWS = 999
MODEL_SHA256 = "652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(DictReader(stream, delimiter="\t"))


def tape(name):
    value = "".join((DATA / name).read_text(encoding="ascii").split()).upper()
    assert set(value) <= set("ABCDEFGHIJKLMNOPQRSTUVWXYZ?"), name
    return value


def marks(records, field):
    return "".join(row[field] for row in records).replace("-", "?")


def read_rank(number):
    rank = tuple(map(int, (DATA / f"{number}.key").read_text().split(",")))
    assert sorted(rank) == list(range(len(rank)))
    return rank


def project(cipher, rank):
    width = len(rank)
    full_rows, extra_cells = divmod(len(cipher), width)
    order = sorted(range(width), key=rank.__getitem__)
    columns = [""] * width
    start = 0
    for col in order:
        height = full_rows + (col < extra_cells)
        columns[col] = cipher[start:start + height]
        start += height
    clear = "".join(
        col[row]
        for row in range(full_rows + bool(extra_cells))
        for col in columns
        if row < len(col)
    )
    assert "".join(clear[col::width] for col in order) == cipher
    return clear


def verify_hashes():
    for entry in (HERE / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        checksum, name = entry.split("  ", 1)
        assert sha256((HERE / name).read_bytes()).hexdigest() == checksum, name


def verify_771():
    rank = read_rank(771)
    assert len(rank) == 27
    raw_5304, raw_5288 = tape("771-5304-literal.txt"), tape("771-5288-literal.txt")
    assert len(raw_5304) == 887 and len(raw_5288) == 884
    group_count = [(5304, raw_5304, 178), (5288, raw_5288, 179)]
    for docket, raw, count in group_count:
        groups = rows(f"771-{docket}-groups.tsv")
        assert len(groups) == count and marks(groups, "ink") == raw
    ledger = rows("771-reading-ledger.tsv")
    all_tapes = {"literal-5304": raw_5304, "literal-5288": raw_5288}
    fields = [
        ("5304_priority", "5304-priority"),
        ("5288_priority", "5288-priority"),
        ("agreement", "agreement"),
        ("5288_blind", "5288_blind-only"),
        ("5288_reviewed", "5288_reviewed-only"),
    ]
    for kind, name in [("head", "771-cells.tsv"), ("internal", "771-cells-alternate.tsv")]:
        trace = rows(name)
        for docket, raw in [(5304, raw_5304), (5288, raw_5288)]:
            for cell in trace:
                offset = cell[f"{docket}_tape_position"]
                if offset:
                    assert cell[f"{docket}_blind"] == raw[int(offset) - 1]
        cells = [row for row in trace if row["grid889"]]
        assert [int(row["grid889"]) for row in cells] == list(range(1, 890))
        assert marks(cells[590:596], "5304_blind") == "USTAPN"
        assert marks(cells[590:596], "5288_blind") == "UATAPM"
        for field, label in fields:
            uncut = marks(cells, field)
            all_tapes[f"{label}-889-{kind}"] = uncut
            for index in range(590, 596):
                all_tapes[f"{label}-888-{kind}-drop{index - 589}"] = uncut[:index] + uncut[index + 1:]
        if kind == "head":
            selected = [row for row in cells if row["grid889"] != "596"]
    assert len(all_tapes) == 72
    assert marks(selected, "5304_priority") == tape("771-cipher.txt")
    for field, record, filename, visible in [
        ("5304_priority", "5304_priority_projection", "771-decryption.txt", None),
        ("5304_blind", "5304_blind_only_projection", "771-5304-projection.txt", None),
        ("5288_blind", "5288_blind_only_projection", "771-5288-projection.txt", 860),
        ("agreement", "rechecked_agreement_projection", "771-agreement-projection.txt", 647),
    ]:
        clear = project(marks(selected, field), rank)
        assert clear == marks(ledger, record) == tape(filename), field
        for row in ledger:
            assert clear[int(row["start"]) - 1:int(row["end"])] == row[record]
        if visible is not None:
            assert len(clear) - clear.count("?") == visible
        print(f"771 {field}: {len(clear)} cells, {clear.count('?')} masked")

    controls = rows("771-controls.tsv") + rows("771-second-controls.tsv")
    assert set(all_tapes) == {row["tape"] for row in controls}
    for row in controls:
        clear = project(all_tapes[row["tape"]], rank)
        assert clear == row["projection"], row["tape"]
        assert float(row["score"]) < THRESHOLD
    return controls


def verify_772():
    rank = read_rank(772)
    assert len(rank) == 24
    primary, secondary = tape("772-cipher.txt"), tape("772-5289-literal.txt")
    assert len(primary) == 264 and len(secondary) == 219
    groups = rows("772-groups.tsv")
    assert marks(groups, "primary_ink") == primary and marks(groups, "copy_ink") == secondary

    # These are 1-based within-group correspondences for the three width disputes.
    disputed = {
        "90.4.4": {1: 1, 4: 3, 5: 4},
        "90.4.6": {5: 6},
        "90.5.3": {2: 1, 3: 2},
    }
    second_frame = []
    provenance = []
    for row in groups:
        first, second = row["primary_ink"], row["copy_ink"]
        paired = disputed.get(row["primary_pos"], {})
        if first and len(first) == len(second):
            paired = {i: i for i in range(1, len(first) + 1)}
        for i, letter in enumerate(first, 1):
            target = paired.get(i)
            second_letter = second[target - 1] if target else "?"
            second_frame.append(second_letter)
            provenance.append((
                f"{row['primary_pos']}.{i}", letter,
                f"{row['copy_pos']}.{target}" if target else "", second_letter,
            ))
    cells = rows("772-cells.tsv")
    fields = ("primary_group_cell", "primary_ink", "secondary_group_cell", "secondary_ink")
    assert provenance == [tuple(row[key] for key in fields) for row in cells]
    second_frame = "".join(second_frame)
    assert len(second_frame) == 264 and second_frame.count("?") == 60
    assert second_frame[200:235] == "?" * 35
    assert second_frame[250:] == "?" * 14 and secondary.endswith("?NIBD")

    cases = {
        "6817-primary": primary,
        "6817-secondary": secondary,
        "6817-secondary-264": second_frame,
        "6817-conservative": tape("772-consensus.txt"),
        "6817-prior-copy": tape("772-prior-copy.txt"),
        "6817-prior-fill": tape("772-prior-fill.txt"),
        "6817-prior-mask": tape("772-prior-mask.txt"),
    }
    outputs = {row["tape"]: row["projection"] for row in rows("772-projections.tsv")}
    assert {name: project(cipher, rank) for name, cipher in cases.items()} == outputs
    assert outputs["6817-primary"] == tape("772-decryption.txt")
    assert outputs["6817-secondary-264"] == tape("772-5289-projection.txt")
    for row in rows("772-reading-ledger.tsv"):
        start, _, end = row["plain_slots"].partition("–")
        start, end = int(start), int(end or start)
        assert outputs["6817-primary"][start - 1:end] == row["primary_letters"]
        assert outputs["6817-secondary-264"][start - 1:end] == row["secondary_letters"]
    print("772 first reception: 264 cells, 9 masked")
    print("772 aligned 5289 alone: 264 cells, 60 masked")
    return cases, outputs


def verify_shuffle_table(summary_name, score_name, group, max_order, max_letters, count_order, count_letters):
    draws = defaultdict(list)
    for row in rows(score_name):
        draws[row[group]].append(row)
    for summary in rows(summary_name):
        records = draws[summary[group]]
        assert [int(r["trial"]) for r in records] == list(range(1, CONTROL_DRAWS + 1))
        observed = float(summary["score"])
        assert observed < THRESHOLD
        for shuffle, maximum, count in [
            ("order_shuffle", max_order, count_order),
            ("letter_shuffle", max_letters, count_letters),
        ]:
            sample = [float(r[shuffle]) for r in records]
            assert max(sample) == float(summary[maximum])
            assert sum(value >= observed for value in sample) == int(summary[count])


def verify_controls():
    verify_shuffle_table(
        "771-control-families.tsv", "771-shuffle-maxima.tsv", "family",
        "rank_max", "letter_max", "rank_ge", "letters_ge",
    )
    verify_shuffle_table(
        "772-controls.tsv", "772-shuffle-scores.tsv", "tape",
        "max_order", "max_letters", "null_orders_ge", "null_letters_ge",
    )
    for name, expected in [("771-prior-orders.tsv", 2244), ("772-prior-orders.tsv", 306),
                           ("772-transfer-771.tsv", 8)]:
        scores = rows(name)
        assert len(scores) == expected and max(float(row["score"]) for row in scores) < THRESHOLD
    for number, name, inputs in [
        (771, "771-refit.tsv", ("7712", "7713")),
        (772, "772-refit.tsv", ("7720", "7721")),
    ]:
        for label in inputs:
            records = [r for r in rows(name) if r["input"] == label and r["trial"] == "0"]
            best = max(records, key=lambda r: float(r["score"]))
            assert tuple(map(int, best["rank"].split(","))) == read_rank(number)
    generic = [r for r in rows("772-generic-refit.tsv") if r["trial"] == "0"]
    assert all(tuple(map(int, r["rank"].split(","))) != read_rank(772) for r in generic)
    print("Recorded control and refit tables checked. Both candidates miss +0.35.")


def language_score(clear, weights):
    state = 27**3 - 1
    total = 0.0
    for letter in clear:
        state = state * 27 + (26 if letter == "?" else ord(letter) - ord("A"))
        total += weights[state]
        state %= 27**3
    return total / len(clear)


def verify_model(path, controls_771, cases_772, outputs_772):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == MODEL_SHA256
    weights = array("f")
    weights.frombytes(raw)
    if sys.byteorder == "big":
        weights.byteswap()
    assert len(weights) == 27**4
    for row in controls_771:
        assert abs(language_score(row["projection"], weights) - float(row["score"])) < 6e-10

    rank = read_rank(772)
    by_tape = defaultdict(list)
    for row in rows("772-shuffle-scores.tsv"):
        by_tape[row["tape"]].append(row)
    for row in rows("772-controls.tsv"):
        name = row["tape"]
        cipher = cases_772[name]
        observed = language_score(outputs_772[name], weights)
        assert f"{observed:.9f}" == row["score"]
        rng = random.Random("772-verify-2026-12-13:" + name)
        positions = [i for i, c in enumerate(cipher) if c != "?"]
        visible = [cipher[i] for i in positions]
        for trial in by_tape[name]:
            reordered = project(cipher, rng.sample(rank, len(rank)))
            shuffled = list(cipher)
            for index, letter in zip(positions, rng.sample(visible, len(visible))):
                shuffled[index] = letter
            relettered = project("".join(shuffled), rank)
            assert f"{language_score(reordered, weights):.9f}" == trial["order_shuffle"]
            assert f"{language_score(relettered, weights):.9f}" == trial["letter_shuffle"]
    print("Baseline 771 observed scores and 772 observed and shuffled scores regenerated.")


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, help="original optional baseline language weights")
    args = parser.parse_args()
    verify_hashes()
    controls_771 = verify_771()
    cases_772, outputs_772 = verify_772()
    verify_controls()
    if args.model:
        verify_model(args.model, controls_771, cases_772, outputs_772)


if __name__ == "__main__":
    main()
