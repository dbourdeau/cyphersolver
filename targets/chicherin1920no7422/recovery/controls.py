"""Rescore and reverse the archived rows and the 841 fixed-order gap placements."""
import argparse
from array import array
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from refit import framing
from replay import INK, column_map, project, table, text, verified


def score(projection, weights):
    rolling = 27**3 - 1
    total = 0.0
    for letter in projection:
        rolling = 27 * rolling + (26 if letter == "?" else ord(letter) - ord("A"))
        total += weights[rolling]
        rolling %= 27**3
    return total / len(projection)


def check_trials(folder, job, streams, weights):
    settings = {}
    for line in text(f"{folder}/{job}.jobs").splitlines():
        label, low, high, controls, _, _, *gap = line.split()
        low, high, controls = map(int, (low, high, controls))
        for width in range(low, high + 1):
            for trial in range(controls + 1):
                settings[(label, trial, width)] = int(gap[0]) if gap else 0
    seen, historical, shuffled = set(), [], []
    for name, trial, width, saved_score, order, plain, *gap_offset in table(f"{folder}/{job}.tsv", headed=False):
        triad = (name, int(trial), int(width))
        assert triad not in seen
        seen.add(triad)
        gap = settings[triad]
        raw = streams[name]
        rank = [int(v) for v in order.split(",")]
        assert len(rank) == int(width) and len(plain) == len(raw) + gap
        wire = "".join(plain[i] for i in column_map(len(plain), rank))
        if gap:
            offset, = map(int, gap_offset)
            assert 0 <= offset <= len(raw) and offset % 5 == 0 and wire[offset:offset+gap] == "?" * gap
            wire = wire[:offset] + wire[offset+gap:]
        else:
            assert not gap_offset
        assert Counter(wire) == Counter(raw)
        assert [i for i, letter in enumerate(wire) if letter == "?"] == [i for i, letter in enumerate(raw) if letter == "?"]
        value = score(plain, weights)
        assert abs(value - float(saved_score)) < 6e-6, (job, triad, saved_score, value)
        if trial == "0":
            assert wire == raw
            historical.append((value, name, int(width), order, plain, *gap_offset))
        else:
            shuffled.append(value)
    assert seen == set(settings)
    winner, null = max(historical), max(shuffled)
    print(f"{job}: {len(seen)} rows rescored and reversed. Best historical {winner[0]:.8f} [{winner[1]}, width {winner[2]}]; max shuffle {null:.8f}.")
    return winner, null


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    args = parser.parse_args()
    f32 = args.model.read_bytes()
    assert sha256(f32).hexdigest() == text("recovery/model-hash.txt").split()[0]
    weights = array("f")
    weights.frombytes(f32)
    if sys.byteorder != "little":
        weights.byteswap()
    assert len(weights) == 27**4
    _, _, projection = verified()
    groups = [row["group"] for row in table(f"{INK}/6887-ledger.tsv")]
    streams = {f"6887try{i}": framing(groups, i) for i in range(6)}
    streams["6887final"] = text("ciphertext.txt")
    raw = streams["6887try4"]
    earlier = "evidence/records/early-trials"
    earlier_streams = {p.stem: p.read_text(encoding="ascii").strip()
                       for p in (HERE.parent / earlier / "streams").glob("*.txt")}
    for job in ("next6886", "follow2", "edited"):
        check_trials(earlier, job, earlier_streams, weights)
    screen, _ = check_trials("recovery", "v3-6887", streams, weights)
    winner, best_control = check_trials("recovery", "6887v", streams, weights)
    key = json.loads(text("key.json"))
    rank = key["wire_block_for_each_plain_column_zero_based"]
    assert screen == winner and winner[1:] == ("6887try4", 28, text("evidence/6887.key"), projection, "655")
    assert f"{winner[0]:.8f}" == "0.87905762" and f"{best_control:.8f}" == "-0.17926763"

    offsets = []
    for offset in range(len(raw) + 1):
        plain = project(raw[:offset] + "?" * key["gap_placeholders"] + raw[offset:], rank)
        offsets.append((score(plain, weights), offset, plain))
    offsets.sort(reverse=True)
    expected = table("recovery/6887-offsets.tsv", headed=False)
    assert [[str(offset), f"{value:.8f}", plain] for value, offset, plain in offsets] == expected
    top = offsets[:5]
    stable = sum(len(set(cells)) == 1 for cells in zip(*(row[2] for row in top)))
    assert stable == 838 and [row[1] for row in top] == [656, 657, 655, 658, 654]
    print(f"841 archived offsets match. Fixed-rank maximum {top[0][1]}: {top[0][0]:.8f}; {stable}/846 cells common to the top five.")


if __name__ == "__main__":
    main()
