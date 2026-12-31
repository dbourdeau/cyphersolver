"""Apply key.tsv to all five transcription_<date>.txt files for koelnische1868, count what is read, and check all files.

    python decode.py            writes decryption_<date>.txt and validation.tsv
    python decode.py --check    rebuilds and compares all files, checks reading_<date>.md, prints counts"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1868-02-20", "1868-02-28", "1869-02-27", "1871-02-25", "1871-05-10"]
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
TOK_RE = re.compile(r"\d+")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß\[\]\?]+")


def load_body(filename):
    lines = [l.strip() for l in (H / filename).read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return " ".join(lines)


def parse_doc_segments(did):
    body = load_body(f"transcription_{did}.txt")
    out = []
    pos = 0
    for m in re.finditer(r"\{[^}]*\}", body):
        pre = body[pos:m.start()]
        for chunk in re.split(r"[—;]", pre):
            toks = TOK_RE.findall(chunk)
            if toks:
                out.append((False, toks, "".join(KEY.get(t, t) for t in toks)))
        out.append((True, [m.group(0)], m.group(0)))
        pos = m.end()
    tail = body[pos:]
    for chunk in re.split(r"[—;]", tail):
        toks = TOK_RE.findall(chunk)
        if toks:
            out.append((False, toks, "".join(KEY.get(t, t) for t in toks)))
    return out


def reading_cipher_words(did):
    body = load_body(f"reading_{did}.md")
    body_nc = re.sub(r"\{[^}]*\}", " ", body)
    return [w for w in WORD_RE.findall(body_nc) if re.search(r"[A-Za-zÄÖÜäöüß]", w)]


def build_all():
    dec_files = {}
    pairs = "# model: de-modern\n# source: transcription_<date>.txt and key.tsv, cipher number tokens only (decode.py)\n"
    for did in DOCS:
        segs = parse_doc_segments(did)
        parts = []
        for is_clear, toks, dec in segs:
            parts.append(dec)
            if not is_clear:
                for t in toks:
                    if t in KEY:
                        pairs += f"{t}\t{KEY[t]}\n"
        dec_files[f"decryption_{did}.txt"] = (
            f"# Output of key.tsv for {did}, not corrected. Clear framing in {{ }} is left as printed.\n\n"
            + " ".join(parts) + "\n"
        )
    return dec_files, pairs


def main():
    dec_files, pairs = build_all()
    check = "--check" in sys.argv
    for fn, content in dec_files.items():
        p = H / fn
        if check:
            if p.read_text(encoding="utf-8") != content:
                sys.exit(f"MISMATCH: {fn}")
        else:
            p.write_text(content, encoding="utf-8")
    vp = H / "validation.tsv"
    if check:
        if vp.read_text(encoding="utf-8") != pairs:
            sys.exit("MISMATCH: validation.tsv")
    else:
        vp.write_text(pairs, encoding="utf-8")

    tot_w = tot_exact = tot_toks = 0
    for did in DOCS:
        segs = parse_doc_segments(did)
        c_words = [dec for is_c, _, dec in segs if not is_c]
        c_toks = [t for is_c, ts, _ in segs if not is_c for t in ts]
        r_words = reading_cipher_words(did)
        if len(c_words) != len(r_words):
            sys.exit(f"MISMATCH word count in {did}: dec={c_words} vs rd={r_words}")
        exact = 0
        for cw, rw in zip(c_words, r_words):
            if "[" not in rw:
                if cw.lower() != rw.lower():
                    sys.exit(f"MISMATCH in {did}: dec={cw} vs rd={rw}")
                exact += 1
        tot_w += len(r_words)
        tot_exact += exact
        tot_toks += len(c_toks)
        print(f"  {did}: {exact}/{len(r_words)} cipher words ({exact/len(r_words)*100:.1f}%), {len(c_toks)} cipher tokens")
    print(f"koelnische1868 total: {tot_exact}/{tot_w} cipher words ({tot_exact/tot_w*100:.2f}%), {tot_toks} cipher tokens")
    if check:
        print("OK: all decryption files, validation.tsv, and reading files match key.tsv.")


if __name__ == "__main__":
    main()
