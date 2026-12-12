"""List every repaired letter of the 5771 reading with what the sheet gives and the nearest groups for the letter needed.

    python3 targets/calles1916/faults.py      -> faults.json, and the table printed

The repairs are those marked in reading.md and checked letter by letter by replay.py. For a faulty group the table
gives the groups that carry the needed letter, those one digit away from the typed group, and the typed group with its
two digits swapped when that carries the letter. Line and group count only the two-digit groups of each typed line of
transcription.txt, from 1. These neighbours show that each fault is a plausible typing or transmission slip; they do
not verify the repairs, which were chosen by sense after the Spanish was seen.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay  # noqa: E402


def homophones(ch):
    return [f"{s:02d}" for s in range(100) if replay.value(f"{s:02d}") == ch]


def one_digit(g):
    return {g[:1] + d for d in "0123456789" if d != g[1]} | {d + g[1:] for d in "0123456789" if d != g[0]}


def where():
    """Sign index in the whole telegram -> (typed line, group on that line)."""
    out, n = [], 0
    for line_no, (_, toks) in enumerate(replay.lines(), 1):
        k = 0
        for kind, _ in toks:
            if kind == "sign":
                k += 1
                out.append((line_no, k))
                n += 1
    return out


def main():
    words, holes, faults = replay.measure()
    pos = where()
    flat = [s for run in replay.runs() for s in run]
    index = {}
    base = 0
    for i, run in enumerate(replay.runs(), 1):        # each faulty group, by its index in the whole telegram
        for w, _, _, f in replay.walk(run, replay.reading()[f"{replay.DOC}.{i}"]):
            for x in f:
                if x["kind"] == "faulty group":
                    index[(w, base + x["at"])] = x
        base += len(run)
    rows = []
    for (w, j), x in sorted(index.items(), key=lambda kv: kv[0][1]):
        hs = homophones(x["needs"])
        swap = x["sheet"][::-1]
        rows.append({"word": w, "typed_line": pos[j][0], "group_on_line": pos[j][1], "sheet": x["sheet"],
                     "decodes": x["decodes"], "needs": x["needs"], "groups_for_needed_letter": hs,
                     "one_digit_away": sorted(set(hs) & one_digit(x["sheet"])),
                     "digits_swapped": swap if swap in hs else None})
    supplied = [{"word": x["word"], "needs": x["needs"]} for x in faults if x["kind"] == "letter supplied"]
    out = {"cipher_words": words, "holes": holes, "groups": len(flat), "faulty_groups": len(rows),
           "faulty_groups_with_a_one_digit_or_swapped_neighbour": sum(1 for r in rows if r["one_digit_away"] or r["digits_swapped"]),
           "letters_supplied": supplied, "faults": rows}
    (HERE / "faults.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print(f"{r['word']:<20} line {r['typed_line']:>2} group {r['group_on_line']:>2}: {r['sheet']} -> {r['decodes']}, "
              f"needs {r['needs']} {r['groups_for_needed_letter']}; one digit away {r['one_digit_away']}; swapped {r['digits_swapped']}")
    for s in supplied:
        print(f"{s['word']:<20} letter supplied: {s['needs']}")


if __name__ == "__main__":
    main()
