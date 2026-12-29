"""Apply key.tsv (standard 26-letter ROT13) to transcription_*.txt and check reading_*.md.

    python3 targets/winschoten1878red/decode.py           writes decryption_*.txt
    python3 targets/winschoten1878red/decode.py --check   verifies decryption_*.txt and reading_*.md word by word
"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1878-05-01", "1878-05-08"]
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())


def one(s: str) -> str:
    out = []
    for ch in s:
        low = ch.lower()
        if low in KEY:
            v = KEY[low]
            out.append(v.upper() if ch.isupper() else v)
        else:
            out.append(ch)
    return "".join(out)


def read_trans(doc_id: str) -> list:
    lines = []
    in_doc = False
    for ln in (H / f"transcription_{doc_id}.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("@ "):
            in_doc = True
            continue
        if in_doc and ln.strip() and not ln.startswith("#"):
            lines.append(ln.strip())
    return lines


def read_reading(doc_id: str) -> list:
    lines = []
    for ln in (H / f"reading_{doc_id}.md").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith("<!--") or s.startswith("Clear "):
            continue
        lines.append(s)
    return lines


def norm(w: str) -> str:
    return re.sub(r"[^\w()?]", "", w.lower())


if __name__ == "__main__":
    check = "--check" in sys.argv
    bad = False
    N = M = 0
    for doc_id in DOCS:
        v = read_trans(doc_id)
        out = f"# Output of the key, not corrected.\n\n@ {doc_id}\n" + "\n".join(one(l) for l in v) + "\n"
        f = H / f"decryption_{doc_id}.txt"
        if not check:
            with open(f, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(out)
            continue
        if f.read_text(encoding="utf-8") != out:
            bad = True
            print(f"decryption_{doc_id}.txt DIFFERS")
        else:
            print(f"decryption_{doc_id}.txt same")
        a = [w for w in " ".join(one(l) for l in v).split() if norm(w)]
        r = [w for w in " ".join(read_reading(doc_id)).split() if norm(w)]
        h = sum("[" in w for w in r)
        N += len(r)
        M += h
        if len(a) != len(r):
            bad = True
            print(doc_id, "word counts differ", len(a), len(r))
        for x, y in zip(a, r):
            if "[" not in y and norm(x) != norm(y):
                bad = True
                print(doc_id, "not marked:", x, y)
        print(f"{doc_id}: {len(r)} words, {h} holes, {(len(r) - h) / len(r):.4f}")
    if check:
        print(f"all: {N} words, {M} holes, {(N - M) / N:.4f}")
        sys.exit(bad)
