"""Repeats the measurement of frozen/CRITERE.md (English: CRITERION.md) from the agreed numbers, with the frozen lib.py,
and compares it with frozen/measure/m_mesure.tsv. Writes nothing.

    python targets/escobedo1869div3b/verification/remeasure.py [path of es.json.gz]     (default: lang/lexicons/es.json.gz)
"""
import collections
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "frozen" / "scripts"))
import lib  # noqa: E402  (frozen)

SECOND_PHOTOGRAPHS = {"v3_p327", "v3_p328"}


def main():
    lexicon = sys.argv[1] if len(sys.argv) > 1 else HERE.parents[2] / "lang" / "lexicons" / "es.json.gz"
    key, words = lib.key(HERE.parent / "key.tsv"), lib.lex(lexicon, 3, 4)
    pages, prev = collections.OrderedDict(), None
    for row in (HERE / "frozen/measure/m_consensus.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        page, line, before, numbers, after = row.split("\t")
        if page in SECOND_PHOTOGRAPHS:
            continue
        runs, toks = pages.setdefault(page, []), numbers.split()
        if prev and prev[0] == page and not prev[2] and not before and int(line) - prev[1] <= 1:
            runs[-1] += toks
        else:
            runs.append(toks)
        prev = (page, int(line), after)
    controls = lib.perms(key, 200, 20261230)
    frozen = [ln.split("\t") for ln in (HERE / "frozen/measure/m_mesure.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    sets = [("ENSEMBLE", [r for p in pages.values() for r in p])] + list(pages.items())
    for (name, runs), old in zip(sets, frozen):
        real, null = lib.score(runs, key, words), [lib.score(runs, c, words) for c in controls]
        new = [name, str(sum(map(len, runs))), f"{real:.4f}", f"{max(null):.4f}"]
        print(*new, f"{real - max(null):+.4f}", "same" if new == old[:4] else f"DIFFERS from {old[:4]}")


if __name__ == "__main__":
    main()
