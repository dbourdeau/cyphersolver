#!/usr/bin/env python3
"""Decode targets/cops1641/transcription.txt with targets/cops1641/key.tsv.
Usage: python3 targets/cops1641/decode.py [--check]"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ALPH = "abcdefghiklmnopqrstuwxyz"

def load_key():
    shifts, codes = {}, {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip(): continue
        sym, kind, val, *_ = ln.split("\t")
        if kind == "indicator":
            shifts[sym] = int(val.replace("+", ""))
        elif kind == "code":
            codes[sym] = val
    return shifts, codes

def parse_tx():
    rows = []
    cur = None
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"): continue
        parts = ln.split("\t")
        lid = parts[0].strip()
        ind = parts[1].strip() if len(parts) > 1 else ""
        ct = parts[2].strip() if len(parts) > 2 else ""
        if ind:
            cur = ind
        if ct.startswith("{") and ct.endswith("}"):
            continue
        rows.append((lid, cur, ct))
    return rows

def decode_word(ct, shift, codes):
    if ct in codes:
        return codes[ct]
    return "".join(ALPH[(ALPH.index(ch) - shift) % 24] if ch in ALPH else "?" for ch in ct)

def fold(s):
    return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u").replace("j", "i")

def run(check=False):
    shifts, codes = load_key()
    rows = parse_tx()
    body = (HERE / "reading_nl.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    ritems = re.findall(r"\*([^*]+)\*", body)
    assert len(rows) == len(ritems), f"{len(rows)} cipher rows vs {len(ritems)} italic reading items"
    out = ["# line\tindicator\tcipher\tdecoded\treading\tstatus"]
    good, let_ok, let_tot = 0, 0, 0
    for (lid, ind, ct), rw in zip(rows, ritems):
        dec = decode_word(ct, shifts[ind], codes)
        is_hole = rw.startswith("[") and rw.endswith("]")
        ok = (not is_hole) and (fold(dec) == fold(rw))
        if ct not in codes:
            df, rf = fold(dec), fold(rw)
            let_tot += len(df)
            let_ok += sum(a == b for a, b in zip(df, rf))
        if ok:
            good += 1
        elif not is_hole:
            raise SystemExit(f"MISMATCH {lid} {ind} {ct}: dec={dec!r} reading={rw!r}")
        out.append(f"{lid}\t{ind}\t{ct}\t{dec}\t{rw}\t{'read' if ok else 'hole'}")
    rendered = "\n".join(out) + "\n"
    dec_path = HERE / "decryption.txt"
    if not check:
        with open(dec_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(rendered)
    print(f"cops1641: {good} of {len(rows)} cipher words ({good/len(rows):.4f}); {let_ok} of {let_tot} cipher letters exact ({let_ok/let_tot:.4f})")
    if check:
        assert dec_path.read_text(encoding="utf-8") == rendered, "decryption.txt out of date"
        assert len(rows) == 87 and good == 84

if __name__ == "__main__":
    run(check="--check" in sys.argv)
