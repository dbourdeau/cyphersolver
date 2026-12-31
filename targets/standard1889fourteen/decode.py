"""Apply key.tsv to transcription_*.txt for standard1889fourteen, count exact words/units, and check files.
Standard library only.

    python decode.py            writes decryption_*.txt and validation.tsv
    python decode.py --check    rebuilds and compares all files, checks reading_*.md word by word"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1889-06-04', '1889-06-20', '1889-06-24', '1889-06-28', '1889-07-09', '1889-07-13', '1889-12-04')
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z\?\[\]]+")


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
    # Trailing '?' after a multi-letter word (e.g. tuboebse? / standard?) is sentence punctuation, not an illegible glyph (?t, b?e).
    s = re.sub(r"(?<=[A-Za-z]{2})\?(?=\s|$)", " ", s)
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z\?]", w)]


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
                elif ch == "?":
                    pairs += "?\t?\n"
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
    tot_w = tot_ex = tot_holes = tot_ch = tot_exch = 0
    for k, v in T.items():
        a, r = words(v), words(R[k])
        if len(a) != len(r):
            bad = True
            print(k, "word counts differ", len(a), len(r))
        listed = [(s[1], s[2].lower()) for s in slips if s[0] == k]
        holes = []
        ex = 0
        c_tot = 0
        c_ex = 0
        for x, y in zip(a, r):
            dec_x = apply_cipher(x)
            clean_y = y.replace("[", "").replace("]", "")
            dx = re.sub(r"[^a-z\?]", "", dec_x.lower())
            cy = re.sub(r"[^a-z]", "", clean_y.lower())
            c_tot += max(len(dx), len(cy))
            for c1, c2 in zip(dx, cy):
                if c1 == c2:
                    c_ex += 1
            if "[" in y:
                holes.append((x, dec_x.lower()))
            elif dec_x.lower() == y.lower():
                ex += 1
            else:
                bad = True
                print(k, "not marked:", x, dec_x, y)
        if sorted(holes) != sorted(listed):
            bad = True
            print(k, "slips.tsv does not match reading", sorted(listed), sorted(holes))
        tot_w += len(r); tot_ex += ex; tot_holes += len(holes); tot_ch += c_tot; tot_exch += c_ex
        print(f"{k}: {len(r)} words; {ex} exact ({ex/len(r):.3f}); {len(holes)} hole(s); {c_ex}/{c_tot} positional letters ({c_ex/c_tot:.3f})")
    if len(DATES) > 1:
        print(f"TOTAL: {tot_w} words; {tot_ex} exact ({tot_ex/tot_w:.3f}); {tot_holes} hole(s); {tot_exch}/{tot_ch} positional letters ({tot_exch/tot_ch:.3f})")
    sys.exit(bad)
