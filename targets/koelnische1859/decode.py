"""Apply key.tsv to the 13 distinct Kölnische Zeitung Nov 1859 - Oct 1860 transcriptions,
count what is read, and check all files against each other.

    python decode.py            writes decryption_<date>.txt and validation.tsv
    python decode.py --check    rebuilds and compares both, checks reading_<date>.md, prints counts"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ("1859-11-16", "1859-12-01", "1860-01-01", "1860-02-01", "1860-03-01", "1860-04-01", "1860-05-01", "1860-06-01", "1860-07-01", "1860-07-12", "1860-07-22", "1860-09-01", "1860-10-02")
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
TOK_RE = re.compile(r"\d+")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß\[\]]+")


def load_body(kind, ext, d):
    lines = [l.strip() for l in (H / f"{kind}_{d}.{ext}").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return " ".join(lines)


def split_segments(body):
    out = []
    pos = 0
    for m in re.finditer(r"\{[^}]*\}", body):
        if m.start() > pos:
            out.append((False, body[pos:m.start()]))
        out.append((True, m.group(0)))
        pos = m.end()
    if pos < len(body):
        out.append((False, body[pos:]))
    return out


def cipher_words(d):
    body = load_body("transcription", "txt", d)
    # Handle special inline clear letter {Z} inside vier{Z}ehnjaehr on 1860-07-22 by splitting on clear spans except inline {Z}
    # Actually split cleanly into cipher runs separated by clear spans or em-dashes:
    # For 1860-07-22, vier{Z}ehnjaehr has two cipher runs (vier, ehnjaehr) if split on {Z}, or keep as two segments in reading too!
    out = []
    for is_clear, seg in split_segments(body):
        if is_clear:
            continue
        for ch in re.split(r"[—]", seg):
            toks = TOK_RE.findall(ch)
            if toks:
                out.append((toks, "".join(KEY.get(t, t) for t in toks)))
    return out


def reading_words(d):
    body = load_body("reading", "md", d)
    out = []
    for is_clear, seg in split_segments(body):
        if is_clear:
            continue
        for w in WORD_RE.findall(seg):
            if re.search(r"[A-Za-zÄÖÜäöüß]", w):
                out.append(w)
    return out


def apply_body(body):
    parts = []
    for is_clear, seg in split_segments(body):
        if is_clear:
            parts.append(seg)
        else:
            sub = []
            for ch in re.split(r"([—])", seg):
                if ch == "—":
                    sub.append(" ")
                else:
                    toks = TOK_RE.findall(ch)
                    if toks:
                        sub.append("".join(KEY.get(t, t) for t in toks))
            parts.append(" " + " ".join(x.strip() for x in sub if x.strip()) + " ")
    return re.sub(r" +", " ", "".join(parts)).strip()


def build():
    files = {}
    pairs = "# model: de-modern\n# source: transcription_<date>.txt and key.tsv, cipher number tokens only (decode.py)\n"
    for d in DATES:
        body = load_body("transcription", "txt", d)
        files[f"decryption_{d}.txt"] = "# Output of key.tsv, not corrected. Clear text in { } is left as printed.\n\n" + apply_body(body) + "\n"
        pairs += f"# {d}\n"
        for toks, _ in cipher_words(d):
            for t in toks:
                if t in KEY:
                    pairs += f"{t}\t{KEY[t]}\n"
    return files, pairs


def main():
    files, pairs = build()
    check = "--check" in sys.argv
    for fn, content in files.items():
        if check:
            if (H / fn).read_text(encoding="utf-8") != content:
                sys.exit(f"MISMATCH: {fn}")
        else:
            (H / fn).write_text(content, encoding="utf-8")
    if check:
        if (H / "validation.tsv").read_text(encoding="utf-8") != pairs:
            sys.exit("MISMATCH: validation.tsv")
    else:
        (H / "validation.tsv").write_text(pairs, encoding="utf-8")

    tot_w = tot_ok = tot_toks = tot_tok_ok = 0
    for d in DATES:
        cws = cipher_words(d)
        rws = reading_words(d)
        if len(cws) != len(rws):
            sys.exit(f"Word count mismatch on {d}: {len(cws)} cipher vs {len(rws)} reading\n  cws={[x[1] for x in cws]}\n  rws={rws}")
        ok = 0
        d_toks = 0
        for (toks, dec), rw in zip(cws, rws):
            d_toks += len(toks)
            if "[" not in rw:
                if dec.replace("j", "i") != rw.lower().replace("j", "i"):
                    sys.exit(f"Unmarked mismatch on {d}: dec={dec} vs rw={rw}")
                ok += 1
                tot_tok_ok += len(toks)
            else:
                # Count matching characters for token stat
                bare = re.sub(r"\[[^\]]*\]", "", rw).lower()
                tot_tok_ok += sum(1 for a, b in zip(dec, rw.replace("[","").replace("]","").lower()) if a == b)
        tot_w += len(cws); tot_ok += ok; tot_toks += d_toks
        print(f"  {d}: {ok}/{len(cws)} cipher segments ({ok/len(cws)*100:.1f}%), {d_toks} tokens")
    print(f"TOTAL koelnische1859: {tot_ok}/{tot_w} cipher words/segments ({tot_ok/tot_w*100:.2f}%), {tot_tok_ok}/{tot_toks} tokens ({tot_tok_ok/tot_toks*100:.2f}%)")
    if check:
        print("OK: all decryption files, validation.tsv, and reading files match key.tsv.")


if __name__ == "__main__":
    main()
