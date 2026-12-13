#!/usr/bin/env python3
"""Napoleon III's draft of 2 August 1870 (AN 400AP/68) against code E, the Emperor-Empress code of 1859.

Run from anywhere (standard library only):

    python3 targets/eugenie1859/vandergalien/check_draft_1870.py            # print the checks
    python3 targets/eugenie1859/vandergalien/check_draft_1870.py --check    # also exit 1 if a check fails or a
                                                                            # file differs from what it should be
    python3 targets/eugenie1859/vandergalien/check_draft_1870.py --write    # rewrite the decryption file and
                                                                            # SHA256SUMS.txt

Inputs (all in targets/eugenie1859/):
    vandergalien/draft_1870-08-02_transcription.txt   the draft as written; its last line lists the 11 groups
    lasry_key.csv                                      George Lasry's key (code, value, status)
    apples/key.tsv                                     Jimmy Apples' key (group, reading, tier)
    vandergalien/key_1870_additions.tsv                the values this check supports (seven new, four confirmed)

What it checks:
 1. Each of the eleven groups against the clear text printed by Germain Bapst, Le maréchal Canrobert, IV (1909),
    p. 199: "Je saurai tenir à Vimercati le langage qu'il convient." A group that is in a published key must have
    the value the printed text needs; a group that is in neither key must sort strictly between the nearest known
    entries below and above it, in each key (code E is a one-part book in alphabetical order).
 2. Every way of cutting the printed words "tenir à Vimercati le langage" into eleven pieces, one per group, in
    order: how many cuts pass the test of 1, and with the further rule that the eleven pieces themselves rise in the
    alphabet with their numbers. The same count is also given for cuts made anywhere in the letters (pieces that run
    across word boundaries allowed).
 3. That the published keys plus the additions file give, group by group, the decryption file (the unedited key
    output) and that key_1870_additions.tsv agrees with 1.
 4. The hashes in SHA256SUMS.txt (carriage returns are removed before hashing, so a CRLF checkout gives the same).

Also printed, as an illustration only: the chance that eleven numbers drawn independently and uniformly from 1..1396
would agree with the two keys as well as these do. The assumptions are stated with it; it is not a calibrated
probability that the identification is right.
"""
import csv, hashlib, io, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
KEYS = None
TOP = 1396                                   # highest group number of code E known from the 1859 telegrams
CLEAR = "tenir à Vimercati le langage"      # Bapst 1909, p. 199, the words where the draft has the groups
TRANSCRIPTION = HERE / "draft_1870-08-02_transcription.txt"
ADDITIONS = HERE / "key_1870_additions.tsv"
DECRYPTION = HERE / "draft_1870-08-02_decryption.txt"
SUMS = HERE / "SHA256SUMS.txt"
HASHED = ["draft_1870-08-02_transcription.txt", "draft_1870-08-02_ciphertext.txt", "draft_1870-08-02_decryption.txt", "key_1870_additions.tsv",
          "check_draft_1870.py", "check_expected.txt", "replay.py", "validation.tsv", "README.md", "PRIOR_ART.md",
          "../texts/napoleon1870_0802_reading.md", "../texts/napoleon1870_0802_en.md"]


def text(path):
    return path.read_text(encoding="utf-8").replace("\r", "")


def norm(v):
    """Collation form: first alternative, accents and apostrophes dropped, letters only, lower case."""
    v = v.split("/")[0]
    if "[" in v or not v.strip():
        return ""
    v = unicodedata.normalize("NFD", v)
    return "".join(c for c in v if c.isalpha() and not unicodedata.combining(c)).lower()


def alternatives(v):
    return {norm(x) for x in v.split("/") if norm(x)}


def load_keys():
    """-> {'Lasry': {code: value}, 'Apples': {code: value}}; codes with a letter suffix (329z, 10z) left out."""
    lasry = {}
    for r in csv.DictReader(io.StringIO(text(TARGET / "lasry_key.csv"))):
        if r["code"].strip().isdigit():
            lasry[int(r["code"])] = r["value"].strip()
    apples = {}
    for line in text(TARGET / "apples" / "key.tsv").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if p[0].strip().isdigit():
            apples[int(p[0])] = p[1].strip()
    return {"Lasry": lasry, "Apples": apples}


def load_groups():
    lines = text(TRANSCRIPTION).splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("# The cipher alone"))
    return [int(x) for x in lines[i + 1].lstrip("# ").split()]


def load_additions():
    out = {}
    for line in text(ADDITIONS).splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        out[int(p[0])] = (p[1], p[2])
    return out


_WORDS = {}


