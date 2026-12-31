"""Apply key.tsv to transcription.txt for saale1878, count what is read, and check all files.

    python decode.py            writes decryption.txt and validation.tsv
    python decode.py --check    rebuilds and compares both, checks reading.md, prints counts"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
TOK_RE = re.compile(r"\d+")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß\[\]]+")


def load_body(filename):
    lines = [l.strip() for l in (H / filename).read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return " ".join(lines)


def cipher_chunks():
    body = load_body("transcription.txt")
    out = []
    pos = 0
    for m in re.finditer(r"\{[^}]*\}", body):
        pre = body[pos:m.start()]
        for ch in pre.split(","):
            toks = TOK_RE.findall(ch)
            if toks:
                out.append((False, toks, "".join(KEY.get(t, t) for t in toks)))
        out.append((True, [m.group(0)], m.group(0)))
        pos = m.end()
    tail = body[pos:]
    for ch in tail.split(","):
        toks = TOK_RE.findall(ch)
        if toks:
            out.append((False, toks, "".join(KEY.get(t, t) for t in toks)))
    return out


def reading_words():
    body = load_body("reading.md")
    body_nc = re.sub(r"\{[^}]*\}", " ", body)
    return [w for w in WORD_RE.findall(body_nc) if re.search(r"[A-Za-zÄÖÜäöüß]", w)]


def build():
    chunks = cipher_chunks()
    dec_parts = []
    pairs = "# model: de-modern\n# source: transcription.txt and key.tsv, cipher number tokens only (decode.py)\n"
    for is_clear, toks, dec in chunks:
        dec_parts.append(dec)
        if not is_clear:
            for t in toks:
                if t in KEY:
                    pairs += f"{t}\t{KEY[t]}\n"
    dec_txt = "# Output of key.tsv, not corrected. Clear numeral in { } is left as printed.\n\n" + ", ".join(dec_parts) + ".\n"
    return dec_txt, pairs


def main():
    dec_txt, pairs = build()
    check = "--check" in sys.argv
    if check:
        if (H / "decryption.txt").read_text(encoding="utf-8") != dec_txt:
            sys.exit("MISMATCH: decryption.txt")
        if (H / "validation.tsv").read_text(encoding="utf-8") != pairs:
            sys.exit("MISMATCH: validation.tsv")
    else:
        (H / "decryption.txt").write_text(dec_txt, encoding="utf-8")
        (H / "validation.tsv").write_text(pairs, encoding="utf-8")

    chunks = cipher_chunks()
    c_toks = [t for is_c, toks, _ in chunks if not is_c for t in toks]
    r_words = reading_words()
    exact_w = sum(1 for w in r_words if "[" not in w)
    holes_w = len(r_words) - exact_w
    # Also check letter stream alignment against reading.md (stripping [ ] insertions)
    dec_stream = "".join(dec for is_c, _, dec in chunks if not is_c)
    rd_bare = re.sub(r"\[[^\]]*\]", "", "".join(r_words)).lower()
    rd_bare = re.sub(r"[^a-z]", "", rd_bare)
    if dec_stream != rd_bare:
        sys.exit(f"MISMATCH stream:\n  dec={dec_stream}\n  rd ={rd_bare}")
    print(f"saale1878: {exact_w}/{len(r_words)} cipher words ({exact_w/len(r_words)*100:.2f}%, {holes_w} hole), {len(c_toks)}/{len(c_toks)} cipher tokens (100.0%)")
    if check:
        print("OK: decryption.txt, validation.tsv, and reading.md all match key.tsv.")


if __name__ == "__main__":
    main()
