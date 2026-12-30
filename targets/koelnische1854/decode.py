"""Apply key.json (25-letter German Caesar +1, decode -1) to transcription_1854-11-06.txt, count what is read, and check against reading_1854-11-06.md.

    python decode.py            writes decryption_1854-11-06.txt
    python decode.py --check    rebuilds and compares, verifies reading_1854-11-06.md, prints counts"""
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
    parts = re.split(r"(\{[^}]*\})", line)
    return "".join(p if p.startswith("{") else decode_token(p) for p in parts)


def load_cipher_words():
    lines = [l.strip() for l in (H / "transcription_1854-11-06.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z]", w)]


def load_reading_words():
    lines = [l.strip() for l in (H / "reading_1854-11-06.md").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return [w for w in WORD_RE.findall(s) if re.search(r"[A-Za-z]", w)]


def build():
    src = [l.strip() for l in (H / "transcription_1854-11-06.txt").read_text(encoding="utf-8").splitlines()
           if l.strip() and not l.startswith("#")]
    dec_lines = [decode_line(l) for l in src]
    dec_txt = (
        "# Output of key.json (25-letter German Caesar +1, decode -1), not corrected.\n"
        "# Clear addressee initial {G.} is left as printed.\n\n"
        + "\n".join(dec_lines) + "\n"
    )
    ct = load_cipher_words()
    rows = [(cw, decode_token(cw)) for cw in ct]
    return rows, dec_txt


if __name__ == "__main__":
    rows, dec_txt = build()
    if "--check" not in sys.argv:
        (H / "decryption_1854-11-06.txt").write_text(dec_txt, encoding="utf-8")
        sys.exit(0)
    bad = False
    same = (H / "decryption_1854-11-06.txt").read_text(encoding="utf-8") == dec_txt
    bad |= not same
    print("decryption_1854-11-06.txt", "same" if same else "DIFFERS")
    r_words = load_reading_words()
    if len(rows) != len(r_words):
        bad = True
        print("word counts differ", len(rows), len(r_words))
    exact = 0
    for (cw, pt), rw in zip(rows, r_words):
        if pt.lower() == rw.lower():
            exact += 1
        else:
            bad = True
            print("differs:", cw, pt, rw)
    tot_l = sum(len(cw) for cw, _ in rows)
    print(f"1854-11-06: {len(rows)} cipher words ({tot_l} letters); {exact} exact ({exact/len(rows):.3f}); 0 holes")
    sys.exit(bad)
