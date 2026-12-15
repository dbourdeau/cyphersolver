"""e8_label_units.py -- are the manuscript's one-word labels compatible with single units of the cipher C7?  e8_PREREG.md.
usage: PYTHONUTF8=1 python e8_label_units.py   (writes results/e8.json)
"""
import os, sys, json, random, hashlib, collections, statistics
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b7_generators as g7, e1_labels as e1


def observed():
    meta, pages, same = e1.load()
    text = [w for p in pages.values() for ln in p['lines'] for w in ln]
    lab = [w for p in pages.values() for w in p['labels']]
    T = set(text)
    return {'label_tokens': len(lab), 'text_tokens': len(text), 'share_in_text': sum(w in T for w in lab) / len(lab),
            'len_label': statistics.mean(map(len, lab)), 'len_text': statistics.mean(map(len, text)),
            'len_ratio': statistics.mean(map(len, lab)) / statistics.mean(map(len, text))}


def simulate(seed, par):
    skel, metas = g7._real(); c = g7.SlotCipher7(seed, **par); pages = c.generate(skel, metas)
    words = [w for p in pages for ln in p['lines'] for w in ln['words']]; T = set(words); mt = statistics.mean(map(len, words))
    letters = sorted(u for u in c.table['A'] if len(u) == 1); pairs = sorted(c.bigrams); nomen = sorted(c.nomen)
    freq = collections.Counter(w for v in c.streams.values() for w in v)
    rng = random.Random(seed * 17 + 3); out = {}
    for name, units, wts in (('L', letters, None), ('P', pairs, None), ('W', nomen, None), ('Wf', nomen, [freq[w] for w in nomen])):
        hit = 0; ln = 0; n = 20000
        for _ in range(n):
            u = rng.choices(units, wts)[0] if wts else rng.choice(units)
            f = rng.choice(c.table[rng.choice('AB')][u]); hit += f in T; ln += len(f)
        out[name] = {'share_in_text': hit / n, 'len_ratio': ln / n / mt, 'units': len(units)}
    return out


def main():
    par = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    R = {'prereg_sha256': hashlib.sha256(open(os.path.join(_HERE, 'e8_PREREG.md'), 'rb').read()).hexdigest(), 'observed': observed(), 'seeds': {}}
    for s in range(1, 6): R['seeds'][s] = simulate(s, par)
    R['classes'] = {}; o = R['observed']
    for k in ('L', 'P', 'W', 'Wf'):
        a = statistics.mean(R['seeds'][s][k]['share_in_text'] for s in R['seeds']); b = statistics.mean(R['seeds'][s][k]['len_ratio'] for s in R['seeds'])
        R['classes'][k] = {'share_in_text': a, 'len_ratio': b, 'share_ok': abs(o['share_in_text'] - a) <= 0.10, 'len_ok': abs(o['len_ratio'] - b) <= 0.10 * b}
    R['reading'] = 'U' if any(v['share_ok'] and v['len_ok'] for v in R['classes'].values()) else 'V or between'
    json.dump(R, open(os.path.join(_HERE, 'results', 'e8.json'), 'w'), indent=1)
    print(json.dumps({k: R[k] for k in ('observed', 'classes', 'reading')}, indent=1))


if __name__ == '__main__':
    main()
