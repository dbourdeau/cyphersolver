"""Apply key.json (5-column vertical word transposition + Fraktur consonant-ligature word reversal) to all three Eveline/Allan notices, count what is read, and check against reading_*.md and slips.tsv.

    python decode.py            writes decryption_*.txt for all three notices
    python decode.py --check    rebuilds and compares, verifies reading_*.md and slips.tsv, prints counts"""
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = json.loads((H / "key.json").read_text(encoding="utf-8"))
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüßſ\[\]]+")
NOTICES = ["1872-04-06", "1872-04-09", "1872-04-13"]


def load_cipher_tokens(notice):
    lines = [l.strip() for l in (H / f"transcription_{notice}.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    # Preserve trailing punctuation for exact slip matching on dotted tokens
    raw = [tok for tok in s.split() if re.search(r"[A-Za-zÄÖÜäöüßſ]", tok)]
    return raw


def load_reading_words(notice):
    lines = [l.strip() for l in (H / f"reading_{notice}.md").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-zÄÖÜäöüßſ]", w)]


def rev_word(w):
    m = re.match(r"^([^A-Za-zÄÖÜäöüßſ]*)([A-Za-zÄÖÜäöüßſ]+)([^A-Za-zÄÖÜäöüßſ]*)$", w)
    if not m:
        return w
    pre, core, post = m.groups()
    units = re.findall(r"ch|ck|ſt|ſſ|.", core.lower())
    return pre + "".join(units[::-1]).replace("ſ", "s") + post


def strip_punct(w):
    return re.sub(r"[^A-Za-zÄÖÜäöüßſ\[\]]", "", w)


def untranspose(notice, ct_tokens=None):
    if ct_tokens is None:
        ct_tokens = load_cipher_tokens(notice)
    spec = KEY["notices"][notice]
    skips = set(spec.get("dittography_skip_indices", []))
    skipped = [(i, ct_tokens[i]) for i in sorted(skips)]
    kept = [tok for i, tok in enumerate(ct_tokens) if i not in skips]
    heights = spec["column_heights"]
    W = KEY["columns"]
    pos = [(c, r) for r in range(max(heights)) for c in range(W) if r < heights[c]]
    assert len(pos) == len(kept), (notice, len(pos), len(kept))
    grid = [[None] * heights[c] for c in range(W)]
    for w, (c, r) in zip(kept, pos):
        grid[c][r] = w
    rows = [(c + 1, r + 1, grid[c][r], rev_word(grid[c][r])) for c in range(W) for r in range(heights[c])]
    return rows, skipped


def build_notice(notice):
    rows, skipped = untranspose(notice)
    spec = KEY["notices"][notice]
    cols = []
    for c in range(1, KEY["columns"] + 1):
        cols.append(" ".join(pt for cc, rr, cw, pt in rows if cc == c))
    skip_note = ""
    if skipped:
        skip_note = f"# Skipped dittographic token(s) per key.json: {', '.join(f'idx {i} ({w})' for i, w in skipped)}\n"
    dec_txt = (
        f"# Output of key.json (5-column vertical word transposition {spec['column_heights']} + Fraktur consonant-ligature word reversal), not corrected.\n"
        + skip_note
        + "# Clear heading, notice number, and signature are left as printed.\n\n"
        + "{Eveline.}\n" + "\n".join(cols) + "\n{Allan.}\n"
    )
    return rows, skipped, dec_txt


if __name__ == "__main__":
    if "--check" not in sys.argv:
        for n in NOTICES:
            _, _, dec_txt = build_notice(n)
            with open(H / f"decryption_{n}.txt", "w", encoding="utf-8", newline="\n") as f:
                f.write(dec_txt)
        sys.exit(0)

    bad = False
    slips_all = [l.split("\t") for l in (H / "slips.tsv").read_text(encoding="utf-8").splitlines()[1:] if l]
    tot_grid = tot_printed = tot_exact = tot_holes = 0

    for n in NOTICES:
        rows, skipped, dec_txt = build_notice(n)
        same = (H / f"decryption_{n}.txt").read_text(encoding="utf-8") == dec_txt
        bad |= not same
        print(f"decryption_{n}.txt", "same" if same else "DIFFERS")
        r_words = load_reading_words(n)
        if len(rows) != len(r_words):
            bad = True
            print(f"{n}: word counts differ", len(rows), len(r_words))
        listed = [(s[1], s[2]) for s in slips_all if s[0] == n]
        holes = [(w, "(skipped)") for _, w in skipped]
        exact = 0
        for (c, r, cw, pt), rw in zip(rows, r_words):
            pt_clean = strip_punct(pt)
            if "[" in rw:
                # match slips.tsv printed token (with or without punct)
                if any(l[0] == cw for l in listed):
                    holes.append((cw, pt))
                else:
                    holes.append((strip_punct(cw), pt_clean))
            elif pt_clean == rw.lower():
                exact += 1
            else:
                bad = True
                print(f"{n}: not marked:", cw, pt, rw)
        if sorted(holes) != sorted(listed):
            bad = True
            print(f"{n}: slips.tsv mismatch\n  listed={sorted(listed)}\n  holes ={sorted(holes)}")
        printed = len(rows) + len(skipped)
        tot_grid += len(rows)
        tot_printed += printed
        tot_exact += exact
        tot_holes += len(holes)
        print(f"{n}: {len(rows)} grid words ({printed} printed); {exact} exact ({exact/len(rows):.3f} grid, {exact/printed:.3f} printed); {len(holes)} slip(s)")

    print(f"TOTAL: {tot_grid} grid words ({tot_printed} printed); {tot_exact} exact ({tot_exact/tot_grid:.3f} grid, {tot_exact/tot_printed:.3f} printed); {tot_holes} slip(s)")
    sys.exit(bad)
