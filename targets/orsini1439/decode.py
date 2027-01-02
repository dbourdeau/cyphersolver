"""Apply key.tsv to transcription.txt, and count the words of words.tsv that the key gives exactly. Standard library only.

    python decode.py            writes decryption.txt
    python decode.py --check    compares it, and checks words.tsv and reading.txt against it"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent


def table(name):
    rows = [l.split("\t") for l in (H / name).read_text(encoding="utf-8").splitlines() if l and not l.startswith("# ")]
    return rows[1:]


KEY = {r[0]: r[1] for r in table("key.tsv")}
TIMES = {r[0]: int(r[2]) for r in table("key.tsv")}


def lines():
    out = []
    for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if l and not l.startswith("# "):
            n, t = l.split("\t")
            out.append((n, re.sub(r"\{.*?\}", "", t).split()))
    return out


def words():
    """(word of the reading, signs); null groups are left out."""
    return [(r[0], r[1].split()) for r in table("words.tsv") if r[0] != "-"]


def fold(s):
    return s.lower().replace("v", "u").replace("j", "i").replace("'", "")


def decryption():
    head = "# Output of key.tsv, not corrected, no word division. - = null or stop mark; ? = sign without a value; (con), (per) = one sign.\n\n"
    show = lambda v: f"({v})" if len(v) > 1 else v
    return head + "\n".join(n + "\t" + "".join(show(KEY[s]) for s in t) for n, t in lines()) + "\n"


def reading():
    t = (H / "reading.txt").read_text(encoding="utf-8")
    t = "\n".join(l for l in t.splitlines() if not l.startswith("#"))
    return [re.sub(r"[^\w\[\].']", "", w).strip(".") if "[" not in w else w.strip(",;:") for w in re.sub(r"\{.*?\}", " ", t).split()]


def count():
    signs = [s for r in table("words.tsv") for s in r[1].split()]
    if signs != [s for _, t in lines() for s in t]:
        sys.exit("words.tsv and transcription.txt have different signs")
    w = words()
    if [fold(a) for a, _ in w if "[" not in a] != [fold(a) for a in reading() if "[" not in a] or len(w) != len(reading()):
        sys.exit("words.tsv and reading.txt differ")
    exact, twice, holes = [], [], []
    for a, t in w:
        out = "".join(KEY[s] for s in t).replace("-", "")
        if "[" in a:
            holes.append((a, out))
        elif fold(a) == out:
            exact.append(a)
            if all(TIMES[s] > 1 for s in t):
                twice.append(a)
        else:
            sys.exit(f"{a} is not the key output {out}")
    return exact, twice, holes


if __name__ == "__main__":
    if "--check" not in sys.argv:
        with open(H / "decryption.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(decryption())
    same = (H / "decryption.txt").read_text(encoding="utf-8") == decryption()
    exact, twice, holes = count()
    n = len(exact) + len(holes)
    print("decryption.txt", "same" if same else "DIFFERS")
    print(f"{n} cipher words; {len(exact)} exact ({len(exact) / n:.4f}); {len(twice)} of them use only signs that occur more than once")
    print("not counted: " + ", ".join(f"{a} (key: {o})" for a, o in holes))
    print("rest on a sign that occurs once: " + ", ".join(w for w in exact if w not in twice))
    sys.exit(not same)
