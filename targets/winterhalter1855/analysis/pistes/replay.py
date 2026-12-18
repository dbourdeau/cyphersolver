"""Replay the non-prose legend and vary all eight doubtful positions.

Python 3, standard library only. Use with the numeric transcription, the proposed
key and the token ledger. The historical identifications never enter the replay.
"""
from collections import Counter, defaultdict
from csv import DictReader
from itertools import product
from pathlib import Path
from string import ascii_uppercase
import re

HERE = Path(__file__).resolve().parent
MARGINS = "1a 1c 1b 1d 2a 2b 2c 3a 3b".split()
# Second option at each uncertain position (line and position are one-based).
# 6.1 and 7.19/20 are stress cases, not alternative readings we endorse.
# On line 8 we also let the two adjacent marks vary separately.
ALTERNATIVES = {
    ("1", 25): "53", ("1b", 1): "52", ("6", 1): "24",
    ("7", 19): "43", ("7", 20): "43", ("8", 7): "13",
    ("8", 8): "03", ("8", 21): "03",
}


def table(name):
    with (HERE / name).open(encoding="utf-8", newline="") as src:
        return list(DictReader(src))


def lines(name):
    return (HERE / name).read_text(encoding="utf-8").splitlines()


def check(ok, label):
    if not ok:
        raise ValueError(label)


def load_cipher():
    cipher = {}
    source = lines("ciphertext.txt")
    check(len(source) == 36, "Expected 18 labelled sequences")
    for pos in range(0, len(source), 2):
        label = source[pos].split()[1]
        cipher[label] = source[pos + 1].split()
    check(len(cipher) == 18, "Duplicate label")
    return cipher


def load_key():
    key = {r["signe"]: r["sortie_brute"] for r in table("key.csv")}
    check(len(key) == 39 and set(key.values()) == set(ascii_uppercase + "·"), "Key table")
    check(all((int(k) // 10 % 3 == 2) == (v == "·") for k,v in key.items()), "Dot rule")
    return key


def load_reading():
    # Keep only numbered entries, never the editorial list of identifications.
    entries = [line.split(maxsplit=1) for line in lines("reading.txt") if line[:1].isdigit()]
    reading = dict(entries)
    check(len(entries) == len(reading) == 18, "Expected nine lines and nine margins")
    return reading


def bodies(reading):
    """Check both copies of each index and return the nine bracketed bodies."""
    result = {}
    for i, margin in enumerate(MARGINS, 1):
        prefix, body = reading[str(i)].split(maxsplit=1)
        check(prefix == reading[margin] == ascii_uppercase[i-1], ("Index", i, margin))
        result[str(i)] = body
    return result


def word_coverage(reading):
    # A bracket anywhere in a word costs one hole, even for multiple reservations.
    words = [word for body in bodies(reading).values() for word in body.split()]
    holes = sum("[" in word for word in words)
    clean = len(words) - holes
    return dict(cipher_words=len(words), holes=holes, clean=clean, read_share=clean / len(words))


def run():
    cipher, key = load_cipher(), load_key()
    inverse = {v: k for k, v in key.items() if v != "·"}
    rows = table("readings.csv")
    sequence = [(k, i, v) for k, group in cipher.items() for i, v in enumerate(group, 1)]
    check(sequence == [(r["ligne"], int(r["position"]), r["signe"]) for r in rows], "Ledger order")
    flagged = {(r["ligne"], int(r["position"])) for r in rows if r["remarque"]}
    check(flagged == set(ALTERNATIVES), "Transcription doubts")
    counts = Counter()
    for r in rows:
        letter = key[r["signe"]]
        check(letter == r["sortie_brute"], r)
        if letter != "·":
            check(inverse[letter] == r["signe"], r)
        check((letter == "·") == (r["statut"] == "remplissage"), r)
        check((r["statut"] == "réserve") == (r["sens_retenu"] == "0"), r)
        counts[r["statut"]] += 1
    check(counts == {"lettre": 159, "réserve": 24, "remplissage": 99}, counts)

    def decode(group):
        return "".join(key[v] for v in group).replace("·", "")

    reading = load_reading()
    words = word_coverage(reading)
    check((words["cipher_words"], words["holes"], words["clean"]) == (27, 12, 15), words)
    for group, tokens in cipher.items():
        check(decode(tokens) == re.sub("[^A-Z]", "", reading[group]), group)
        # Check positions too. Moving a bracket to another S in a run is detectable.
        flags = [r["statut"] == "réserve" for r in rows
                 if r["ligne"] == group and r["sortie_brute"] != "·"]
        spans = re.findall(r"\[[A-Z]+\]|[A-Z]", reading[group])
        check([s.startswith("[") for s in spans for _ in s.strip("[]")] == flags, group)
    # This sensitivity check keeps the inferred alphabet fixed. It cannot
    # estimate how likely any particular drawing or historical identity is.
    outcomes = defaultdict(set)
    n = 0
    for bits in product((False, True), repeat=len(ALTERNATIVES)):
        trial = {k: v.copy() for k,v in cipher.items()}
        for (group, pos), use_second in zip(ALTERNATIVES, bits):
            if use_second:
                trial[group][pos-1] = ALTERNATIVES[group, pos]
        for j, margin in enumerate(MARGINS):
            plain = decode(trial[str(j+1)])
            check(plain[0] == decode(trial[margin]) == ascii_uppercase[j], (bits, margin))
            outcomes[plain[0]].add(plain)
        n += 1
    for j, margin in enumerate(MARGINS):
        label = str(j+1)
        print(f"{label}  {margin}  {reading[label]}")
        for alt in sorted(outcomes[ascii_uppercase[j]] - {decode(cipher[label])}):
            print("        variant", alt)
    print(f"{n} combinations retain all nine margin matches under the proposed key.")
    print("183 letters re-encode. The 99 putative nulls require their recorded values.")
    print("159 letters retained in context, 24 letters flagged. No test of historical identities.")
    print(f"README word rule: {words['clean']} of {words['cipher_words']} clean "
          f"({words['read_share']:.1%}), {words['holes']} holes. Index labels excluded.")
    return words


if __name__ == "__main__":
    run()
