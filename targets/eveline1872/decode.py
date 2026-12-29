"""Apply key.json (5-column vertical word transposition + Fraktur-digraph word reversal) to transcription_1872-04-06.txt, count what is read, and check against reading_1872-04-06.md.

    python decode.py            writes decryption_1872-04-06.txt
    python decode.py --check    rebuilds and compares, verifies reading_1872-04-06.md and slips.tsv, prints counts"""
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = json.loads((H / "key.json").read_text(encoding="utf-8"))
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüßſ\[\]]+")


def load_cipher_words():
    lines = [l.strip() for l in (H / "transcription_1872-04-06.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-zÄÖÜäöüßſ]", w)]


def load_reading_words():
    lines = [l.strip() for l in (H / "reading_1872-04-06.md").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-zÄÖÜäöüßſ]", w)]


def rev_word(w):
    units = re.findall(r"ch|ck|ſt|ſſ|ei|ie|.", w.lower())
    return "".join(units[::-1]).replace("ſ", "s")


def untranspose(ct_words):
    heights = KEY["column_heights"]
    W = KEY["columns"]
    pos = [(c, r) for r in range(max(heights)) for c in range(W) if r < heights[c]]
    assert len(pos) == len(ct_words), (len(pos), len(ct_words))
    grid = [[None] * heights[c] for c in range(W)]
    for w, (c, r) in zip(ct_words, pos):
        grid[c][r] = w
    return [(c + 1, r + 1, grid[c][r], rev_word(grid[c][r])) for c in range(W) for r in range(heights[c])]


def build():
    ct = load_cipher_words()
    dec_rows = untranspose(ct)
    cols = []
    for c in range(1, KEY["columns"] + 1):
        cols.append(" ".join(pt for cc, rr, cw, pt in dec_rows if cc == c))
    dec_txt = (
        "# Output of key.json (5-column vertical word transposition [8,8,7,8,7] + digraph-preserving word reversal), not corrected.\n"
        "# Clear heading {Eveline.} and signature {Allan.} are left as printed.\n\n"
        "{Eveline.}\n" + "\n".join(cols) + "\n{Allan.}\n"
    )
    return dec_rows, dec_txt


if __name__ == "__main__":
    dec_rows, dec_txt = build()
    if "--check" not in sys.argv:
        with open(H / "decryption_1872-04-06.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(dec_txt)
        sys.exit()
    bad = False
    same = (H / "decryption_1872-04-06.txt").read_text(encoding="utf-8") == dec_txt
    bad |= not same
    print("decryption_1872-04-06.txt", "same" if same else "DIFFERS")
    r_words = load_reading_words()
    if len(dec_rows) != len(r_words):
        bad = True
        print("word counts differ", len(dec_rows), len(r_words))
    slips = [l.split("\t") for l in (H / "slips.tsv").read_text(encoding="utf-8").splitlines()[1:] if l]
    listed = [(s[1], s[2]) for s in slips]
    holes = []
    exact = 0
    for (c, r, cw, pt), rw in zip(dec_rows, r_words):
        if "[" in rw:
            holes.append((cw, pt))
        elif pt == rw.lower():
            exact += 1
        else:
            bad = True
            print("not marked:", cw, pt, rw)
    if sorted(holes) != sorted(listed):
        bad = True
        print("slips.tsv mismatch", sorted(listed), sorted(holes))
    print(f"1872-04-06: {len(r_words)} words; {exact} exact from key.json ({exact/len(r_words):.3f}); {len(holes)} hole(s)")
    sys.exit(bad)
