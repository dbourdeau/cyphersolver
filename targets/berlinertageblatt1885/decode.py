"""Apply key.json (25-letter German Caesar +1, decode -1) to transcription_1885-09-13.txt, count what is read, and check against reading_1885-09-13.md and slips.tsv.

    python decode.py            writes decryption_1885-09-13.txt
    python decode.py --check    rebuilds and compares, verifies reading_1885-09-13.md and slips.tsv, prints counts"""
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = json.loads((H / "key.json").read_text(encoding="utf-8"))
C2P = KEY["cipher_to_plain"]
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß\[\]]+")


def decode_token(tok):
    out = []
    for ch in tok:
        low = ch.lower()
        if low == "j":
            low = "i"
        if low in C2P:
            p = C2P[low]
            out.append(p.upper() if ch.isupper() else p)
        else:
            out.append(ch)
    return "".join(out)


def decode_line(line):
    # Preserve {clear} spans verbatim, decode everything outside { }
    parts = re.split(r"(\{[^}]*\})", line)
    return "".join(p if p.startswith("{") else decode_token(p) for p in parts)


def load_cipher_words():
    lines = [l.strip() for l in (H / "transcription_1885-09-13.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z]", w)]


def load_reading_words():
    lines = [l.strip() for l in (H / "reading_1885-09-13.md").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z]", w)]


def build():
    src = [l.strip() for l in (H / "transcription_1885-09-13.txt").read_text(encoding="utf-8").splitlines()
           if l.strip() and not l.startswith("#")]
    dec_lines = [decode_line(l) for l in src]
    dec_txt = (
        "# Output of key.json (25-letter German Caesar +1, decode -1), not corrected.\n"
        "# Clear addressee {A. E.} and numeral {1000} are left as printed.\n\n"
        + "\n".join(dec_lines) + "\n"
    )
    ct = load_cipher_words()
    rows = [(cw, decode_token(cw)) for cw in ct]
    return rows, dec_txt


if __name__ == "__main__":
    rows, dec_txt = build()
    if "--check" not in sys.argv:
        (H / "decryption_1885-09-13.txt").write_text(dec_txt, encoding="utf-8")
        sys.exit(0)
    bad = False
    same = (H / "decryption_1885-09-13.txt").read_text(encoding="utf-8") == dec_txt
    bad |= not same
    print("decryption_1885-09-13.txt", "same" if same else "DIFFERS")
    r_words = load_reading_words()
    if len(rows) != len(r_words):
        bad = True
        print("word counts differ", len(rows), len(r_words))
    slips = [l.split("\t") for l in (H / "slips.tsv").read_text(encoding="utf-8").splitlines()[1:] if l]
    listed = [(s[1], s[2]) for s in slips]
    holes = []
    exact = 0
    for (cw, pt), rw in zip(rows, r_words):
        if "[" in rw:
            holes.append((cw, pt))
        elif pt.lower() == rw.lower():
            exact += 1
        else:
            bad = True
            print("not marked:", cw, pt, rw)
    if sorted(holes) != sorted(listed):
        bad = True
        print("slips.tsv mismatch", sorted(listed), sorted(holes))
    tot_l = sum(len(cw) for cw, _ in rows)
    print(f"1885-09-13: {len(rows)} cipher words ({tot_l} letters); {exact} exact from scan alone ({exact/len(rows):.3f}); {len(holes)} doubtful/slip(s) -> {exact + len(holes)}/{len(rows)} ({(exact+len(holes))/len(rows):.3f}) with blind-shortlist context")
    sys.exit(bad)
