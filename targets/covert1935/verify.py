"""Re-solve the second transcription, then test the first by exact linear algebra."""

from fractions import Fraction

from solve import CHECK, FIT, decode, solve, source, table

# Put each total last, as in FIT. Only the equation choices are shared.
EXTRA = tuple((*terms, total) for total, *terms in CHECK)
ALL = FIT + EXTRA


def second_pass():
    rows = {
        r["line"].split(".", 1)[1]: r["signs"].split()
        for r in table("second_pass.tsv")
        if "?" not in r["signs"]
    }
    fit = (FIT[5], EXTRA[5], EXTRA[8], EXTRA[4], FIT[4])
    (key,) = solve(rows, fit, verbose=True)
    usable = [eq for eq in ALL if rows.keys() >= set(eq)]
    for eq in usable:
        *terms, total = [int(decode(rows[name], key)) for name in eq]
        assert sum(terms) == total, eq
    print("Second pass alone:", key)
    print(len(usable), "complete relations agree, including", len(fit), "used to fit.")
    return key


def coefficient(word, sign, base):
    """Evaluate the word with just this sign set to 1 and all others to 0."""
    value = 0
    for token in word:
        value = base * value + (token == sign)
    return value


def rank(matrix):
    """Gaussian elimination over the rationals. A full rank leaves only zeros."""
    rows = [list(map(Fraction, row)) for row in matrix]
    count = 0
    for j in range(len(rows[0])):
        pivot = next((r for r in rows if r[j]), None)
        if pivot is None:
            continue
        rows.remove(pivot)
        count += 1
        for r in rows:
            if r[j]:
                factor = r[j] / pivot[j]
                r[j:] = [a - factor * b for a, b in zip(r[j:], pivot[j:])]
    return count


def check_bases(key):
    rows = source()
    names = {name for eq in ALL for name in eq}
    signs = sorted({s for name in names for s in rows[name]})
    assert len(signs) == 14 and set(signs) == key.keys()
    for step in (1, -1):
        for base in range(2, 37):
            weights = {
                n: [coefficient(rows[n][::step], s, base) for s in signs] for n in names
            }
            matrix = [
                [sum(col[:-1]) - col[-1] for col in zip(*(weights[n] for n in eq))]
                for eq in ALL
            ]
            if (step, base) == (1, 10):
                assert rank(matrix) == 13
                assert all(
                    sum(a * key[s] for a, s in zip(r, signs)) == 0 for r in matrix
                )
            else:
                assert rank(matrix) == 14, (step, base)
    print("First pass, 15 relations, bases 2–36 in both directions.")
    print("Rank 13 for decimal left to right. Rank 14 for all 69 alternatives.")


if __name__ == "__main__":
    recovered = second_pass()
    check_bases(recovered)
    assert recovered == {r["sign"]: int(r["digit"]) for r in table("key.tsv")}
    print("All 14 values match key.tsv.")
