#!/usr/bin/env python3
"""Deterministic verification and seeded permutation test for targets/marinus1641.

Checks:
1. Exact 6x4 column-major x 3-homophone Latin matrix (codes 20-88, mod 23) + 5 open 3-digit nomenclator codes (113, 132, 146, 150, 199).
2. Deterministic replay of all 153 cipher tokens in transcription.txt (1641: 151 active + 2 open) and all 85 cipher tokens in transcription_1644.txt (1644: 80 active + 5 open).
3. Exact reconciliation of word_ledger.tsv (1641: 24/26 = 92.3% read) and word_ledger_1644.tsv (1644: 11/16 = 68.8% read; 2 glossed + 9 bare read with key.tsv; combined 35/42 = 83.3%).
4. Exact collation metrics between independent blind AI transcriptions A and B for both 1641 (152/153 = 99.3%) and 1644 (85/85 = 100.0% between A and B; 84/85 vs unclipped final due to top-clipped 140->146 on initial crop).
5. Optional (--perm) seeded la-letters permutation test (n=500, seed=1641) on bare 1641 (151 chars), bare 1644 p. 2 (69 chars), and combined bare ciphertext (220 chars).
"""
import argparse, math, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]

GRID = "agoubhpvciqwdlrxemsyfnt"  # 6x4 column-major: a-f, g-n, o-t, u-y (23 letters)
OPEN_CODES = ("113", "132", "146", "150", "199")


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text().splitlines()[1:]:
        if not ln.strip():
            continue
        code, plain, status, *_ = ln.split("\t")
        mp[code.strip()] = (plain.strip(), status.strip())
    return mp


def check_matrix(mp):
    assert len(GRID) == 23
    for k in range(3):
        for i, ch in enumerate(GRID):
            c = str(20 + k * 23 + i)
            assert c in mp and mp[c][0] == ch, f"Matrix mismatch at {c}: got {mp.get(c)} expected {ch}"
    for oc in OPEN_CODES:
        assert mp[oc] == ("?", "open"), f"Open code mismatch at {oc}: {mp.get(oc)}"
    n_att = sum(1 for k in range(20, 89) if mp[str(k)][1] == "attested")
    print(f"[OK] 6x4x3 mod-23 matrix verified across all 69 cells (20-88; {n_att} attested, {69-n_att} matrix) + {len(OPEN_CODES)} open codes {list(OPEN_CODES)}.")


def extract_tokens(fname):
    lines = [ln for ln in (HERE / fname).read_text().splitlines() if not ln.lstrip().startswith("#")]
    txt = "\n".join(lines)
    blocks = re.findall(r"\[([0-9\s]+)\]", txt)
    toks = [t for b in blocks for t in b.split()]
    return blocks, toks


def check_ledger_1641(mp, toks):
    rows = [ln.split("\t") for ln in (HERE / "word_ledger.tsv").read_text().splitlines()[1:] if ln.strip()]
    ledger_toks = []
    n_read = 0
    for page, codes_s, dec_exp, status, note in rows:
        cs = codes_s.split()
        ledger_toks.extend(cs)
        if status == "read":
            got = "".join(mp[c][0] for c in cs)
            assert got == dec_exp, f"1641 ledger mismatch on {codes_s}: got {got}, expected {dec_exp}"
            n_read += 1
        else:
            assert status == "hole" and len(cs) == 1 and mp[cs[0]][1] == "open"
    assert ledger_toks == toks, f"1641 token mismatch: ledger {len(ledger_toks)} vs transcription {len(toks)}"
    print(f"[OK] 1641 replay: {len(toks)}/{len(toks)} tokens aligned; word_ledger {n_read}/{len(rows)} ({100*n_read/len(rows):.1f}%) read.")
    return n_read, len(rows)


