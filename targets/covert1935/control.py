"""Synthetic account, same row widths and damaged positions as the n1 sample."""

from solve import decode, solve, source, verify

# The plaintext is artificial, including a different small sum, running
# account and change. All lower entries are left padded to seven places.
PLAIN = {
    "S": [
        5809472,
        5080,
        12000,
        5826552,
        8575,
        5817977,
        17,
        6006,
        5824000,
        1400,
        14000,
        12000,
        2000,
        412524,
        401300,
        11224,
    ],
    "M": [
        5809472,
        22760,
        5786712,
        5259,
        12800,
        5804771,
        12900,
        5817671,
        19,
        6,
        7304,
        5825000,
        1000,
        15000,
        12800,
        2200,
        413324,
        402300,
        11024,
    ],
    "T": [
        5786712,
        5602,
        13600,
        5805914,
        13850,
        5819764,
        21,
        6165,
        5825950,
        950,
        15950,
        13600,
        2350,
        414124,
        403250,
        10874,
    ],
}
UPPER = {
    "T.P": [91, 91, 50, 232],
    "S.U": [2824, 2256, 5080],
    "M.U": [179, 5080, 5259],
    "T.U": [343, 5259, 5602],
}
# Permuted alphabet, no values supplied to solve(). C, +, ), ↓ are additional
# shapes. Their positions are chosen here in the synthetic ciphertext.
ALPHABET = "ΓL<ΛO/x|->"
VARIANTS = {
    "M.U3": {2: "C"},
    "M.02": {0: "+"},
    "S.12": {3: ")"},
    "S.13": {5: "↓", 6: "↓"},
    "M.07": {5: "↓", 6: "↓"},
    "T.15": {0: "+"},
}


def control():
    plain = {
        f"{d}.{i:02}": f"{n:07}"
        for d, values in PLAIN.items()
        for i, n in enumerate(values, 1)
    }
    plain.update(
        {
            f"{d}{i}": str(n)
            for d, values in UPPER.items()
            for i, n in enumerate(values, 1)
        }
    )
    real = source()
    assert plain.keys() == real.keys()
    test = {}
    wanted = dict(zip(ALPHABET, range(10)))
    for name, row in real.items():
        assert len(row) == len(plain[name])
        test[name] = []
        for j, (s, d) in enumerate(zip(row, plain[name])):
            g = VARIANTS.get(name, {}).get(j, ALPHABET[int(d)])
            assert wanted.setdefault(g, int(d)) == int(d)
            test[name].append("?" if "?" in s else g)

    (k,) = solve(test, verbose=True)
    assert k == wanted
    verify(test, k)
    good = 0
    for name, row in test.items():
        result = decode(row, k)
        for observed, predicted, truth in zip(row, result, plain[name]):
            if observed == "?":
                assert predicted == "?"
            else:
                assert predicted == truth
                good += 1
    print(
        "Synthetic control:",
        len(test),
        "rows,",
        sum(map(len, test.values())),
        "places,",
        len(k),
        "sign values recovered,",
        good,
        "visible digits correct.",
    )
    # Change just the last digit of the small total. The true key must fail.
    test["T.P4"][-1] = ALPHABET[3]
    assert k not in solve(test)
    print("One-digit change rejects the original control key.")


if __name__ == "__main__":
    control()
