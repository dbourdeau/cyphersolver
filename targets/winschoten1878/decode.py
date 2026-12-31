"""Apply key.tsv to transcription.txt and count what is read. Python standard library only.

    python3 targets/winschoten1878/decode.py           writes decryption.txt
    python3 targets/winschoten1878/decode.py --check   verifies decryption.txt and compares reading.md word by word
"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())
SIGNS = sorted(KEY, key=len, reverse=True)


def one(s: str) -> str:
    out, i = "", 0
    while i < len(s):
        if s[i] == "{":
            j = s.index("}", i)
            out += s[i + 1 : j]
            i = j + 1
            continue
        for c in SIGNS:
            if s[i : i + len(c)].lower() == c:
                val = KEY[c]
                if s[i : i + len(c)].isupper() or s[i].isupper():
                    val = val.upper()
                out += val
                i += len(c)
                break
        else:
            out += s[i]
            i += 1
    return out


def texts(name: str, mark: str) -> dict:
    d, k = {}, None
    for l in (H / name).read_text(encoding="utf-8").splitlines():
        if l.startswith(mark):
            k = l[len(mark) :].strip()
            d[k] = []
        elif k and l.strip() and not l.startswith("#"):
            d[k].append(l.strip())
    return d


def norm(w: str) -> str:
    return re.sub(r"[^\w()?]", "", w.lower())


if __name__ == "__main__":
    T = texts("transcription.txt", "@ ")
    out = "# Output of the key, not corrected.\n" + "".join(
        f"\n@ {k}\n" + "\n".join(one(l) for l in v) + "\n" for k, v in T.items()
    )
    f = H / "decryption.txt"
    if "--check" not in sys.argv:
        with open(f, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(out)
        sys.exit(0)
    bad = f.read_text(encoding="utf-8") != out
    print("decryption.txt", "DIFFERS" if bad else "same")
    R = texts("reading.md", "## ")
    N = M = 0
    for k, v in T.items():
        a = [w for w in " ".join(one(l) for l in v).split() if norm(w)]
        r = [w for w in " ".join(R[k]).split() if norm(w)]
        h = sum("[" in w for w in r)
        N += len(r)
        M += h
        if len(a) != len(r):
            bad = True
            print(k, "word counts differ", len(a), len(r))
        for x, y in zip(a, r):
            if "[" not in y and norm(x) != norm(y):
                bad = True
                print(k, "not marked:", x, y)
        print(f"{k}: {len(r)} words, {h} holes, {(len(r) - h) / len(r):.4f}")
    print(f"all: {N} words, {M} holes, {(N - M) / N:.4f}")
    sys.exit(bad)
