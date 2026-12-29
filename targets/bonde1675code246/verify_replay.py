#!/usr/bin/env python3
"""Deterministic replay, word-ledger check, and independent Swedish lexicon control for bonde1675code246."""
import gzip
import json
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_key(p: pathlib.Path) -> dict[str, str]:
    k = {}
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("code\t") or not ln.strip():
            continue
        parts = ln.split("\t")
        k[parts[0].strip()] = parts[1].strip()
    return k


def load_sv_lexicon() -> set[str]:
    p = ROOT / "lang" / "lexicons" / "sv.json.gz"
    raw = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    words = raw.keys() if isinstance(raw, dict) else raw
    return {w.lower() for w in words if isinstance(w, str) and len(w) >= 4}


def lex_coverage(stream: str, lex: set[str]) -> float:
    s = re.sub(r"[^a-zåäö]", "", stream.lower())
    n = len(s)
    if n < 10:
        return 0.0
    covered = bytearray(n)
    for l in range(4, min(14, n + 1)):
        for i in range(0, n - l + 1):
            if s[i : i + l] in lex:
                for pos in range(i, i + l):
                    covered[pos] = 1
    return sum(covered) / n


def replay_file(tpath: pathlib.Path, dpath: pathlib.Path, key: dict[str, str]):
    tlines = [l for l in tpath.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    dlines = [l for l in dpath.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    assert len(tlines) == len(dlines), f"Line count mismatch: {len(tlines)} vs {len(dlines)}"
    mismatches = 0
    visible = 0
    gutter = 0
    all_toks = []
    stream_plain = []
    stream_full = []
    for tl, dl in zip(tlines, dlines):
        lid, tstr = tl.split("\t", 1)
        dlid, dstr = dl.split("\t", 1)
        assert lid == dlid
        out = []
        for tok in tstr.split():
            if tok == "?":
                gutter += 1
                out.append("[?]")
            else:
                visible += 1
                all_toks.append(tok)
                val = key[tok]
                out.append(val)
                stream_plain.append(val)
        got = "".join(out)
        stream_full.append(got)
        if got != dstr:
            mismatches += 1
            print(f"MISMATCH {lid}: got={got} expected={dstr}")
    return visible, gutter, mismatches, all_toks, "".join(stream_plain), "".join(stream_full)


def main():
    key = load_key(HERE / "key/key_unified.tsv")
    assert len(key) == 162, f"Expected 162 entries in key_unified.tsv, got {len(key)}"
    v1, g1, m1, t1, s1, f1 = replay_file(
        HERE / "transcriptions/113R_L01-L33_unified.txt",
        HERE / "decryptions/113R_L01-L33_unified.txt",
        key,
    )
    v2, g2, m2, t2, s2, f2 = replay_file(
        HERE / "transcriptions/114L_L01-L32_unified.txt",
        HERE / "decryptions/114L_L01-L32_unified.txt",
        key,
    )
    assert m1 == 0 and m2 == 0, f"Replay mismatches: {m1}, {m2}"
    assert v1 == 692 and g1 == 0 and v2 == 593 and g2 == 24

    # Verify word_ledger.tsv character-for-character against decryption stream
    wrows = [
        ln.split("\t")
        for ln in (HERE / "word_ledger.tsv").read_text(encoding="utf-8").splitlines()[1:]
        if ln.strip()
    ]
    joined_ledger = "".join(r[1] for r in wrows)
    assert joined_ledger == f1 + f2, "word_ledger.tsv does not match decryption stream character-for-character"
    whole = sum(1 for r in wrows if r[3] == "yes")
    holes = len(wrows) - whole
    assert len(wrows) == 276 and whole == 227 and holes == 49

    # Independent Swedish lexicon control (lang/lexicons/sv.json.gz, 200 shuffled-key controls)
    lex = load_sv_lexicon()
    all_toks = t1 + t2
    used_codes = sorted(set(all_toks))
    vals = [key[c] for c in used_codes]
    real_cov = lex_coverage(s1 + s2, lex)

    rng = random.Random(16751128)
    null_scores = []
    for _ in range(200):
        shuf = vals[:]
        rng.shuffle(shuf)
        rk = dict(zip(used_codes, shuf))
        rs = "".join(rk[t] for t in all_toks)
        null_scores.append(lex_coverage(rs, lex))
    mean_null = statistics.mean(null_scores)
    sd_null = statistics.stdev(null_scores) or 1e-6
    ge_null = sum(1 for x in null_scores if x >= real_cov)
    z = (real_cov - mean_null) / sd_null

    print(f"key_unified.tsv: {len(key)} entries")
    print(f"113R: {v1}/{v1} visible tokens mapped, {g1} gutter [?], {m1} mismatches")
    print(f"114L: {v2}/{v2} visible tokens mapped, {g2} gutter [?], {m2} mismatches")
    print(f"TOTAL: {v1+v2}/{v1+v2} (100.00%) visible tokens mapped across {len(used_codes)} distinct codes")
    print(f"word_ledger.tsv: {whole}/{len(wrows)} whole ({whole/len(wrows):.4f}), {holes} non-whole/holes (100% stream match)")
    print(
        f"External sv.json.gz lexicon coverage (n=200 shuffled keys): real={real_cov:.4f}, "
        f"null_mean={mean_null:.4f}, null_max={max(null_scores):.4f}, ge={ge_null}/200, z={z:+.2f}"
    )
    assert real_cov >= 0.25 and ge_null == 0


if __name__ == "__main__":
    main()
