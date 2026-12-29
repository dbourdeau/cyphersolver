#!/usr/bin/env python3
"""Decode the two April 1678 letters of Van Beuningen (NL-HaNA 1.01.02 inv. 8590) with the 1.10.29 inv. 1208 code book.
Usage: python3 targets/beuningen1678/april1678/decode.py [--check]"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
PARENT = HERE.parent

def load_key():
    k = {}
    for fn in (PARENT / "key.tsv", HERE / "key_additions.tsv"):
        for ln in fn.read_text(encoding="utf-8").splitlines()[1:]:
            if not ln.strip(): continue
            p = ln.split("\t")
            k[p[0].strip()] = p[1].strip()
    return k

def parse_tx(path):
    """Return list of (line_id, tokens_list, suffix) for each cipher word."""
    words = []
    cur = []
    cur_ln = None
    cur_suf = ""
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        lid, body = ln.split("\t", 1)
        body = re.sub(r"\{[^}]*\}", "|", body)
        for m in re.finditer(r"([abcdf]?)(\d+)(?:\^([a-z]+))?([.,:]?)|\|", body):
            if m.group(0) == "|":
                if cur:
                    words.append((cur_ln, cur, cur_suf))
                    cur, cur_suf = [], ""
                continue
            if not cur:
                cur_ln = lid
            code = m.group(1) + m.group(2)
            suf = m.group(3) or ""
            punct = m.group(4) or ""
            cur.append(code)
            if suf:
                cur_suf = suf
            if punct != ",":
                words.append((cur_ln, cur, cur_suf))
                cur, cur_suf = [], ""
    if cur:
        words.append((cur_ln, cur, cur_suf))
    return words

def decode_unit(K, codes, suf):
    if len(codes) == 1 and (not codes[0].isdigit() or int(codes[0]) >= 100):
        base = K[codes[0]]
        if suf:
            # Superscript grammatical ending (e.g. ordre^n, fransch^e, niet^s, subsidie^n, geallieerd^e, conditie^n)
            if base.lower() == "specifieq" and suf == "e":
                return base + "e"
            return base + suf
        return base
    return "".join(K[c] for c in codes) + suf

def fold(s):
    return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u").replace("j", "i").replace("é", "e")

DOCS = [
    ("1678-04-16", "1678-04-16_transcription.txt", "1678-04-16_reading.md", "1678-04-16_decryption.txt", 51, 49),
    ("1678-04-19", "1678-04-19_transcription.txt", "1678-04-19_reading.md", "1678-04-19_decryption.txt", 39, 36),
]

def run(check=False):
    K = load_key()
    all_ok = True
    for doc_id, tx_fn, rd_fn, dec_fn, exp_total, exp_good in DOCS:
        units = parse_tx(HERE / tx_fn)
        read_body = (HERE / rd_fn).read_text(encoding="utf-8").split("\n---\n", 1)[1]
        read_items = re.findall(r"\*([^*]+)\*", read_body)
        assert len(units) == len(read_items), f"{doc_id}: {len(units)} cipher units vs {len(read_items)} italic items"
        out_lines = ["# line\tcode\tbook_value\treading_word\tstatus"]
        good = 0
        for (lid, codes, suf), rword in zip(units, read_items):
            val = decode_unit(K, codes, suf)
            is_hole = rword.startswith("[") and rword.endswith("]")
            ok = (not is_hole) and (fold(val) == fold(rword))
            if ok:
                good += 1
            elif not is_hole:
                raise SystemExit(f"MISMATCH in {doc_id} {lid} {codes}: key={val!r} reading={rword!r}")
            code_s = ",".join(codes) + (f"^{suf}" if suf else "")
            out_lines.append(f"{lid}\t{code_s}\t{val}\t{rword}\t{'read' if ok else 'hole'}")
        rendered = "\n".join(out_lines) + "\n"
        dec_path = HERE / dec_fn
        if not check:
            with open(dec_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(rendered)
        print(f"{doc_id}: {good} of {len(units)} cipher groups ({good/len(units):.4f})")
        if check:
            if dec_path.read_text(encoding="utf-8") != rendered:
                raise SystemExit(f"{dec_fn} out of date")
            if len(units) != exp_total or good != exp_good:
                all_ok = False
    if check and not all_ok:
        sys.exit(1)

if __name__ == "__main__":
    run(check="--check" in sys.argv)
