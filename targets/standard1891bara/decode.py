"""Apply word-length-indexed key.tsv to transcription_*.txt for standard1891bara, count exact words/units,
and check files. Standard library only.

    python decode.py            writes decryption_*.txt and validation.tsv
    python decode.py --check    rebuilds and compares all files, checks reading_*.md word by word"""
import difflib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ("1891-05-16", "1891-09-22", "1891-09-26", "1892-09-10")
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z\[\]]+")


def decode_word(w):
    alpha = "".join(ch for ch in w if ch.isalpha())
    L = len(alpha)
    out = []
    for ch in w:
        if ch.isalpha():
            p = KEY.get(f"{L}/{ch.lower()}", ch.lower())
            out.append(p.upper() if ch.isupper() else p)
        else:
            out.append(ch)
    return "".join(out)


def apply_cipher_span(s):
    return re.sub(r"[A-Za-z]+", lambda m: decode_word(m.group(0)), s)


def apply_line(s):
    parts = re.split(r"(\{[^}]*\})", s)
    return "".join(p[1:-1] if (p.startswith("{") and p.endswith("}")) else apply_cipher_span(p) for p in parts)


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
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z]", w)]


def alpha_only(s):
    return "".join(ch for ch in s if ch.isalpha())


def build():
    t = texts("transcription", "txt")
    files = {}
    pairs = "# model: en-modern\n# source: transcription_*.txt and key.tsv, word-length-indexed cipher letters (decode.py)\n"
    for k, v in t.items():
        files[f"decryption_{k}.txt"] = "# Output of key.tsv, not corrected.\n\n" + "\n".join(apply_line(l) for l in v) + "\n"
        pairs += f"# {k}\n"
        for w in words(v):
            aw = alpha_only(w).lower()
            L = len(aw)
            for ch in aw:
                tok = f"{L}/{ch}"
                if tok in KEY:
                    pairs += f"{tok}\t{KEY[tok]}\n"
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
        ex = u_cnt = eu_cnt = 0
        for x, y in zip(w, r):
            ax = alpha_only(x)
            dec_x = decode_word(ax)
            ay = alpha_only(y)
            u_cnt += len(ax)
            if "[" in y:
                holes.append((ax, dec_x.lower()))
                eu_cnt += sum(b.size for b in difflib.SequenceMatcher(None, dec_x.lower(), ay.lower()).get_matching_blocks())
            elif dec_x.lower() == ay.lower():
                ex += 1
                eu_cnt += len(ax)
            else:
                bad = True
                print(k, "not marked:", x, dec_x, y)
        if sorted(holes) != sorted([(c, o.lower()) for c, o in listed]):
            bad = True
            print(k, "slips.tsv does not match reading", sorted(listed), sorted(holes))
        tot_w += len(r); tot_ex += ex; tot_h += len(holes); tot_u += u_cnt; tot_eu += eu_cnt
        print(f"{k}: {len(r)} words; {ex} exact ({ex/len(r):.3f}); {len(holes)} print slip(s); {eu_cnt}/{u_cnt} units exact ({eu_cnt/u_cnt:.3f})")
    if len(T) > 1:
        print(f"TOTAL: {tot_w} words; {tot_ex} exact ({tot_ex/tot_w:.4f}); {tot_h} hole(s); {tot_eu}/{tot_u} units exact ({tot_eu/tot_u:.4f})")
    sys.exit(bad)
