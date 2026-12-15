"""Compare the two reported durations without treating either as an exact date."""
from datetime import date, timedelta

from calendar_check import DAYS, MONTHS
from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def dates(first, last):
    for i in range((last-first).days + 1):
        yield first + timedelta(days=i)


# Dates use the recorded labels. No leap day or weekday enters this interval.
FIRST = date(1527, 1, 1)
LAST = date(1527, 3, 20)
DEPARTURES = list(dates(FIRST, date(1527, 2, 25)))
ARRIVALS = list(dates(FIRST + timedelta(days=1), LAST))


def bounds(arrival, october, fixed):
    # Albitez may have started later. Even his earliest possible start gives
    # a lower bound on the shortfall relative to the reported four months.
    earliest = date(1526, 10, october)
    four = earliest + timedelta(days=120) if fixed else date(1527, 2, october)
    for leave in DEPARTURES:
        if leave >= arrival:
            continue
        two = leave + timedelta(days=60) if fixed else leave.replace(month=leave.month+2)
        a = max(0, (four-leave).days)
        b = abs((arrival-two).days)
        yield max(a, b), leave, a, b


def score(mask, arrival):
    return min(distance(mask, normalize(f"en{d}de{m}".replace(" ", "")))
               for d in DAYS[arrival.day-1] for m in MONTHS[arrival.month-1])


def main():
    signs = [s for row in rows("decipherment.tsv") for s in row["reviewed_groups"].split()]
    masks = {}
    for face in ("179r", "179v"):
        train = [w for w in rows("word_alignment.tsv")
                 if w["status"] == "read" and all(w[k].startswith(face) for k in ("from", "to"))
                 and (int(w["last"]) < 37 or int(w["first"]) > 96)
                 and (int(w["last"]) < 343 or int(w["first"]) > 350)]
        masks[face] = pattern_at(signs, sign_evidence(signs, train), 60, 73)[0]
    print("masks", masks)
    scores = {d: tuple(score(m, d) for m in masks.values()) for d in ARRIVALS}
    print(len(DEPARTURES), "departures,", len(scores), "arrivals")
    for october in (26, 24):
        for fixed in (False, True):
            print("October", october, "30-day" if fixed else "calendar")
            costs = {d: min(bounds(d, october, fixed)) for d in ARRIVALS}
            for budget in range(4):
                feasible = [d for d, edits in scores.items() if max(edits) <= budget]
                if not feasible:
                    print(budget, "no dates")
                    continue
                best = min(costs[d][0] for d in feasible)
                for d in feasible:
                    if costs[d][0] == best:
                        print(budget, len(feasible), d, scores[d], best,
                              [(str(l), a, b) for c, l, a, b in bounds(d, october, fixed) if c == best])
            lowest = min(c[0] for c in costs.values())
            print("all dates", lowest, [str(d) for d in ARRIVALS if costs[d][0] == lowest])


if __name__ == "__main__":
    main()
