#!/usr/bin/env python3
"""Apply f. 14r key (key.tsv) to transcription.txt and check counts against words.tsv.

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
            if ch in key:
                out.append(key[ch].upper())
            else:
                out.append(ch)
            i += 1
    return "".join(out)


def decode_word(line_str, key):
    return "".join(decode_token(t, key) for t in line_str.split())


def load_transcription():
    entries = []
    cur = None
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("@ f. "):
            cur = s[5:].strip()
        elif cur:
            entries.append((cur, s))
    return entries


def norm(s):
    return re.sub(r"[^a-z?]", "", s.lower().replace("v", "u").replace("j", "i"))


def main():
    key = load_key()
    entries = load_transcription()
    out_lines = ["# Mechanical output of f. 14r key (key.tsv) on transcription.txt (cipher vowels in CAPITALS; plain letters/expansions in lowercase)."]
    cur = None
    decoded = []
    for fol, toks in entries:
        if fol != cur:
            out_lines.append(f"\n@ f. {fol}")
            cur = fol
        dec = decode_word(toks, key)
        out_lines.append(dec)
        decoded.append((fol, toks, dec))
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

    total_w = total_h = cipher_signs = glossed_n = unglossed_n = 0
    for (fol, toks, dec), r in zip(decoded, rows):
        wid, r_fol, r_toks, r_dec, r_read, r_n, r_h, r_gl = r[:8]
        if (fol, toks, dec) != (r_fol, r_toks, r_dec):
            print(f"mismatch at {wid}: {(fol, toks, dec)} vs {(r_fol, r_toks, r_dec)}")
            bad = True
        n, h = int(r_n), int(r_h)
        total_w += n
        total_h += h
        if r_gl:
            glossed_n += n
        else:
            unglossed_n += n
        cipher_signs += sum(1 for ch in toks.split() if ch in key)
        if h == 0 and norm(dec) != norm(r_read):
            print(f"unmarked diff at {wid}: dec={dec} read={r_read}")
            bad = True

    frac = (total_w - total_h) / total_w
    print(f"all: {total_w} cipher words ({glossed_n} glossed, {unglossed_n} unglossed), {cipher_signs} vowel cipher signs, {total_h} strict holes, {total_w - total_h}/{total_w} ({frac:.3f})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
