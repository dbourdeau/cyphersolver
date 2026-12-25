#!/usr/bin/env python3
"""Does the shape of the double cross (one bar / two bars) predict its value (e / n)?
Forms: blind_transcription.txt (blind) and second_pass_forms.txt (not blind, reported apart).
Values, test A: the letter that the older readings (texts/*_reading.md, made by sense, with the forms not separated)
have at the same place, found by aligning the reading with the decryption by program. Control A: the form labels are
shuffled inside each letter, 20,000 times, fixed seed; also the best constant guess.
Values, test B: no reading of the tested letters used. A letter-trigram model is trained on the decryption of no. 87
only (its e/n come from the slip of the time); the other letters are scored with the forms as found and with the forms shuffled.
Usage: python test_double_cross.py"""
import math, os, random, re, sys, unicodedata
from collections import Counter
import compare as C
sys.path.insert(0, os.path.join(C.HERE, '..'))
from decode import load_key
KEY = load_key(); DOC = {'166': 'f166'}
def name(no): return DOC.get(no, 'no' + no)
def signs(no):
    return [(a.split('\t')[0], i + 1, c) for a in open(os.path.join(C.TX, name(no) + '_signs.txt'), encoding='utf-8') if a.strip() and not a.startswith('#')
            for i, c in enumerate(a.rstrip('\n').split('\t')[1].split())]
def reading(no):
    t = open(os.path.join(C.TX, name(no) + '_reading.md'), encoding='utf-8').read()
    m = re.search(r'^## Reading[^\n]*\n(.*?)^## Translation', t, re.S | re.M)
    if not m: return ''
    t = re.sub(r'⟨[^⟩]*⟩', ' ', m.group(1)); t = re.sub(r'\([^)]*\)', ' ', t); t = re.sub(r'\[[.\s\d]*\]', ' ', t)
    t = re.sub(r'\[\??\d+ = [^\]]*\]', ' ', t); t = re.sub(r'(?m)^(\d\. )?f\. \d+[rv]( [AB])?:', ' ', t)
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if 'a' <= c <= 'z')
    return t.replace('j', 'i').replace('v', 'u')
def stream(no):
    out = []
    for k, (l, i, c) in enumerate(signs(no)):
        kind, v = KEY.get(c, ('letter', '?'))
        if kind == 'mark' or kind == 'code' and c not in ('N85', 'N86', 'N89'): continue  # the readings write 85, 86, 89 as plain words
        if kind in ('word', 'code'):
            v = v.split('|')[0]
            out += [({x}, k) for x in v.lower().replace(' ', '').replace('v', 'u')]
        elif c in ('#?', 'H', '#'): out.append(({'e', 'n'}, k))
        elif v == '?': out.append((set(), k))
        elif '|' in v or len(v) == 1: out.append((set(v.split('|')), k))
        else: out += [({x}, k) for x in v]
    return out
def values(no):
    s, r = stream(no), reading(no); val = {}
    if not r: return val
    for i, j in C.align(r, s, lambda x, y: x in y[0]):
        if i is not None and j is not None and signs_c[no][s[j][1]][2] in ('#?', 'H', '#') and r[i] in 'en': val[s[j][1]] = r[i]
    return val
def forms():
    blind, late = {}, {}; bl = C.load_blind()
    for no in bl:
        a, b, al = C.pairs(no, bl)
        blind[no] = {j: a[i][1] for i, j in al if i is not None and j is not None and a[i] in ('#1', '#2') and b[j][2] in C.DC}
    for ln in open(os.path.join(C.HERE, 'second_pass_forms.txt'), encoding='utf-8'):
        if ln.startswith('#') or not ln.strip(): continue
        no, line, f = ln.rstrip('\n').split('\t')
        idx = [k for k, (l, i, c) in enumerate(signs(no)) if l == line and c == '#?']; f = f.split()
        assert len(idx) == len(f), (no, line, len(idx), len(f)); late.setdefault(no, {}).update(zip(idx, f))
    return blind, late
