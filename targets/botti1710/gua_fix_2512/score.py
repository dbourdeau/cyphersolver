"""GUA-FIX-01 scoring: one decode of the frozen corrected transcription with the unchanged key, compared
with the folder transcription, per letter (record). Controls: 5,000 key shuffles at seeds 20261112 and 7;
5,000 shuffled-ciphertext runs at each seed. python3 -I score.py <freeze_dir> <orig_transcription_dir> <out_dir>
"""
import sys, pathlib, random, json, collections
fz, orig, out = map(pathlib.Path, sys.argv[1:4])
sys.path.insert(0, str(fz))
import gdecode as G

key = G.load_key(fz / 'key_unchanged.tsv')
ref = {}
for l in (fz / 'reference_v1.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip():
        continue
    f, r, s = l.split('\t')
    ref[(f, r)] = s.replace(' ', '')
# rows whose code-token count differs before/after: before-reference override ('!' = spurious token, always E)
BEFORE_OVERRIDE = {('R8715_T001', 'C06'): 'fareu!npassoallapatria'}
EXCLUDE_PAGES = set()  # all pages scored; '#' in the reference marks what is not scored

def codes(path):
    rows = {}
    for lab, groups in G.decode_file(path, key):
        rows[lab] = [c for g, its in groups for t, c in its if t == 'code']
    return rows

files = sorted(p.name for p in (fz / 'transcription_corrected').glob('*.txt'))
A = {f[:10]: codes(fz / 'transcription_corrected' / f) for f in files}
B = {f[:10]: codes(orig / f) for f in files}

def score(rows_by_file, k, before=False):
    per = collections.defaultdict(lambda: collections.Counter())
    for f, rows in rows_by_file.items():
        rec = f[:5]
        for lab, cs in rows.items():
            r = ref[(f, lab)]
            if before and (f, lab) in BEFORE_OVERRIDE:
                r = BEFORE_OVERRIDE[(f, lab)]
            if before and len(r) != len(cs) and set(r) == {'#'}:
                r = '#' * len(cs)  # unscored duplicate rows
            assert len(r) == len(cs), (f, lab, len(r), len(cs), before)
            for c, want in zip(cs, r):
                if want == '#':
                    continue
                got = k.get(c)
                if got is None:
                    per[rec]['N'] += 1
                elif want != '!' and got == want:
                    per[rec]['S'] += 1
                else:
                    per[rec]['E'] += 1
    return per

def pct(c):
    n = c['S'] + c['E'] + c['N']
    return 100.0 * c['S'] / n if n else 0.0

res = {}
before = score(B, key, before=True)
after = score(A, key)
tot = lambda per: sum(per.values(), collections.Counter())
res['before'] = {r: dict(c) for r, c in before.items()}
res['after'] = {r: dict(c) for r, c in after.items()}
res['before_all'] = dict(tot(before)); res['after_all'] = dict(tot(after))
# informative only (not the figure of record): 17 -> q
kq = dict(key); kq['17'] = 'q'
res['after_17q_informative'] = {r: dict(c) for r, c in score(A, kq).items()}
res['after_17q_all_informative'] = dict(tot(score(A, kq)))
# changed tokens
chg = []
for f in A:
    for lab in A[f]:
        a, b = A[f][lab], B[f][lab]
        if a != b:
            chg.append((f, lab, ' '.join(b), ' -> ', ' '.join(a)))
res['rows_changed'] = len(chg)

real = pct(tot(after))
LET = sorted(key)  # the 21 ciphertext-only codes
vals = [key[c] for c in LET]
ctrl = {}
for seed in (20261112, 7):
    rng = random.Random(seed)
    ks = []
    for _ in range(5000):
        v = vals[:]; rng.shuffle(v)
        k2 = dict(zip(LET, v))
        ks.append(pct(tot(score(A, k2))))
    # shuffled ciphertext: permute all code tokens across the three letters, decode with the real key
    flat = [(f, lab, i) for f in A for lab in A[f] for i in range(len(A[f][lab]))]
    allc = [A[f][lab][i] for f, lab, i in flat]
    cs_scores = []
    for _ in range(5000):
        sh = allc[:]; rng.shuffle(sh)
        S = {f: {lab: list(A[f][lab]) for lab in A[f]} for f in A}
        for (f, lab, i), c in zip(flat, sh):
            S[f][lab][i] = c
        cs_scores.append(pct(tot(score(S, key))))
    ctrl[seed] = {
        'key_shuffle_max': max(ks), 'key_shuffle_mean': sum(ks) / len(ks),
        'key_shuffle_ge_real': sum(1 for x in ks if x >= real),
        'ct_shuffle_max': max(cs_scores), 'ct_shuffle_mean': sum(cs_scores) / len(cs_scores),
        'ct_shuffle_ge_real': sum(1 for x in cs_scores if x >= real),
        'real_rank_among_ct_shuffles': 1 + sum(1 for x in cs_scores if x > real),
    }
res['real_after_pct'] = real
res['real_before_pct'] = pct(tot(before))
res['controls'] = ctrl
out.mkdir(parents=True, exist_ok=True)
(out / 'scores.json').write_text(json.dumps(res, indent=1), encoding='utf-8')
(out / 'changed_rows.tsv').write_text('\n'.join('\t'.join(x) for x in chg) + '\n', encoding='utf-8')
print(json.dumps({k: res[k] for k in res if k != 'controls'}, indent=1))
print(json.dumps(ctrl, indent=1))