def neighbours(key, g):
    """Nearest entries below and above g that carry a word value (cached per key)."""
    words = _WORDS.get(id(key))
    if words is None:
        words = _WORDS[id(key)] = sorted(c for c in key if c <= TOP and norm(key[c]))
    lo = max((c for c in words if c < g), default=None)
    hi = min((c for c in words if c > g), default=None)
    return lo, hi


_TESTS = {}


def tests(keys, g):
    """For group g, one test per key: ('=', set of values) when the key has g, else ('<>', below, above)."""
    t = _TESTS.get(g)
    if t is None:
        t = []
        for key in keys.values():
            if g in key:
                t.append(("=", alternatives(key[g])))
            else:
                lo, hi = neighbours(key, g)
                t.append(("<>", norm(key[lo]) if lo else "", norm(key[hi]) if hi else "zzzz"))
        _TESTS[g] = t
    return t


def piece_ok(keys, g, piece):
    """True when the piece can stand at group g: equal to the value of every key that has g, and strictly inside the
    bracket of every key that does not."""
    piece = norm(piece)
    for t in tests(keys, g):
        if t[0] == "=":
            if piece not in t[1]:
                return False
        elif not (t[1] < piece < t[2]):
            return False
    return True


def splits(words, groups, across=False):
    """Every way of cutting the words into len(groups) non-empty pieces, in order (pieces inside words unless
    across), each piece tested against its group as it is placed. -> (number of cuts in all, list of passing cuts)."""
    from math import comb
    if across:
        words = ["".join(words)]
    n = len(groups)
    # number of cuts in all: choose the cut points inside each word so that the pieces add up to n
    ways = [1] + [0] * n
    for w in words:
        new = [0] * (n + 1)
        for have, c in enumerate(ways):
            for k in range(1, len(w) + 1):
                if have + k <= n:
                    new[have + k] += c * comb(len(w) - 1, k - 1)
        ways = new
    passing = []

    def rec(wi, start, k, acc):
        if wi == len(words):
            if k == n:
                passing.append(list(acc))
            return
        if k == n:
            return
        w = words[wi]
        for end in range(start + 1, len(w) + 1):
            piece = w[start:end]
            if not piece_ok(KEYS, groups[k], piece):
                continue
            acc.append(piece)
            if end == len(w):
                rec(wi + 1, 0, k + 1, acc)
            else:
                rec(wi, end, k + 1, acc)
            acc.pop()
    rec(0, 0, 0, [])
    return ways[n], passing


def count_splits(keys, groups, across):
    words = [norm(w) for w in CLEAR.split()]
    n_all, ok = splits(words, groups, across)
    rising = [cut for cut in ok
              if all(a <= b for a, b in zip(*(lambda o: (o, o[1:]))([p for _, p in sorted(zip(groups, cut))])))]
    return n_all, len(ok), len(rising), rising


def decryption_text(keys, groups, adds):
    out = ["# Code E applied to the eleven groups of Napoleon III's draft of 2 Aug 1870 (AN 400AP/68), group by group,",
           "# nothing corrected. Written by check_draft_1870.py --write.",
           "# Key: ../lasry_key.csv and ../apples/key.tsv (published values), key_1870_additions.tsv (values new in 1870).",
           "# group\tvalue\tsource"]
    run = []
    for g in groups:
        pub = [(who, k[g]) for who, k in keys.items() if g in k]
        if pub:
            vals = []
            for _, v in pub:
                if v not in vals:
                    vals.append(v)
            value = " / ".join(vals)
            source = "; ".join(f"{who} {v}" for who, v in pub)
            run.append(vals[-1])
        elif g in adds:
            value, source = adds[g][0], "key_1870_additions.tsv (new; " + adds[g][1] + ")"
            run.append(value)
        else:
            value, source = "[" + str(g) + "]", "no value"
            run.append(value)
        out.append(f"{g}\t{value}\t{source}")
    out.append("# Run of values: " + " ".join(run))
    return "\n".join(out) + "\n"


def sums_text():
    lines = []
    for name in HASHED:
        p = (HERE / name).resolve()
        if p.exists():
            lines.append(f"{hashlib.sha256(text(p).encode('utf-8')).hexdigest()}  {name}")
    return "\n".join(lines) + "\n"


