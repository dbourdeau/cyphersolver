"""Apply key.tsv to transcription_*.txt for standard1885darling, count exact words/units, and check files.
Standard library only.

    python decode.py            writes decryption_*.txt and validation.tsv
    python decode.py --check    rebuilds and compares all files, checks reading_*.md word by word"""
import difflib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = (
    "1884-12-17",
    "1884-12-26",
    "1885-01-02",
    "1885-01-09",
    "1885-01-23",
    "1885-01-24",
    "1885-01-30",
    "1885-02-06",
    "1885-02-13",
    "1885-02-20",
    "1885-02-25",
    "1885-02-26a",
    "1885-02-26b",
    "1885-02-28",
)
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
CLEAR_RE = re.compile(r"\{[^}]*\}")


def apply_cipher(s):
    out = []
    for ch in s:
        if ch.isupper():
            out.append(KEY.get(ch.lower(), ch.lower()).upper())
        else:
            out.append(KEY.get(ch.lower(), ch))
    return "".join(out)


def apply_line(s):
    parts = re.split(r"(\{[^}]*\})", s)
    return "".join(p[1:-1] if (p.startswith("{") and p.endswith("}")) else apply_cipher(p) for p in parts)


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
    s = CLEAR_RE.sub(" ", " ".join(lines))
    # Rejoin end-of-line hyphenations marked with trailing hyphen (e.g. akn- neta -> aknneta)
    s = re.sub(r"-\s+", "", s)
    out = []
    for tok in re.split(r"[\s—]+", s):
        cleaned = re.sub(r"^[^A-Za-z\[\]!]+|[^A-Za-z\[\]!]+$", "", tok)
        if re.search(r"[A-Za-z]", cleaned):
            out.append(cleaned)
    return out


def alpha_only(s):
    return "".join(ch for ch in s if ch.isalpha())


def build():
    t = texts("transcription", "txt")
    files = {}
    pairs = "# model: en-modern\n# source: transcription_*.txt and key.tsv, cipher letters only (decode.py)\n"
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
    tot_w = tot_ex = tot_h = tot_u = tot_eu = 0
    for k, v in T.items():
        w = words(v)
        r = words(R[k])
        if len(w) != len(r):
            bad = True
            print(k, "word counts differ", len(w), len(r))
        listed = [(s[1], s[2]) for s in slips if s[0] == k]
        holes = []
        ex = 0
        u_cnt = 0
        eu_cnt = 0
        for x, y in zip(w, r):
            ax = alpha_only(x)
            dec_x = apply_cipher(x)
            dec_ax = apply_cipher(ax)
            ay = alpha_only(y)
            u_cnt += len(ax)
            if "[" in y:
                holes.append((x, dec_x.lower()))
                eu_cnt += sum(b.size for b in difflib.SequenceMatcher(None, dec_ax.lower(), ay.lower()).get_matching_blocks())
            elif dec_ax.lower() == ay.lower() and dec_x.lower() == y.lower():
                ex += 1
                eu_cnt += len(ax)
            else:
                bad = True
                print(k, "not marked:", x, dec_x, y)
        if sorted(holes) != sorted([(c, o.lower()) for c, o in listed]):
            bad = True
            print(k, "slips.tsv does not match reading", sorted(listed), sorted(holes))
        tot_w += len(r); tot_ex += ex; tot_h += len(holes); tot_u += u_cnt; tot_eu += eu_cnt
        print(f"{k:11s}: {len(r):3d} words; {ex:3d} exact ({ex/len(r):.3f}); {len(holes):2d} slip(s); {eu_cnt:4d}/{u_cnt:4d} units ({eu_cnt/u_cnt:.3f})")
    print(f"TOTAL      : {tot_w:3d} words; {tot_ex:3d} exact ({tot_ex/tot_w:.4f}); {tot_h:2d} hole(s); {tot_eu:4d}/{tot_u:4d} units ({tot_eu/tot_u:.4f})")
    sys.exit(bad)
