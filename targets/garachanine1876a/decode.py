#!/usr/bin/env python3
"""Mechanically apply key.tsv to every cipher word {...} in the transcription files."""
import pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
DOCS = ['180517', '180548']

def load_key():
    key = {}
    for line in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        key[p[0].strip()] = p[1].strip()
    return key

def tokenize_word(w):
    toks = []
    i = 0
    while i < len(w):
        ch = w[i]
        if ch == "?":
            toks.append(("?", False))
            i += 1
        elif ch.isalpha():
            tok = ch.lower()
            up = ch.isupper()
            if i + 1 < len(w) and w[i + 1] in "1234":
                tok += w[i + 1]
                i += 2
            else:
                i += 1
            toks.append((tok, up))
        else:
            toks.append((ch, False))
            i += 1
    return toks

def decode_word(w, key):
    out = []
    n = 0
    for tok, up in tokenize_word(w):
        if tok == "?":
            out.append("?")
            n += 1
        elif tok[0].isalpha():
            n += 1
            p = key.get(tok, "?")
            out.append(p.upper() if up and p != "?" else p)
        else:
            out.append(tok)
    return "".join(out), n

def decode_doc(text, key):
    n_words = 0
    n_toks = 0
    def repl(m):
        nonlocal n_words, n_toks
        d, n = decode_word(m.group(1), key)
        n_words += 1
        n_toks += n
        return "[" + d + "]"
    out = re.sub(r"\{([^{}]+)\}", repl, text)
    return out, n_words, n_toks

if __name__ == "__main__":
    key = load_key()
    for doc in DOCS:
        tr = (H / f"transcription_{doc}.txt").read_text(encoding="utf-8")
        dec, nw, nt = decode_doc(tr, key)
        print(f"{doc}: {nw} cipher words, {nt} cipher tokens")
