"""Apply Kvant's blind key (resultat.json 'nyckel', pairs of digits) to every chain of his corpus D (kedjor.tsv).
A '?' marks the digit before it as unsure and '#' an illegible digit: the digit as transcribed is decoded first, then every digit 0-9 is tried there, and the readings whose pairs all have a key value
are listed. '#' (illegible) and '.' groups (29.21 and the like) are shown as they stand."""
import json, os, re, itertools
DEP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../research/kvant_zenodo_2026-12-05/texeira1670')
key = {k: v.lower() for k, v in json.load(open(os.path.join(DEP, 'resultat.json')))['nyckel'].items()}
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(DEP, 'D_corpus/D/kedjor.tsv'), encoding='utf-8')][1:]
def dec(ch):
    if len(ch) % 2: return None
    out = ''
    for i in range(0, len(ch), 2):
        p = ch[i:i + 2]
        if p not in key: return None
        out += key[p]
    return out
def options(ch):
    if '.' in ch:
        parts = [p for p in ch.split('.') if p]
        return ['.'.join(dec(p) or '[%s]' % p for p in parts)]
    # '?' marks the digit before it as unsure (it is not a digit); '#' stands for an illegible digit
    c0 = []; q = []
    for c in ch:
        if c == '?':
            if c0: q.append(len(c0) - 1)
        else:
            if c == '#': q.append(len(c0))
            c0.append(c)
    first = dec(''.join(c0)) if '#' not in c0 else None
    ch = ''.join(c0)
    if not q:
        d = dec(ch); return [d if d else '[odd/unkeyed %s]' % ch]
    if len(q) > 2: return ['[%d unsure digits]' % len(q)]
    res = [first] if first else []
    for digs in itertools.product('0123456789', repeat=len(q)):
        c = list(ch)
        for i, d in zip(q, digs): c[i] = d
        d = dec(''.join(c))
        if d and d not in res: res.append(d)
    return res or ['[no keyed reading]']

if __name__ == '__main__':
    for r in rows:
        r += [''] * 4
        print('%s\t%s\t%s\t%s' % (r[0], r[1], r[2], ' | '.join(options(r[2]))))
