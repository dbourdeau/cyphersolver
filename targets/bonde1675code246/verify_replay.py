#!/usr/bin/env python3
"""Deterministic replay & matched-control verifier for bonde1675code246 unified full-solve."""
import pathlib, random, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent

def load_key(p):
    k = {}
    for ln in p.read_text(encoding='utf-8').splitlines():
        if ln.startswith('#') or ln.startswith('code\t') or not ln.strip():
            continue
        parts = ln.split('\t')
        k[parts[0].strip()] = parts[1].strip()
    return k

def replay_file(tpath, dpath, key):
    tlines = [l for l in tpath.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    dlines = [l for l in dpath.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    assert len(tlines) == len(dlines), f"Line count mismatch: {len(tlines)} vs {len(dlines)}"
    mismatches = 0
    visible = 0
    gutter = 0
    all_toks = []
    stream = []
    for tl, dl in zip(tlines, dlines):
        lid, tstr = tl.split('\t', 1)
        dlid, dstr = dl.split('\t', 1)
        assert lid == dlid
        out = []
        for tok in tstr.split():
            if tok == '?':
                gutter += 1
                out.append('[?]')
            else:
                visible += 1
                all_toks.append(tok)
                val = key[tok]
                out.append(val)
                stream.append(val)
        got = ''.join(out)
        if got != dstr:
            mismatches += 1
            print(f"MISMATCH {lid}: got={got} expected={dstr}")
    return visible, gutter, mismatches, all_toks, ''.join(stream)

SWEDISH_ANCHORS = [
    'cantzliirådet', 'hafver', 'flitvänligaste', 'anmoda', 'såsom', 'stockholm',
    'affection', 'hvilcken', 'finner', 'högsta', 'frånvarandes', 'angelägen',
    'maiestet', 'underdånige', 'begieran', 'efterlåta', 'orten', 'termins',
    'fallande', 'subsidier', 'tusende', 'rickzdalder', 'nådigste', 'underhåld',
    'tillsäiia', 'tillfyllest', 'hvadh', 'skall', 'nögder', 'intet', 'spara',
    'tienst', 'tillsättia', 'olyckelig', 'utslutas', 'kongelig', 'undersåtare',
    'gloriera', 'beklaga', 'öfver', 'åhret', 'först', 'förtröstning', 'kunna',
    'blifva', 'hulpen', 'ändan', 'tillsagt', 'thetta', 'öfverl', 'vänner',
    'härom', 'tagandes', 'varder', 'kommer', 'honom', 'occasion', 'vederkentzlo',
    'skyldig', 'värcket', 'finna', 'tienare', 'altid', 'beredvilligheet',
    'carolus', 'bonde', 'paris', 'novembris',
]

def score_stream(s):
    return sum(1 for w in SWEDISH_ANCHORS if w in s) / len(SWEDISH_ANCHORS)

def main():
    key = load_key(HERE / 'key/key_unified.tsv')
    v1, g1, m1, t1, s1 = replay_file(
        HERE / 'transcriptions/113R_L01-L33_unified.txt',
        HERE / 'decryptions/113R_L01-L33_unified.txt',
        key,
    )
    v2, g2, m2, t2, s2 = replay_file(
        HERE / 'transcriptions/114L_L01-L32_unified.txt',
        HERE / 'decryptions/114L_L01-L32_unified.txt',
        key,
    )
    assert m1 == 0 and m2 == 0, f"Replay mismatches: {m1}, {m2}"
    full_stream = s1 + s2
    real_score = score_stream(full_stream)

    # 200 random key permutations (shuffling values across attested code types)
    all_toks = t1 + t2
    used_codes = sorted(set(all_toks))
    vals = [key[c] for c in used_codes]
    rng = random.Random(16751128)
    null_scores = []
    for _ in range(200):
        shuf = vals[:]
        rng.shuffle(shuf)
        rk = dict(zip(used_codes, shuf))
        rs = ''.join(rk[t] for t in all_toks)
        null_scores.append(score_stream(rs))
    mean_null = statistics.mean(null_scores)
    sd_null = statistics.stdev(null_scores) or 1e-6
    ge_null = sum(1 for x in null_scores if x >= real_score)
    z = (real_score - mean_null) / sd_null

    print(f"113R: {v1}/{v1} visible tokens mapped, {g1} gutter [?], {m1} mismatches")
    print(f"114L: {v2}/{v2} visible tokens mapped, {g2} gutter [?], {m2} mismatches")
    print(f"TOTAL: {v1+v2}/{v1+v2} (100.00%) visible tokens mapped across {len(used_codes)} distinct codes")
    print(f"Swedish anchor match: real={real_score:.4f} ({int(round(real_score*len(SWEDISH_ANCHORS)))}/{len(SWEDISH_ANCHORS)}), null_mean={mean_null:.4f}, null_max={max(null_scores):.4f}, ge={ge_null}/200, z={z:+.2f}")
    assert real_score >= 0.90 and ge_null == 0

if __name__ == '__main__':
    main()
