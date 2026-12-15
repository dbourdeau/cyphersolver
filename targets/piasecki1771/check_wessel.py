"""Recount the four additions from both grids and verify the masked replay."""
import csv
import sys
from collections import Counter

sys.dont_write_bytecode = True
import replay as r

sys.path.insert(0, str(r.HERE.parents[1] / "research/reading_audit"))
import v10_relabel as audit
import _replay as checker


def count():
    key = r._load_key()
    first, edited = r._load_grid(True), r._load_grid()
    masked, spans, mech = r.reading(), dict(r.spans()), dict(r.mechanical())
    gaps = r.gap_table()
    with (r.HERE / "wessel_changes.tsv").open(encoding="utf-8") as f:
        changes = {x["cell"]: (x["blind"], x["collated"]) for x in csv.DictReader(f, delimiter="\t")}
    for n, sizes in r.ADDED.items():
        lines = []
        total = Counter()
        for p in range(1, len(sizes) + 1):
            page = f"{n}_p{p}"
            lines.append(f"## {page}")
            start = {pos: cell for _, pos, cell in r.project(first[page], key)}
            cells = list(r.project(edited[page], key))
            text = {pid: [] for pid in r.CHRON_ORDER}
            letters, positions, stable, excluded = [], [], {}, set()
            for i, (pid, pos, cell) in enumerate(cells):
                if cell != start[pos]:
                    assert changes.pop(f"{page}_{pos}") == (start[pos], cell)
                if cell in ("_", "[del]"):
                    continue
                text[pid].append(cell)
                if not r._fold_len(r.polish(cell)):
                    excluded.add(i)
                stable[i] = "?" not in start[pos] and r.spelling(cell) == r.spelling(start[pos])
                letters.append(r.spelling(cell))
                positions.extend([i] * len(letters[-1]))
            lines.extend(f"[Pass {pid}] {''.join(seq)}" for pid, seq in text.items())
            actual = "".join(letters)
            at = 0
            tally = Counter()
            blocked = set()
            for token, src in r.entries(page, spans[page], gaps):
                assert src and actual.startswith(src, at), (page, at, token, src, actual[at:at+24])
                ids = set(positions[at:at+len(src)])
                at += len(src)
                if token.startswith("["):
                    blocked.update(ids)
                    if token.startswith("[…"):
                        tally["runs"] += 1
                        tally["run_chars"] += len(src)
                    tally["holes"] += int(token[3:-1]) if token.startswith("[… ") else 1
                else:
                    assert len(ids) == max(ids) - min(ids) + 1
                    tally["edited"] += 1
                    tally["frozen"] += all(stable[i] for i in ids)
            assert at == len(actual) and excluded <= blocked
            _, words, units, _ = checker.compare(page, mech[page], masked[page], {}, False)
            assert not (words["silent"] or words["dropped"] or units["silent"] or units["dropped"])
            assert units["unread"] == len(blocked - excluded), (page, units, len(blocked))
            assert units["exact"] + units["unread"] == sum(map(len, mech[page]))
            tally.update(exact_cells=units["exact"], masked_cells=units["unread"], digits=len(excluded))
            print(page, dict(tally))
            total.update(tally)
        assert not any(k.startswith(n + "_") for k in changes)
        assert lines == (r.HERE / f"decode_{n}_c4.txt").read_text(encoding="utf-8").splitlines()
        m = audit.measure_detail("piasecki1771", {"reading": f"reading_{n}.md", "cipher_markup": "⟦⟧"})
        assert (m["words"], m["holes"], m["doubtful"]) == (total["edited"], total["holes"], 0), m
        print(n, "strict", total["frozen"], "->", total["edited"], "holes", m["holes"])
        yield n, total
    assert not changes


if __name__ == "__main__":
    list(count())