def check_ledger_1644(mp, toks):
    rows = [ln.split("\t") for ln in (HERE / "word_ledger_1644.tsv").read_text().splitlines()[1:] if ln.strip()]
    ledger_toks = []
    n_read = 0
    n_glossed = 0
    n_key = 0
    for page, codes_s, dec_exp, status, basis, note in rows:
        cs = codes_s.split()
        ledger_toks.extend(cs)
        if status == "read":
            got = "".join(mp[c][0] for c in cs)
            assert got == dec_exp, f"1644 ledger mismatch on {codes_s}: got {got}, expected {dec_exp}"
            n_read += 1
            if basis == "glossed":
                n_glossed += 1
            elif basis == "key":
                n_key += 1
        else:
            assert status == "hole" and len(cs) == 1 and mp[cs[0]][1] == "open"
    assert ledger_toks == toks, f"1644 token mismatch: ledger {len(ledger_toks)} vs transcription {len(toks)}"
    print(f"[OK] 1644 replay: {len(toks)}/{len(toks)} tokens aligned; word_ledger_1644 {n_read}/{len(rows)} ({100*n_read/len(rows):.1f}%) read ({n_glossed} glossed p.1, {n_key} bare p.2 via key.tsv).")
    return n_read, len(rows)


def check_blind_collation(label, fn_a, fn_b, toks):
    def parse_blind(fn):
        out = []
        for ln in (HERE / fn).read_text().splitlines():
            if not re.match(r"^(?:L\d+|P\d+_L\d+(?:_INS|b)?):", ln):
                continue
            body = ln.split(":", 1)[1]
            for m in re.finditer(r"\b(\d{2,3})(?:\[\?[^\]]+\])?", body):
                out.append(m.group(1))
        return out
    a = parse_blind(fn_a)
    b = parse_blind(fn_b)
    assert len(a) == len(toks) == len(b), f"{label} blind lengths differ: A={len(a)}, B={len(b)}, T={len(toks)}"
    ab = sum(1 for x, y in zip(a, b) if x == y)
    at = sum(1 for x, y in zip(a, toks) if x == y)
    bt = sum(1 for x, y in zip(b, toks) if x == y)
    diffs = [(i + 1, x, y, z) for i, (x, y, z) in enumerate(zip(a, b, toks)) if not (x == y == z)]
    print(f"[OK] {label} blind collation: A vs B = {ab}/{len(toks)} ({100*ab/len(toks):.1f}%), A vs final = {at}/{len(toks)}, B vs final = {bt}/{len(toks)}; diffs = {diffs}")


def score_perm(lm, mp, blocks, label, n_perm=500, seed=1641):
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
    print(f"[OK] Perm test ({label}, la-letters, n={n_perm}, seed={seed}, {N} bare chars): real={real:.3f}, null={mu:.3f}+/-{sd:.3f}, z=+{z:.2f}, beats={beats}/{n_perm}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perm", action="store_true")
    args = ap.parse_args()
    mp = load_key()
    check_matrix(mp)

    b41, t41 = extract_tokens("transcription.txt")
    r41, tot41 = check_ledger_1641(mp, t41)
    check_blind_collation("1641", "transcription_blind_A.txt", "transcription_blind_B.txt", t41)

    b44, t44 = extract_tokens("transcription_1644.txt")
    r44, tot44 = check_ledger_1644(mp, t44)
    check_blind_collation("1644", "transcription_1644_blind_A.txt", "transcription_1644_blind_B.txt", t44)

    print(f"[OK] Combined corpus: {len(t41)+len(t44)} cipher tokens; {r41+r44}/{tot41+tot44} ({100*(r41+r44)/(tot41+tot44):.1f}%) cipher words read.")

    if args.perm:
        sys.path.insert(0, str(REPO))
        import lang.lm as lm_mod
        lm = lm_mod.load("la-letters")
        # 1644 page 2 bare blocks start after the first 2 blocks on page 1 ('34 82 38 113' and '49 82 57 78 29 88 29 38')
        b44_p2 = b44[2:]
        score_perm(lm, mp, b41, "1641 bare", n_perm=500, seed=1641)
        score_perm(lm, mp, b44_p2, "1644 p.2 bare", n_perm=500, seed=1644)
        score_perm(lm, mp, b41 + b44_p2, "combined bare", n_perm=500, seed=1641)


if __name__ == "__main__":
    main()
