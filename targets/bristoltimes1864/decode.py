"""Apply key.tsv to the three Bristol Times 1864 notices, count exact words/letters, and check files.
Standard library only.

    python decode.py            writes decryption_*.txt and validation.tsv
    python decode.py --check    rebuilds and compares all files, checks reading_*.md word by word"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ("1864-03-05", "1864-04-09", "1864-06-11")
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
# Plain clear-text spans: {24th} in transcription_1864-04-09.txt and unbraced 24th in reading_1864-04-09.md
CLEAR_RE = re.compile(r"\{[^}]*\}|\b24th\b")
WORD_RE = re.compile(r"[A-Za-z0-9\[\]]+")


def apply_cipher_word(w):
    out = []
    for ch in w:
        if ch.isupper():
            out.append(KEY.get(ch.lower(), ch.lower()).upper())
        else:
            out.append(KEY.get(ch.lower(), ch))
    return "".join(out)


def apply_line(s):
    parts = re.split(r"(\{[^}]*\})", s)
    out = []
    for p in parts:
        if p.startswith("{") and p.endswith("}"):
            out.append(p[1:-1])
        else:
            out.append(apply_cipher_word(p))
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
    s = CLEAR_RE.sub("", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z0-9]", w)]


def build():
    t = texts("transcription", "txt")
    files = {}
    pairs = "# model: en-modern\n# source: transcription_*.txt and key.tsv, cipher tokens only (decode.py)\n"
    for k, v in t.items():
        files[f"decryption_{k}.txt"] = "# Output of key.tsv, not corrected.\n\n" + "\n".join(apply_line(l) for l in v) + "\n"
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
    tot_n = tot_ex = tot_h = tot_ch = ex_ch = 0
    for k, v in T.items():
        a, r = words(v), words(R[k])
        if len(a) != len(r):
            bad = True
            print(k, "word counts differ", len(a), len(r))
        listed = [(s[1], s[2]) for s in slips if s[0] == k]
        holes = []
        ex = 0
        c_tot = c_ex = 0
        for x, y in zip(a, r):
            dec_x = apply_cipher_word(x)
            clean_y = y.replace("[", "").replace("]", "")
            for c1, c2 in zip(dec_x.lower(), clean_y.lower()):
                c_tot += 1
                if c1 == c2:
                    c_ex += 1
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
        tot_n += len(r); tot_ex += ex; tot_h += len(holes)
        tot_ch += c_tot; ex_ch += c_ex
        print(f"{k}: {len(r)} words; {ex} exact ({ex/len(r):.3f}); {len(holes)} print slip(s); {c_ex}/{c_tot} letters exact ({c_ex/c_tot:.3f})")
    print(f"TOTAL: {tot_n} words; {tot_ex} exact ({tot_ex/tot_n:.3f}); {tot_h} print slip(s); {ex_ch}/{tot_ch} letters exact ({ex_ch/tot_ch:.3f})")
    sys.exit(bad)
