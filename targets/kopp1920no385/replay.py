"""Rebuild both witness streams, the fitted projection, and all three strip transfers."""
import argparse
import csv
from functools import lru_cache
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIT = HERE / "evidence/frozen/fit"
INK = HERE / "evidence/frozen/ink"
TYPED = HERE / "evidence/frozen/typed"
READ = HERE / "evidence/frozen/reading"
OFFSET = 180
STRIP_LENGTH = 25
ANCHORS = ("OTXLAPINSKOGOX", "VOZMOJNOST", "SOVETSKOI", "VOPROIA", "KRESTIANSKIH")
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "evidence/anchors.tsv"}


def load(path):
    return path.read_text(encoding="utf-8").strip()


def rows(path):
    with path.open(encoding="utf-8") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def tsv(rows):
    dest = io.StringIO()
    csv.writer(dest, delimiter="\t", lineterminator="\n").writerows(rows)
    return dest.getvalue()


def slots(length, rank):
    return sorted(range(length), key=lambda i: (rank[i % len(rank)], i))


def project(cipher, rank):
    plain = ["?"] * len(cipher)
    for i, glyph in zip(slots(len(cipher), rank), cipher):
        plain[i] = glyph
    return "".join(plain)


def inject(tape, offset, strip):
    return tape[:offset] + strip + tape[offset:]


def normalize(groups, placement):
    short_groups = {"HIPM", "TAP?", "LIXN"}
    assert sum(group in short_groups for group in groups) == 3
    return "".join(
        inject(group, placement, "?") if group in short_groups else group for group in groups
    )


@lru_cache(maxsize=1)
def fitted():
    wire_groups = [r["literal"] for r in rows(TYPED / "groups.tsv") if r["kind"] == "alphabetic"]
    typed = "".join(wire_groups)
    assert typed == load(TYPED / "kopp395.txt") == load(HERE / "recovery/streams/395raw.txt")
    assert (len(wire_groups), len(typed), typed.count("?")) == (178, 889, 8)
    hand_groups = [r["literal"] for r in rows(INK / "groups.tsv")]
    hand = "".join(hand_groups)
    assert hand == load(INK / "385.txt") == "".join(load(INK / "cold.rows").split())
    assert (len(hand_groups), len(hand), hand.count("?")) == (132, 649, 5)
    for placement in (0, 2, 4):
        tape = normalize(wire_groups, placement)
        assert tape == load(HERE / f"recovery/streams/395pad{placement}.txt") and len(tape) == 892
    rank = [int(i) for i in load(FIT / "395.key").split(",")]
    assert sorted(rank) == list(range(31))
    assert rank == [int(i) for i in load(FIT / "395.pad0.key").split(",")]
    tape = normalize(wire_groups, 2)
    assert typed[174:189] == tape[175:190] == "WAXHMLAPAIRRPEO"
    assert typed.index("YMGSNEDAPI") + 10 == 633 and hand.endswith("YMGSNEDAPI")
    framed = inject(tape, OFFSET, "?" * STRIP_LENGTH)
    plain = project(framed, rank)
    assert plain == load(FIT / "395.projection.txt") == load(READ / "projection.frozen.txt")
    assert project(inject(normalize(wire_groups, 0), OFFSET, "?" * STRIP_LENGTH), rank) == load(
        FIT / "395.pad0.projection.txt")
    assert len(plain) == 917 and plain.count("?") == 36
    return typed, hand, tape, rank, framed, plain


