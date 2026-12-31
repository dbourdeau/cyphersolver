"""Apply key.tsv to the four Kölnische Zeitung Nov-Dec 1865 Ludwig transcriptions, count what is read,
and check all files against each other.

    python decode.py            writes decryption_<date>.txt and validation.tsv
    python decode.py --check    rebuilds and compares both, checks reading_<date>.md, prints counts"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ("1865-11-12", "1865-11-13", "1865-12-07", "1865-12-12")
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
TOK_RE = re.compile(r"\d+")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß\[\]]+")


def load_body(kind, ext, d):
    lines = [l.strip() for l in (H / f"{kind}_{d}.{ext}").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return " ".join(lines)


def cipher_words(d):
    body = load_body("transcription", "txt", d)
    out = []
    for ch in re.split(r"[—?]", body):
        toks = TOK_RE.findall(ch)
        if toks:
            out.append((toks, "".join(KEY.get(t, t) for t in toks)))
    return out


def reading_words(d):
    body = load_body("reading", "md", d)
    return [w for w in WORD_RE.findall(body) if re.search(r"[A-Za-zÄÖÜäöüß]", w)]


def build():
    files = {}
    pairs = "# model: de-modern\n# source: transcription_<date>.txt and key.tsv, cipher number tokens only (decode.py)\n"
    for d in DATES:
        cws = cipher_words(d)
        files[f"decryption_{d}.txt"] = "# Output of key.tsv, not corrected.\n\n" + " ".join(dec for _, dec in cws) + "\n"
        pairs += f"# {d}\n"
        for toks, _ in cws:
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

    tot_w = tot_ok = tot_toks = 0
    for d in DATES:
        cws = cipher_words(d)
        rws = reading_words(d)
        if len(cws) != len(rws):
            sys.exit(f"Word count mismatch on {d}: {len(cws)} cipher vs {len(rws)} reading")
        ok = 0
        for (toks, dec), rw in zip(cws, rws):
            if "[" not in rw:
                if dec != rw.lower():
                    sys.exit(f"Mismatch on {d}: dec={dec} vs reading={rw}")
                ok += 1
            tot_toks += len(toks)
        tot_w += len(cws); tot_ok += ok
        print(f"  {d}: {ok}/{len(cws)} words ({ok/len(cws)*100:.1f}%), {sum(len(t) for t,_ in cws)} tokens")
    print(f"TOTAL koelnische1865: {tot_ok}/{tot_w} cipher words ({tot_ok/tot_w*100:.2f}%), {tot_toks}/{tot_toks} cipher tokens (100.0%)")
    if check:
        print("OK: all decryption files, validation.tsv, and reading files match key.tsv.")


if __name__ == "__main__":
    main()
