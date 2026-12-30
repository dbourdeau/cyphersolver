"""Apply key.tsv and phases.tsv to transcription_1892-09-03.txt for standard1892nov1.
Standard library only.

    python decode.py            writes decryption_1892-09-03.txt and validation.tsv
    python decode.py --check    rebuilds and compares both files, checks reading_1892-09-03.md"""
import difflib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ("1892-09-03",)
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
PHASES = [int(l.split("\t")[2]) for l in (H / "phases.tsv").read_text(encoding="utf-8").splitlines()[1:] if l]
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z\[\]]+")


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
    assert len(wlist) == len(PHASES), f"Expected {len(PHASES)} words, got {len(wlist)}"
    return list(zip(wlist, PHASES))


def apply_lines(lines):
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
                    phase = PHASES[idx]
                    idx += 1
                    return apply_word(w, phase)
                res.append(re.sub(r"[A-Za-z]+", repl, p))
        out_lines.append("".join(res))
    return out_lines


def build():
    t = texts("transcription", "txt")
    files = {}
    pairs = "# model: en-modern\n# source: transcription_1892-09-03.txt, key.tsv, and phases.tsv, phase-tagged cipher letters (decode.py)\n"
    for k, v in t.items():
        files[f"decryption_{k}.txt"] = "# Output of key.tsv, not corrected.\n\n" + "\n".join(apply_lines(v)) + "\n"
        pairs += f"# {k}\n"
        for w, phase in word_phases(words(v)):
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
        tot_u = 0
        ex_u = 0
        for (x, phase), y in zip(wp, r):
            dec_x = apply_word(x, phase)
            tot_u += len(x)
            if "[" in y:
                holes.append((x, dec_x.lower()))
                clean_y = y.replace("[", "").replace("]", "").lower()
                ex_u += sum(b.size for b in difflib.SequenceMatcher(None, dec_x.lower(), clean_y).get_matching_blocks())
            elif dec_x.lower() == y.lower():
                ex += 1
                ex_u += len(x)
            else:
                bad = True
                print(k, "not marked:", x, dec_x, y)
        if sorted(holes) != sorted([(c, o.lower()) for c, o in listed]):
            bad = True
            print(k, "slips.tsv does not match reading", sorted(listed), sorted(holes))
        print(f"{k}: {len(r)} words; {ex} exact ({ex/len(r):.3f}); {len(holes)} print slip(s); {ex_u}/{tot_u} units exact ({ex_u/tot_u:.3f})")
    sys.exit(bad)
