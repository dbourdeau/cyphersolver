"""e9_cost.py -- size of C7's table against period key sizes in this repository's profiles. See e9_PREREG.md."""
import glob, hashlib, json, os, statistics, sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import b7_generators as g7


def table_sizes(seed, par):
    skel, metas = g7._real(); c = g7.SlotCipher7(seed, **par)
    T = sum(len(v) for v in c.table['A'].values())
    forms = {f for lang in c.table for v in c.table[lang].values() for f in v}
    pages = c.generate(skel, metas)
    words = {w for p in pages for ln in p['lines'] for w in ln['words']}
    ntok = sum(len(ln['words']) for p in pages for ln in p['lines'])
    return {'units': len(c.table['A']), 'T': T, 'T2': len(forms), 'U': len(words & forms), 'types': len(words), 'tokens': ntok}


def period():
    rows = []
    for f in glob.glob(os.path.join(_HERE, '..', '*', 'profile.json')):
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        s = d.get('system') or {}
        ys = [x.get('year') for x in d.get('documents') or [] if isinstance(x.get('year'), (int, float))]
        if not ys: continue
        ds = s.get('distinct_symbols'); ne = (s.get('nomenclator') or {}).get('entries') if isinstance(s.get('nomenclator'), dict) else None
        rows.append({'target': d.get('target'), 'year': min(ys), 'distinct': ds if isinstance(ds, (int, float)) else None,
                     'entries': ne if isinstance(ne, (int, float)) else None})
    return rows


def band(rows, key, ymax):
    v = sorted((r[key], r['target'], r['year']) for r in rows if r[key] is not None and r['year'] <= ymax)
    if not v: return {'n': 0}
    x = [a for a, _, _ in v]
    return {'n': len(x), 'median': statistics.median(x), 'p95': x[int(0.95 * (len(x) - 1))], 'max': x[-1], 'top3': v[-3:][::-1]}


def main():
    par = json.load(open(os.path.join(_HERE, 'b7_params_C.json')))['params']
    R = {'prereg_sha256': hashlib.sha256(open(os.path.join(_HERE, 'e9_PREREG.md'), 'rb').read()).hexdigest()}
    S = [table_sizes(s, par) for s in range(1, 6)]
    R['c7'] = {k: statistics.mean(x[k] for x in S) for k in S[0]}; R['c7']['unused_share'] = 1 - R['c7']['U'] / R['c7']['T2']
    rows = period(); R['profiles_with_year'] = len(rows)
    R['period'] = {k + str(y): band(rows, k, y) for k in ('distinct', 'entries') for y in (1500, 1700)}
    T = R['c7']['T']; m15 = R['period']['distinct1500'].get('max'); m17 = R['period']['distinct1700'].get('max')
    R['ratio_T_max15'] = T / m15; R['ratio_T_max17'] = T / m17
    R['reading'] = ('within period practice' if T <= 2 * m15 else 'large, but within later practice' if T <= m17
                    else 'outside recorded practice' if T >= 10 * m15 else 'between')
    json.dump(R, open(os.path.join(_HERE, 'results', 'e9.json'), 'w', encoding='utf-8'), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main()
