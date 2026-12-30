"""Apply key.tsv (period-2 word-alternating shifts +1 / +2) to transcription_1890-12-05.txt.
Standard library only.

    python decode.py            writes decryption_1890-12-05.txt and validation.tsv
    python decode.py --check    rebuilds and compares both files, checks reading_1890-12-05.md"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ("1890-12-05",)
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z\[\]]+")
# Single fused-word boundary slip: zrqrccj fuses odd-phase zr (as) + even-phase qrccj (steel),
# advancing the logical word counter by 2 instead of 1 on that token.
FUSED_WORDS = {"zrqrccj"}


def apply_word(w, phase):
    out = []
    for ch in w:
        k = f"{phase}/{ch.lower()}"
        v = KEY.get(k, ch.lower())
        out.append(v.upper() if ch.isupper() else v)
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
    s = CLEAR_RE.sub(" ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z]", w)]


def word_phases(wlist):
    """Return list of (word, phase) where phase alternates 1, 2, 1, 2 across logical words.
    A fused 2-word token (missing space) uses its starting phase mechanically and advances
    the logical word counter by 2."""
    out = []
    idx = 0
    for w in wlist:
        phase = 1 if (idx % 2 == 0) else 2
        out.append((w, phase))
        idx += 2 if w.lower() in FUSED_WORDS else 1
    return out


def apply_lines(lines):
    # Track word index across lines while preserving clear {...} spans and punctuation
    idx = 0
    out_lines = []
    for line in lines:
        parts = re.split(r"(\{[^}]*\})", line)
        res = []
        for p in parts:
            if p.startswith("{") and p.endswith("}"):
                res.append(p[1:-1])
            else:
                def repl(m):
                    nonlocal idx
                    w = m.group(0)
                    phase = 1 if (idx % 2 == 0) else 2
                    idx += 2 if w.lower() in FUSED_WORDS else 1
                    return apply_word(w, phase)
                res.append(re.sub(r"[A-Za-z]+", repl, p))
        out_lines.append("".join(res))
    return out_lines


def build():
    t = texts("transcription", "txt")
    files = {}
    pairs = "# model: en-modern\n# source: transcription_1890-12-05.txt and key.tsv, phase-tagged cipher letters (decode.py)\n"
    for k, v in t.items():
        files[f"decryption_{k}.txt"] = "# Output of key.tsv, not corrected.\n\n" + "\n".join(apply_lines(v)) + "\n"
        pairs += f"# {k}\n"
        for w, phase in word_phases(words(v)):
            if w.lower() in FUSED_WORDS:
                # Fused word is a word-boundary slip; mark its letters unread (?) in validation.tsv
                # so no manual split is introduced into the statistical validation input.
                for ch in w.lower():
                    pairs += f"{phase}/{ch}\t?\n"
            else:
                for ch in w.lower():
                    tok = f"{phase}/{ch}"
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
    for k, v in T.items():
        wp = word_phases(words(v))
        r = words(R[k])
        if len(wp) != len(r):
            bad = True
            print(k, "word counts differ", len(wp), len(r))
        listed = [(s[1], s[2]) for s in slips if s[0] == k]
        holes = []
        ex = 0
        tot_ch = 0
        ex_ch = 0
        for (x, phase), y in zip(wp, r):
            dec_x = apply_word(x, phase)
            clean_y = y.replace("[", "").replace("]", "")
            for c1, c2 in zip(re.sub(r"[^a-z]", "", dec_x.lower()), re.sub(r"[^a-z]", "", clean_y.lower())):
                tot_ch += 1
                if c1 == c2:
                    ex_ch += 1
            if "[" in y:
                holes.append((x, dec_x.lower()))
            elif dec_x.lower() == y.lower():
                ex += 1
            else:
                bad = True
                print(k, "not marked:", x, dec_x, y)
        if sorted(holes) != sorted([(c, o.lower()) for c, o in listed]):
            bad = True
            print(k, "slips.tsv does not match reading", sorted(listed), sorted(holes))
        print(f"{k}: {len(r)} words; {ex} exact ({ex/len(r):.3f}); {len(holes)} print slip(s); {ex_ch}/{tot_ch} positional letters exact ({ex_ch/tot_ch:.3f})")
    sys.exit(bad)
