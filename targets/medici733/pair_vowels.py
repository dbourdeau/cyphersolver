"""Fit common versus separate vowel keys on the second members of pairs."""
import hashlib
import sys
from collections import Counter
from pathlib import Path
from mark_trial.run import (BOOK_SHA, MARKS, PERMS, VOWELS, fit, language,
                            matched_simulation, report)
from last_line import transcription
from pair_roles import STARTS, ENDS
from successor_bases import pairs


def main():
    book = Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(book).hexdigest() != BOOK_SHA:
        raise ValueError("Use the same Gutenberg edition as mark_trial/run.py")
    source = language(book.decode())
    rows = list(transcription())
    counts = {"r": Counter(), "v": Counter()}
    for face in counts:
        for _, a, b in pairs(rows, face):
            if a[6] not in STARTS:
                continue
            if b[6] != ENDS[int(a[6] != STARTS[0])] or b[7] not in MARKS:
                print("Excluded", b[2], b[6], b[7])
                continue
            counts[face][a[6], MARKS.index(b[7])] += 1
        print(face, [[counts[face][k, m] for m in range(5)] for k in STARTS])
    r, v = counts.values()
    report("recto to verso", source, r, v, None)
    report("verso to recto", source, v, r, None)
    orders = ["".join(VOWELS[i] for i in order) for order in PERMS]
    winners = []
    for face, data in counts.items():
        joint = fit(source, data, data, None)[0]
        winner = int(joint.argmax())
        winners.append(winner)
        unchanged = 0
        for entry, n in data.items():
            reduced = data.copy()
            reduced[entry] -= 1
            if not reduced[entry]:
                del reduced[entry]
            # When the last pair for a starter disappears, omit that starter.
            scores = fit(source, reduced, reduced, None)[0]
            if scores[winner] >= max(scores) - 1e-10:
                unchanged += n
        print(face, "still first including ties after one removal", unchanged, "/", sum(data.values()))
    for face in counts:
        other = Counter((a[6], MARKS.index(b[7])) for _, a, b in pairs(rows, face)
                        if a[6] not in STARTS and b[6] in ENDS and b[7] in MARKS)
        for minimum in (1, 2):
            sample = Counter({(k, m): n for (k, m), n in other.items()
                              if sum(other[k, i] for i in range(5)) >= minimum})
            scores = fit(source, sample, sample, None)[0]
            for winner in sorted(set(winners)):
                print(face, "other starters", minimum, "minimum", sum(sample.values()),
                      "marks, best", orders[scores.argmax()], orders[winner],
                      "rank", 1 + sum(scores > scores[winner] + 1e-10))
    matched_simulation(source, r, v, {(k, m) for k in STARTS for m in range(5)})


if __name__ == "__main__":
    main()
