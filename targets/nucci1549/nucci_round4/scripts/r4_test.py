"""Nucci round 4: held-out test of Brice Dudout's proposed values (PR #1070, 29 Nov 2026) on ASF MdP 401 c. 177r L17-end + 177v,
against reader R's reading of c. 178. Run ONCE after the freeze (see PROTOCOL_round4.md). Claude Opus 5.5, 29 Nov 2026.

  python3 r4_test.py            the registered run (writes nothing; save stdout)
  python3 r4_test.py --selftest check the code on round-3 material already scored (395 c. 130v: S(r3) must be 0.773)
"""
import sys, os, re, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); R4 = os.path.dirname(HERE)
R3 = os.path.join(R4, '..', 'nucci_round3'); R2 = os.path.join(R4, '..', 'nucci')
sys.path.insert(0, os.path.join(R2, 'scripts')); import nucci_test as NT

EXP = {'CHE': 'che', 'PER': 'per', 'VS': 'vs', 'SEX': 'sex',
       'NON': 'non', 'IMB': 'imbasciatore', 'FRANZESI': 'franzesi', 'SMC': 'suamaestacesarea'}
SPLIT_LINE = 17; MARGIN = 60; NCTRL = 1000; SEED = 20261129

def load(fn):
    j = json.load(open(fn)); return j['table'], j.get('pair_rules', {})

def line_tokens(fn):
    """Same cleaning and tokenising as round 3 (r3_decode.line_tokens), for L and V lines."""
    res = []
    for l in open(fn):
        m = re.match(r'^([LV]\d+):(.*)', l)
        if not m: continue
        s = m.group(2); s = re.sub(r'\{[^}]*\}', '', s); s = re.sub(r'\[([0-9?])/[^\]]*\]', r'\1', s)
        s = re.sub(r'\[corr:[^>]*>([^\]]*)\]', r'\1', s); s = re.sub(r'\[del:[^\]]*\]', '', s)
        s = re.sub(r'\[\?(\d+)\]', lambda m: '?' * int(m.group(1)), s); s = re.sub(r'\[[^\]]*\]', '?', s); s = re.sub('[^0-9?^]', '', s)
        res.append((m.group(1), [x.group(0).replace('^', '') + ('^' if '^' in x.group(0) else '')
                                 for x in re.finditer(r'[138]\^?[0-9?]\^?|[0-9?]\^?', s)]))
    return res

def units(toks, table, rules):
    """List of (value, sign) where sign is the cipher sign or pair that produced it."""
    out = []; k = 0
    while k < len(toks):
        if k + 1 < len(toks) and f'{toks[k]} {toks[k+1]}' in rules:
            out.append((rules[f'{toks[k]} {toks[k+1]}'], f'{toks[k]} {toks[k+1]}')); k += 2; continue
        out.append((table.get(toks[k], '?'), toks[k])); k += 1
    return out

def letters(us):
    s = []; owner = []
    for i, (v, _) in enumerate(us):
        e = EXP.get(v, v); s.append(e); owner += [i] * len(e)
    return ''.join(s), owner

def text(toks, table, rules): return letters(units(toks, table, rules))[0]

def slip_text(fn):
    """Reference as in round 3 (nucci_lib.slip_units), joined to letters with EXP."""
    t = ''.join(l for l in open(fn) if not l.startswith('#'))
    t = re.sub(r'\(\?\)', '', t); t = t.replace('[', '').replace(']', '')
    t = re.sub(r'\bV\.\s?S\.', '\x01', t); t = re.sub(r'\bS\.\s?Ex\w*', '\x02', t)
    t = t.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('k', 'c')
    out = []
    for w in re.findall(r"[a-z]+|[\x01\x02]", t):
        out.append('vs' if w == '\x01' else 'sex' if w == '\x02' else w)
    return ''.join(out)

def align(dec, ref):
    """Same DP and tie order as nucci_test.S, with traceback. Returns S, end j, and for each dec position the ref index or None."""
    n, m = len(dec), len(ref)
    C = [[0] * (m + 1)]; M = [[0] * (m + 1)]; B = [[0] * (m + 1)]
    for i in range(1, n + 1):
        a = dec[i-1]; pc, pm = C[-1], M[-1]; cc = [i] + [0] * m; cm = [0] * (m + 1); bb = [2] + [0] * m
        for j in range(1, m + 1):
            eq = (a == ref[j-1] and a != '?')
            c1 = pc[j-1] + (0 if eq else 1); c2 = pc[j] + 1; c3 = cc[j-1] + 1
            if c1 <= c2 and c1 <= c3: cc[j] = c1; cm[j] = pm[j-1] + (1 if eq else 0); bb[j] = 1
            elif c2 <= c3: cc[j] = c2; cm[j] = pm[j]; bb[j] = 2
            else: cc[j] = c3; cm[j] = cm[j-1]; bb[j] = 3
        C.append(cc); M.append(cm); B.append(bb)
    j = min(range(m + 1), key=lambda j: (C[n][j], -M[n][j])); jend = j; s = M[n][j] / max(1, n)
    pos = [None] * n; i = n
    while i > 0:
        b = B[i][j]
        if b == 1: pos[i-1] = j - 1; i -= 1; j -= 1
        elif b == 2: i -= 1
        else: j -= 1
    return s, jend, pos