def main():
    check, write = "--check" in sys.argv, "--write" in sys.argv
    global KEYS
    keys = KEYS = load_keys()
    groups = load_groups()
    adds = load_additions()
    words = [norm(w) for w in CLEAR.split()]
    failures = []
    print(f"groups ({len(groups)}): {' '.join(map(str, groups))}")
    print(f"printed clear text (Bapst 1909, p. 199): {CLEAR}")
    print(f"published keys: Lasry {len(keys['Lasry'])} numeric codes, Apples {len(keys['Apples'])}")

    # 2. all cuts
    print("\ncuts of the printed words into eleven pieces, one per group:")
    results = {}
    for across in (False, True):
        n_all, n_pass, n_rising, passing = count_splits(keys, groups, across)
        results[across] = passing
        label = "pieces may run across words" if across else "pieces inside the words"
        print(f"  {label}: {n_all} cuts; {n_pass} pass the key test; {n_rising} of them also rise with the numbers")
        for cut in passing:
            print("    " + " ".join(f"{g}={p}" for g, p in zip(groups, cut)))
    if len(results[False]) != 1:
        failures.append("the cuts inside the words do not give exactly one passing cut")
    cut = results[False][0] if results[False] else [""] * len(groups)

    # 1. group by group, for the one passing cut
    print("\ngroup by group (the passing cut):")
    p_all, n_exact, n_fit = 1.0, 0, 0
    for g, piece in zip(groups, cut):
        have = {who: k[g] for who, k in keys.items() if g in k}
        if have:
            ok = all(norm(piece) in alternatives(v) for v in have.values())
            n_exact += ok
            note = "in key: " + "; ".join(f"{w} {v}" for w, v in have.items()) + (": same value" if ok else ": DIFFERENT")
            p_all *= 1 / TOP
        else:
            ok = piece_ok(keys, g, piece)
            n_fit += ok
            br = []
            for who, k in keys.items():
                lo, hi = neighbours(k, g)
                br.append(f"{who} {lo} {k[lo]} .. {hi} {k[hi]}")
            note = "not in either key; " + "; ".join(br) + (": fits" if ok else ": DOES NOT FIT")
            known = set(keys["Lasry"]) | set(keys["Apples"])
            width = sum(1 for c in range(1, TOP + 1) if c not in known and piece_ok(keys, c, piece))
            p_all *= width / (TOP - len([c for c in known if c <= TOP]))
        if not ok:
            failures.append(f"group {g} ({piece})")
        print(f"  {g:5d} {piece:6} {note}")
    print(f"\n  in a published key with the needed value: {n_exact} of {len(groups)}; "
          f"new values that sort into their place: {n_fit} of {len(groups) - n_exact}")
    print(f"  illustration only: eleven numbers drawn independently and uniformly from 1..{TOP} would agree as well with "
          f"chance {p_all:.1e} (per group: 1/{TOP} for an exact value; for a new value, the share of numbers in no key "
          f"whose bracket admits the piece). Not a calibrated probability.")

    # Compare Krajčovič's sixth group against the same constraints, without fitting any new values.
    alternate = groups[:5] + [781] + groups[6:]
    for across in (False, True):
        n, passed, _, _ = count_splits(keys, alternate, across)
        print(f"with 781 for 181: {passed} of {n} cuts pass")
        if passed:
            failures.append("781 also admits an alignment")

    # AN AE/II/1958, first two cipher lines. These are extracts, not a reading of the telegram.
    for window in ((705, 560, 866), (658, 340, 767)):
        values = []
        for g in window:
            known = sorted({k[g] for k in keys.values() if g in k})
            values.append("/".join(known) if known else adds.get(g, ("[…]",))[0])
        print("AE/II/1958:", *window, "->", *values)

    # 3. additions file and decryption file
    for g, piece in zip(groups, cut):
        in_pub = any(g in k for k in keys.values())
        if g not in adds:
            failures.append(f"{g} missing from key_1870_additions.tsv")
            continue
        val, status = adds[g]
        if norm(val) != norm(piece):
            failures.append(f"key_1870_additions.tsv has {g} = {val}, the check gives {piece}")
        if in_pub != status.startswith("confirmed"):
            failures.append(f"key_1870_additions.tsv status of {g} ({status}) does not match the published keys")
    dec = decryption_text(keys, groups, adds)
    if write:
        DECRYPTION.write_text(dec, encoding="utf-8", newline="\n")
    elif not DECRYPTION.exists() or text(DECRYPTION) != dec:
        failures.append("draft_1870-08-02_decryption.txt is not the key output (run --write)")
    print("\ndecryption: " + dec.strip().splitlines()[-1].replace("# Run of values: ", ""))

    # 4. hashes
    if write:
        SUMS.write_text(sums_text(), encoding="utf-8", newline="\n")
    sums_ok = SUMS.exists() and text(SUMS) == sums_text()
    if not write and not sums_ok:
        failures.append("SHA256SUMS.txt does not match the files (run --write after a deliberate change)")
    print("hashes: " + ("written" if write else ("match" if sums_ok else "DIFFER")))

    print("\nresult: " + ("all checks pass" if not failures else "FAILED: " + "; ".join(failures)))
    if check and failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
