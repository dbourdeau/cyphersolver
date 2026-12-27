"""Measure the power-test runs in out/: letters recovered, real vs shuffled controls, and the score the true key gets
under each solver's own objective (to tell a search failure from an objective that cannot pick the plaintext).
Usage: python measure.py   (prints a markdown table and writes out/summary.json)"""
import os, sys, re, json, glob
from difflib import SequenceMatcher
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault('POWER_INPUT', os.path.join(HERE, 'inputs', 'c_P1.txt'))
sys.argv = [sys.argv[0], 'la-letters']
import numpy as np
import homsolve, flexsolve, polysolve
M = homsolve.M

def seqmatch(a, b):
    return sum(m.size for m in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / len(b)

def positional(a, b):
    return sum(x == y for x, y in zip(a, b)) / len(b) if len(a) == len(b) else None

def true_score(s, info):
    plain = info['plain']
    if s in ('hom', 'col', 'homfix'):
        x = np.array([M.alpha.index(c) for c in plain])
        return M.score_idx(x) / max(1, len(plain) - M.order + 1)
    if s == 'flex':
        G = flexsolve.groups()
        key = [[0] * 10 for _ in range(10)]; starts = [0] * 10
        for a, num in info['key'].items():
            key[int(num[1])][int(num[0])] = M.alpha.index(a)
        single = [flexsolve.NONE] * 10; single[int(info['null'])] = flexsolve.NULL
        for a, d in info['single'].items(): single[int(d)] = M.alpha.index(a)
        nlet = sum(len(g) for g in G) / 1.6
        txt = re.sub('[^a-z]', '', flexsolve.decode_text(G, key, starts, single))
        return flexsolve.decode(G, key, starts, single) / nlet, txt
    if s == 'poly':
        lines = [l.strip() for l in open(os.environ['POWER_INPUT'], encoding='utf-8') if l.strip() and not l.startswith('#')]
        digs = [int(c) for c in ''.join(lines)]
        a = {d: [] for d in range(1, 10)}
        for x, d in info['assign'].items(): a[int(d)].append(M.alpha.index(x))
        sc, txt = polysolve.decode(digs, a, want_text=True)
        return sc / sum(1 for d in digs if d), txt

rows = []
for f in sorted(glob.glob(os.path.join(HERE, 'out', '*_*_P*.txt'))):
    s, h, p = os.path.basename(f)[:-4].split('_')
    out = open(f, encoding='utf-8').read()
    m = re.search(r'real=(-?[\d.]+) shuffled=\[(.*?)\]', out)
    if not m: continue
    real = float(m.group(1)); ctrl = [float(x) for x in re.findall(r'-?\d+\.\d+', m.group(2))]
    text = out.split('\n')[1].strip().split('   key:')[0]
    info = json.load(open(os.path.join(HERE, 'inputs', f'{h}_{p}.json')))
    plain = info['plain']
    os.environ['POWER_INPUT'] = os.path.join(HERE, 'inputs', f'{h}_{p}.txt')
    letters = re.sub('[^a-z]', '', text)
    pos = positional(letters, plain); sm = seqmatch(letters, plain)
    # chance level: the same measure against the other passages' plaintexts of the same hypothesis
    others = [json.load(open(g))['plain'] for g in glob.glob(os.path.join(HERE, 'inputs', f'{h}_P*.json')) if not g.endswith(f'_{p}.json')]
    chance_sm = np.mean([seqmatch(letters[:len(o)], o[:len(letters)]) for o in others])
    chance_pos = np.mean([sum(x == y for x, y in zip(letters, o)) / min(len(letters), len(o)) for o in others])
    ts = true_score(s, info); ttxt = None
    if isinstance(ts, tuple): ts, ttxt = ts
    rows.append(dict(solver=s, hyp=h, passage=p, letters=len(plain), figures=info['figures'], real=real, ctrl=ctrl,
                     beats=real > max(ctrl), gap=real - max(ctrl), true=float(ts), pos=pos, sm=sm,
                     chance_pos=float(chance_pos), chance_sm=float(chance_sm),
                     true_key_recovery=(seqmatch(ttxt, plain) if ttxt else None), text=text,
                     elapsed=re.search(r'elapsed=(\d+)', out).group(1) if 'elapsed=' in out else None))
json.dump(rows, open(os.path.join(HERE, 'out', 'summary.json'), 'w'), indent=1)
print('| solver | hyp | passage | letters/figures | recovered (positional) | recovered (aligned) | chance (aligned) | real | best control | real beats all controls | gap | true-key score | true key decodes |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in rows:
    pos = f"{100*r['pos']:.0f}%" if r['pos'] is not None else 'n/a'
    tk = f"{100*r['true_key_recovery']:.0f}%" if r['true_key_recovery'] is not None else '100%'
    print(f"| {r['solver']} | {r['hyp']} | {r['passage']} | {r['letters']}/{r['figures']} | {pos} | {100*r['sm']:.0f}% | {100*r['chance_sm']:.0f}% | "
          f"{r['real']:.3f} | {max(r['ctrl']):.3f} | {'yes' if r['beats'] else 'no'} | {r['gap']:+.3f} | {r['true']:.3f} | {tk} |")