signs_c = {no: signs(no) for no in ('71', '73', '77', '82', '85', '86', '87', '90', '166')}
if __name__ == '__main__':
    blind, late = forms(); P = {'1': 'e', '2': 'n'}; allv = {no: values(no) for no in signs_c}
    tot = sum(c == '#?' for no in signs_c for _, _, c in signs_c[no])
    nb = sum(signs_c[no][k][2] == '#?' for no in blind for k in blind[no]); nl = sum(map(len, late.values()))
    print("'#?' signs in the files: %d; form read blind %d, form read later %d, no form %d" % (tot, nb, nl, tot - nb - nl))
    rng = random.Random(1572)
    def run(label, F, only):
        data = [(no, F[no][k], v, k) for no in F if no in only for k, v in sorted(allv[no].items()) if k in F[no]]
        hit = sum(P[f] == v for _, f, v, _ in data); n = len(data); base = max(Counter(v for _, _, v, _ in data).values())
        by = {}
        for no, f, v, _ in data: by.setdefault(no, []).append((f, v))
        best = 0; ge = 0; s = 0; N = 20000
        for _ in range(N):
            h = 0
            for g in by.values():
                fs = [f for f, _ in g]; rng.shuffle(fs); h += sum(P[f] == v for f, (_, v) in zip(fs, g))
            s += h; best = max(best, h); ge += h >= hit
        print('%s: %d of %d agree (%.1f%%); constant guess %d; shuffled forms: mean %.1f, best %d of %d runs, runs as good %d' % (label, hit, n, 100 * hit / n, base, s / N, best, N, ge))
        for f in '12': print('   form %s: e %d, n %d' % (f, sum(a == f and v == 'e' for _, a, v, _ in data), sum(a == f and v == 'n' for _, a, v, _ in data)))
        for no, f, v, k in data:
            if P[f] != v: print('   against: %s %s.%d form %s, reading has %s' % (name(no), *signs_c[no][k][:2], f, v))
    print('\nTest A, values from the older readings')
    run('blind forms, nos. 71 85 86 90', blind, ('71', '85', '86', '90'))
    run('later forms (not blind), other leaves', late, tuple(late))
    d87 = {k: signs_c['87'][k][2] for k in blind['87']}; ok = sum({'H': '1', '#': '2'}[c] == blind['87'][k] for k, c in d87.items())
    print('no. 87, blind forms against the H / # coding of the file: %d of %d the same' % (ok, len(d87)))
    for k, c in d87.items():
        if {'H': '1', '#': '2'}[c] != blind['87'][k]: print('   differs: %s.%d file %s, form %s' % (*signs_c['87'][k], blind['87'][k]))
    print('\nTest B, trigram model from the decryption of no. 87 only')
    def seq(no, F):
        out = []
        for k, (l, i, c) in enumerate(signs_c[no]):
            kind, v = KEY.get(c, ('letter', '?'))
            if kind in ('mark', 'code') or v == '?': out.append(' '); continue
            if c in ('#?', 'H', '#'): out.append(P[F[k]] if F and k in F else {'H': 'e', '#': 'n'}.get(c, '*'))
            elif kind == 'word': out += list(v.split('|')[0].lower().replace(' ', '').replace('v', 'u'))
            else: out += list(v.split('|')[0])
        return ''.join(out)
    tr = seq('87', None); A = 26; c3 = Counter(tr[i:i+3] for i in range(len(tr) - 2)); c2 = Counter(tr[i:i+2] for i in range(len(tr) - 1)); c1 = Counter(tr)
    def p(x, y, z):
        p1 = (c1[z] + .5) / (len(tr) + .5 * A); p2 = (c2[y+z] + 3 * p1) / (c1[y] + 3); return (c3[x+y+z] + 3 * p2) / (c2[x+y] + 3)
    def score(t): return sum(math.log(p(*t[i:i+3])) for i in range(len(t) - 2) if '*' not in t[i:i+3])
    use = ('71', '85', '86', '90'); real = sum(score(seq(no, blind[no])) for no in use); sh = []
    for _ in range(2000):
        s = 0
        for no in use:
            ks = sorted(blind[no]); fs = [blind[no][k] for k in ks]; rng.shuffle(fs); s += score(seq(no, dict(zip(ks, fs))))
        sh.append(s)
    m = sum(sh) / len(sh); sd = (sum((x - m) ** 2 for x in sh) / len(sh)) ** .5
    print('log-likelihood with the forms as found %.1f; shuffled forms mean %.1f, sd %.1f, best of %d %.1f; z = %.1f' % (real, m, sd, len(sh), max(sh), (real - m) / sd))
    sw = sum(score(seq(no, {k: '21'[int(f) - 1] for k, f in blind[no].items()})) for no in use)
    print('with the two values exchanged %.1f' % sw)