def strips(hand):
    assert hand.count("WAXHM") == hand.count("LAPAI") == 1
    first = hand.index("WAXHM") + 5
    stop = hand.index("LAPAI")
    assert (first, stop) == (176, 201)
    unmasked = hand[first:stop]
    tentative = "".join(load(FIT / "strip-plan.md").split("transliteration\n", 1)[1].splitlines()[0].split())
    conservative = load(INK / "gap25-masked.txt")
    readings = {"tentative22": tentative, "conservative23": conservative, "unmasked25": unmasked}
    for count, strip in zip((22, 23, 25), readings.values()):
        assert len(strip) == STRIP_LENGTH and strip.count("?") == STRIP_LENGTH - count
        assert all(c == "?" or c == actual for c, actual in zip(strip, unmasked))
    assert [i for i, glyph in enumerate(tentative, 1) if glyph == "?"] == [4, 8, 21]
    assert [i for i, glyph in enumerate(conservative, 1) if glyph == "?"] == [4, 9]
    return readings


def trace(plain, transfer, positions, strip):
    ledger = [("strip", "cipher", "plain", "ink", "before", "after")]
    for i, (p, glyph) in enumerate(zip(positions, strip), 1):
        ledger.append((i, OFFSET + i, p + 1, glyph, plain[p-6:p+7], transfer[p-6:p+7]))
    return tsv(ledger)


def anchors(plain):
    return sorted((plain.index(literal), literal) for literal in ANCHORS)


def derived():
    typed, hand, tape, rank, framed, plain = fitted()
    key = {
        "status": "provisional",
        "width": 31,
        "modeled_length": len(framed),
        "typed_literal_slots": len(typed),
        "working_slots_before_gap": len(tape),
        "normalize_short_groups_after_letters": 2,
        "insert_after_working_slots": OFFSET,
        "inserted_masks": STRIP_LENGTH,
        "wire_block_for_each_plain_column_zero_based": rank,
    }
    outputs = {
        "ciphertext.txt": typed + "\n",
        "wires/hand-385.txt": hand + "\n",
        "decryption.txt": plain + "\n",
        "key.json": json.dumps(key, indent=2) + "\n",
        "evidence/anchors.tsv": tsv([("start", "end", "literal"),
                                     *((i + 1, i + len(word), word) for i, word in anchors(plain))]),
    }
    positions = slots(len(plain), rank)[OFFSET:OFFSET + STRIP_LENGTH]
    for mode, strip in strips(hand).items():
        transfer = project(inject(tape, OFFSET, strip), rank)
        assert sum(a != b for a, b in zip(plain, transfer)) == STRIP_LENGTH - strip.count("?")
        ledger = trace(plain, transfer, positions, strip)
        if mode == "tentative22":
            assert transfer == load(FIT / "395.visible.txt")
            assert ledger == (FIT / "strip-trace.tsv").read_text()
        elif mode == "unmasked25":
            assert transfer == load(FIT / "395.cold.txt")
            assert ledger == (FIT / "full-trace.tsv").read_text()
        outputs.update({
            f"evidence/transfer/{mode}-strip.txt": strip + "\n",
            f"evidence/transfer/{mode}-projection.txt": transfer + "\n",
            f"evidence/transfer/{mode}-trace.tsv": ledger,
        })
    return outputs


@lru_cache(maxsize=1)
def check():
    for name, expected in derived().items():
        assert (HERE / name).read_bytes() == expected.encode("utf-8"), name
    return fitted()


def mechanical():
    _, _, _, rank, _, plain = check()
    cipher_coords = {place: i for i, place in enumerate(slots(len(plain), rank), 1)}
    for start, literal in anchors(plain):
        yield str(start + 1), [[(f"framed:{cipher_coords[p]}", plain[p]) for p in range(start, start + len(literal))]]


def reading():
    return {str(start + 1): literal.replace("?", "#") for start, literal in anchors(check()[-1])}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--write-evidence", action="store_true")
    args = cli.parse_args()
    if args.write_evidence:
        for name, data in derived().items():
            (HERE / name).write_bytes(data.encode("utf-8"))
    typed, hand, tape, rank, framed, plain = check()
    print(f"Typed {len(typed)} slots, hand {len(hand)} slots, preferred typed frame {len(framed)} cells "
          f"at width {len(rank)}. Replayed three transfer variants and {len(anchors(plain))} projection anchors.")
