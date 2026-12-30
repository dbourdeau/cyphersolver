"""Apply key.tsv (A=1..Z=26) to transcription.txt and count what is read.
Python standard library only.

    python3 targets/rotterdam1896/decode.py           writes decryption.txt
    python3 targets/rotterdam1896/decode.py --check   verifies decryption.txt and compares reading.md word by word
"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())


def decode_line(line: str) -> str:
    out = []
    pos = 0
    for m in re.finditer(r"\{[^}]*\}|\d+", line):
        if m.start() > pos:
            out.append(line[pos : m.start()])
        tok = m.group(0)
        if tok.startswith("{"):
            out.append(tok)
        else:
            out.append(KEY.get(tok, "?"))
        pos = m.end()
    if pos < len(line):
        out.append(line[pos:])
    return "".join(out)


def extract_words(lines: list) -> list:
    # Join wrapped lines: em-dash separates words; period at line 1 end joins 11.15.13. + 20 into 11.15.13.20
    joined = ""
    for ln in lines:
        cleaned = re.sub(r"\{[^}]*\}", "", ln).strip()
        if not cleaned:
            continue
        joined += cleaned
    words = []
    for part in re.split(r"\s*—\s*", joined):
        nums = re.findall(r"\d+", part)
        if nums:
            words.append("".join(KEY[n] for n in nums))
    return words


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
    return re.sub(r"[^a-z]", "", w.lower())


if __name__ == "__main__":
    T = texts("transcription.txt", "@ ")
    out = "# Output of the key (A=1..Z=26), not corrected.\n" + "".join(
        f"\n@ {k}\n" + "\n".join(decode_line(l) for l in v) + "\n" for k, v in T.items()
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
        a = extract_words(v)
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
