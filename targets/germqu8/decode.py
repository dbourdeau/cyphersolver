#!/usr/bin/env python3
"""Apply key.tsv to transcription.txt and check counts against words.tsv.

    python3 decode.py           writes decryption.txt (mechanical key output, unedited)
    python3 decode.py --check   verifies decryption.txt and words.tsv
"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            cols = line.split("\t")
            key[cols[0]] = cols[1]
    return key


def decode_token(tok, key):
    out = []
    i = 0
    while i < len(tok):
        if tok[i] == "(":
            j = tok.index(")", i)
            out.append(tok[i + 1 : j])
            i = j + 1
        else:
            ch = tok[i]
            out.append(key[ch].upper() if ch in key else ch)
            i += 1
    return "".join(out)


def load_transcription():
    entries = []
    cur = None
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("@ "):
            cur = s[2:].strip()
        elif cur:
            entries.append((cur, s))
    return entries


def norm(s):
    return re.sub(r"[^a-z?]", "", s.lower().replace("v", "u").replace("j", "i"))


def main():
    key = load_key()
    entries = load_transcription()
    out_lines = ["# Mechanical output of key.tsv on transcription.txt (vowel digits in CAPITALS; plain letters/expansions in lowercase)."]
    cur = None
    decoded = []
    for loc, toks in entries:
        if loc != cur:
            out_lines.append(f"\n@ {loc}")
            cur = loc
        dec = "".join(decode_token(t, key) for t in toks.split())
        out_lines.append(dec)
        decoded.append((loc, toks, dec))
    out_text = "\n".join(out_lines) + "\n"
    dec_path = HERE / "decryption.txt"
    if "--check" not in sys.argv:
        dec_path.write_text(out_text, encoding="utf-8")
        return

    bad = False
    if dec_path.read_text(encoding="utf-8") != out_text:
        print("decryption.txt DIFFERS")
        bad = True
    else:
        print("decryption.txt same")

    rows = [l.split("\t") for l in (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    if len(rows) != len(decoded):
        print(f"row count differs: words.tsv={len(rows)} transcription={len(decoded)}")
        sys.exit(1)

    total_words = 0
    total_holes = 0
    total_digits = 0
    for (loc, toks, dec), r in zip(decoded, rows):
        wid, r_loc, r_toks, r_dec, r_read, r_n, r_h = r[:7]
        if (loc, toks, dec) != (r_loc, r_toks, r_dec):
            print(f"mismatch at {wid}: got {(loc, toks, dec)} vs {(r_loc, r_toks, r_dec)}")
            bad = True
        n, h = int(r_n), int(r_h)
        total_words += n
        total_holes += h
        total_digits += sum(1 for ch in toks if ch in key)
        if h == 0 and norm(dec) != norm(r_read):
            print(f"unmarked difference at {wid}: dec={dec} vs read={r_read}")
            bad = True

    frac = (total_words - total_holes) / total_words
    print(f"all: {total_words} cipher words, {total_digits} vowel digits, {total_holes} strict holes, {total_words - total_holes}/{total_words} ({frac:.3f})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