def edit(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p = d[:]; d[0] = i
        for j in range(1, len(b) + 1): d[j] = min(p[j] + 1, d[j-1] + 1, p[j-1] + (a[i-1] != b[j-1]))
    return d[-1]

def controls(toks, table, rules, ref, seed):
    rng = random.Random(seed); keys = sorted(table); vals = [table[k] for k in keys]; out = []
    for _ in range(NCTRL):
        v = vals[:]; rng.shuffle(v); out.append(NT.S(text(toks, dict(zip(keys, v)), rules), ref))
    return sorted(out)

def selftest():
    sys.path.insert(0, os.path.join(R3, 'scripts')); import r3_lib as L, r3_decode as D
    t3, r3 = load(os.path.join(R3, 'table_r3_frozen.json'))
    toks = [t for _, ts in line_tokens(os.path.join(R3, 'transcripts', 'S_395_130v.txt')) for t in ts]
    assert toks == [t for _, ts in D.line_tokens('S_395_130v') for t in ts]
    ref = ''.join(D.EXP.get(u, u) for u in L.slip_units('slip_395_131r_reading_full.txt')[1017:])
    assert ref == slip_text(os.path.join(R3, 'slip_395_131r_reading_full.txt'))[-len(ref):]
    dec = text(toks, t3, r3); s, _, _ = align(dec, ref)
    print('selftest: S(r3) on 395 c.130v = %.3f (round 3 reported 0.773); NT.S = %.3f' % (s, NT.S(dec, ref)))
    assert abs(s - NT.S(dec, ref)) < 1e-12 and round(s, 3) == 0.773
    print('selftest OK')

def main():
    t3, r3 = load(os.path.join(R3, 'table_r3_frozen.json')); t4, r4 = load(os.path.join(R4, 'table_r4.json'))
    props = json.load(open(os.path.join(R4, 'table_r4.json')))['proposals']
    lines = line_tokens(os.path.join(R4, 'transcripts', 'S_401_177r.txt'))
    vfn = os.path.join(R4, 'transcripts', 'S_401_177v.txt')
    if os.path.exists(vfn): lines += line_tokens(vfn)
    seen = [t for ln, ts in lines if ln[0] == 'L' and int(ln[1:]) < SPLIT_LINE for t in ts]
    held = [t for ln, ts in lines if not (ln[0] == 'L' and int(ln[1:]) < SPLIT_LINE) for t in ts]
    ref_all = slip_text(os.path.join(R4, 'reading_401_178.txt'))
    print('lines', len(lines), '| seen part L01-L16 symbols', len(seen), '| held-out symbols', len(held), '| reference letters (whole)', len(ref_all))
    if len(held) < 150: print('NOT TESTED: held-out part under 150 symbols (protocol)'); return
    # split of the reference, mechanical
    d16 = text(seen, t3, r3); s16, jend, _ = align(d16, ref_all)
    start = max(0, jend - MARGIN); ref = ref_all[start:]
    print('split: r3 decode of L01-L16 ends at reference letter %d of %d; held-out reference starts at %d (%d letters)' % (jend, len(ref_all), start, len(ref)))
    print('reported only: S(r3) on L01-L16 against the whole reference = %.3f (Brice reported 0.821 with his own transcription and reading)' % s16)
    # Rule 1
    u4 = units(held, t4, r4); dec4, own4 = letters(u4); s4, _, pos4 = align(dec4, ref)
    dec3 = text(held, t3, r3); s3, _, _ = align(dec3, ref)
    c4 = controls(held, t4, r4, ref, SEED); c3 = controls(held, t3, r3, ref, SEED)
    print('\nheld-out decode, round-4 table:\n' + dec4)
    print('\nheld-out decode, round-3 table:\n' + dec3)
    print('\nheld-out reference:\n' + ref)
    print('\nS(r4) = %.3f; its controls max %.3f, mean %.3f' % (s4, c4[-1], sum(c4) / len(c4)))
    print('S(r3) = %.3f; its controls max %.3f, mean %.3f (reported only)' % (s3, c3[-1], sum(c3) / len(c3)))
    print('S(r4) - S(r3) = %+.3f (reported only)' % (s4 - s3))
    print('RULE 1 (S(r4) >= 0.70 and above all %d controls):' % NCTRL, 'PASS' if (s4 >= 0.70 and s4 > c4[-1]) else 'FAIL')
    print("Brice's rule (S >= 0.85 and S >= best control + 0.30), reported only:", 'pass' if (s4 >= 0.85 and s4 >= c4[-1] + 0.30) else 'fail')
    # Rule 2
    print('\nRULE 2, per proposal (hit: aligned reference span within floor(len/3) edits of the expansion):')
    for p in props:
        occ = [i for i, (v, sg) in enumerate(u4) if sg == p]; hits = 0; rows = []
        for i in occ:
            idx = [k for k, o in enumerate(own4) if o == i]; js = [pos4[k] for k in idx if pos4[k] is not None]
            exp = EXP.get(u4[i][0], u4[i][0]); span = ref[min(js):max(js) + 1] if js else ''
            ok = edit(exp, span) <= len(exp) // 3; hits += ok
            ctx = dec4[max(0, idx[0] - 15):idx[-1] + 16]
            rows.append('    unit %d: %s -> %r | aligned reference %r | %s | context %r' % (i, p, exp, span, 'hit' if ok else 'miss', ctx))
        n = len(occ)
        verdict = 'not met (no occurrence)' if n == 0 else 'supported' if (hits >= 2 and hits > n / 2) else 'contradicted' if (n >= 2 and hits == 0) else 'not settled'
        print('  %-6s occurrences %d, hits %d -> %s' % (p, n, hits, verdict)); print('\n'.join(rows)) if rows else None

if __name__ == '__main__':
    selftest() if '--selftest' in sys.argv else main()
