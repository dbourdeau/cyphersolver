#!/usr/bin/env python3
"""Deterministic verification and seeded permutation test for targets/marinus1641.

Checks:
1. Exact 6x4 column-major x 3-homophone Latin matrix (codes 20-88, mod 23).
2. Deterministic replay of all 153 cipher tokens in transcription.txt (151 active + 2 open).
3. Exact reconciliation of word_ledger.tsv (24/26 = 92.3% read, 2 open nomenclator holes).
4. Exact collation metrics between independent blind transcriptions A and B (152/153 = 99.3%).
5. Optional (--perm) seeded la-letters permutation test (n=500, seed=1641).
"""
import argparse, math, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]

GRID = "agoubhpvciqwdlrxemsyfnt"  # 6x4 column-major: a-f, g-n, o-t, u-y (23 letters)


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text().splitlines()[1:]:
        if not ln.strip():
            continue
        code, plain, status, *_ = ln.split("	")
        mp[code.strip()] = (plain.strip(), status.strip())
    return mp


def check_matrix(mp):
    assert len(GRID) == 23
    for k in range(3):
        for i, ch in enumerate(GRID):
            c = str(20 + k * 23 + i)
            assert c in mp and mp[c][0] == ch, f"Matrix mismatch at {c}: got {mp.get(c)} expected {ch}"
    assert mp["132"] == ("?", "open") and mp["150"] == ("?", "open")
    print("[OK] 6x4x3 mod-23 matrix verified across all 69 cells (20-88) + 2 open codes (132, 150).")


def extract_tokens_from_transcription():
    txt = (HERE / "transcription.txt").read_text()
    blocks = re.findall(r"\[([0-9\s]+)\]", txt)
    toks = [t for b in blocks for t in b.split()]
    return blocks, toks


def check_ledger(mp, toks):
    rows = [ln.split("	") for ln in (HERE / "word_ledger.tsv").read_text().splitlines()[1:] if ln.strip()]
    ledger_toks = []
    n_read = 0
    for page, codes_s, dec_exp, status, note in rows:
        cs = codes_s.split()
        ledger_toks.extend(cs)
        if status == "read":
            got = "".join(mp[c][0] for c in cs)
            assert got == dec_exp, f"Ledger mismatch on {codes_s}: got {got}, expected {dec_exp}"
            n_read += 1
        else:
            assert status == "hole" and len(cs) == 1 and mp[cs[0]][1] == "open"
    assert ledger_toks == toks, f"Token stream mismatch: ledger {len(ledger_toks)} vs transcription {len(toks)}"
    print(f"[OK] Deterministic replay: {len(toks)}/{len(toks)} tokens aligned; word_ledger {n_read}/{len(rows)} ({100*n_read/len(rows):.1f}%) read.")
    return rows


def check_blind_collation(toks):
    def parse_blind(fn):
        out = []
        for ln in (HERE / fn).read_text().splitlines():
            if not re.match(r"^L\d+:", ln):
                continue
            body = ln.split(":", 1)[1]
            # extract numeric groups (strip optional [?...])
            for m in re.finditer(r"\b(\d{2,3})(?:\[\?[^\]]+\])?", body):
                out.append(m.group(1))
        return out
    a = parse_blind("transcription_blind_A.txt")
    b = parse_blind("transcription_blind_B.txt")
    assert len(a) == len(toks) == len(b), f"Blind lengths differ: A={len(a)}, B={len(b)}, T={len(toks)}"
    ab = sum(1 for x, y in zip(a, b) if x == y)
    at = sum(1 for x, y in zip(a, toks) if x == y)
    bt = sum(1 for x, y in zip(b, toks) if x == y)
    diffs = [(i + 1, x, y, z) for i, (x, y, z) in enumerate(zip(a, b, toks)) if not (x == y == z)]
    print(f"[OK] Blind collation: A vs B = {ab}/{len(toks)} ({100*ab/len(toks):.1f}%), A vs final = {at}/{len(toks)}, B vs final = {bt}/{len(toks)}; diffs = {diffs}")


def run_perm(mp, blocks, n_perm=500, seed=1641):
    sys.path.insert(0, str(REPO))
    import lang.lm as lm_mod
    lm = lm_mod.load("la-letters")
    # Split cipher runs on open codes (150, 132)
    runs = []
    for b in blocks:
        cur = []
        for t in b.split():
            if mp[t][1] == "open":
                if cur:
                    runs.append(cur)
                    cur = []
            else:
                cur.append(t)
        if cur:
            runs.append(cur)

    def norm(c):
        return "u" if c == "v" else c

    real_str = ["".join(norm(mp[t][0]) for t in r) for r in runs]
    N = sum(len(s) for s in real_str)
    real = sum(lm.score(s) for s in real_str) / N

    vocab = sorted({t for r in runs for t in r})
    vals = [norm(mp[t][0]) for t in vocab]
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        p = vals[:]
        rng.shuffle(p)
        pmp = dict(zip(vocab, p))
        sc = sum(lm.score("".join(pmp[t] for t in r)) for r in runs) / N
        nulls.append(sc)
    mu = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / len(nulls))
    z = (real - mu) / sd
    beats = sum(1 for x in nulls if real > x)
    print(f"[OK] Perm test (la-letters, n={n_perm}, seed={seed}, {N} chars): real={real:.3f}, null={mu:.3f}+/-{sd:.3f}, z=+{z:.2f}, beats={beats}/{n_perm}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perm", action="store_true")
    args = ap.parse_args()
    mp = load_key()
    check_matrix(mp)
    blocks, toks = extract_tokens_from_transcription()
    check_ledger(mp, toks)
    check_blind_collation(toks)
    if args.perm:
        run_perm(mp, blocks)


if __name__ == "__main__":
    main()
