"""Apply key.tsv to transcription_1900-01-25.txt, count what is read, and check files against each other.
Standard library only.

    python decode.py            writes decryption_1900-01-25.txt and validation.tsv
    python decode.py --check    rebuilds and compares both files, checks reading_1900-01-25.md word by word"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ("1900-01-25",)
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
WORD_RE = re.compile(r"[A-Za-z\[\]']+")


def apply(s):
    out = []
    for ch in s:
        if ch.isupper():
            out.append(KEY.get(ch.lower(), ch.lower()).upper())
        else:
            out.append(KEY.get(ch.lower(), ch))
    return "".join(out)


def texts(kind, ext):
    return {
        d: [
            l.strip()
            for l in (H / f"{kind}_{d}.{ext}").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        ]
        for d in DATES
    }


def words(lines):
    s = " ".join(lines)
    return [w.strip("'") for w in WORD_RE.findall(s) if re.search(r"[A-Za-z]", w)]


def build():
    t = texts("transcription", "txt")
    files = {}
    pairs = "# model: en-modern\n# source: transcription_1900-01-25.txt and key.tsv, cipher letters only (decode.py)\n"
    for k, v in t.items():
        files[f"decryption_{k}.txt"] = "# Output of key.tsv, not corrected.\n\n" + "\n".join(apply(l) for l in v) + "\n"
        pairs += f"# {k}\n"
        for w in words(v):
            for ch in w.lower():
                if ch in KEY:
                    pairs += f"{ch}\t{KEY[ch]}\n"
    files["validation.tsv"] = pairs
    return t, files


if __name__ == "__main__":
    T, files = build()
    if "--check" not in sys.argv:
        for name, text in files.items():
            with open(H / name, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        sys.exit(0)
    bad = False
    for name, want in files.items():
        same = (H / name).read_text(encoding="utf-8") == want
        bad |= not same
        print(name, "same" if same else "DIFFERS")
    slips = [l.split("\t") for l in (H / "slips.tsv").read_text(encoding="utf-8").splitlines()[1:] if l]
    R = texts("reading", "md")
    for k, v in T.items():
        a, r = words(v), words(R[k])
        if len(a) != len(r):
            bad = True
            print(k, "word counts differ", len(a), len(r))
        listed = [(s[1], s[2]) for s in slips if s[0] == k]
        holes = []
        ex = 0
        tot_ch = 0
        ex_ch = 0
        for x, y in zip(a, r):
            dec_x = apply(x)
            clean_y = y.replace("[", "").replace("]", "")
            for c1, c2 in zip(re.sub(r"[^a-z]", "", dec_x.lower()), re.sub(r"[^a-z]", "", clean_y.lower())):
                tot_ch += 1
                if c1 == c2:
                    ex_ch += 1
            if "[" in y:
                holes.append((x, dec_x))
            elif dec_x.lower() == y.lower():
                ex += 1
            else:
                bad = True
                print(k, "not marked:", x, dec_x, y)
        if sorted(holes) != sorted(listed):
            bad = True
            print(k, "slips.tsv does not match reading", sorted(listed), sorted(holes))
        print(f"{k}: {len(r)} words; {ex} exact ({ex/len(r):.3f}); {len(holes)} print slip(s); {ex_ch}/{tot_ch} letters exact ({ex_ch/tot_ch:.3f})")
    sys.exit(bad)
