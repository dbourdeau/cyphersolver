#!/usr/bin/env python3
"""Compare the blind shape transcription with texts/no*_signs.txt, line by line.
Usage: python compare.py            (reads only files of this target; prints to stdout)
The name map is written by hand from the sign descriptions in ../key.tsv. '#1'/'#2' are matched with the
letters' double cross in any coding, so that the count of agreements does not depend on the e/n question;
the one-bar / two-bar split is tested separately in test_double_cross.py."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TX = os.path.join(HERE, '..', 'texts')
DC = {'#?', 'H', '#'}
MAP = {'#1': DC, '#2': DC, 'xe': {'ae'}, 'th': {'A'}, 'phi': {'Ph'}, 'qo': {'Ph'}, 'q': {'Q'}, 'q_': {'1', 'qe'}, 'b': {'6'},
 '6+': {'P'}, 'tb': {'Bf', 'Eb'}, 'll': {'u'}, 'U': {'z0'}, '|=': {'F'}, 'oo': {'oo'}, 'oo+': {'Qt'}, 'o-o': {'zz'}, 'Eo': {'et'},
 '9': {'n9'}, 'gj': {'PER'}, '8g': {'g9t', 'TT', 't3'}, 'P-': {'Pk', 'Sp', 'Y'}, 'P=': {'Lk'}, '$p': {'CHE'}, '&': {'rx', 'rr'}, 'n,': {'ni'},
 'ws': {'Wc'}, 'w': {'w'}, 'm': {'m'}, 'm.a': {'M~'}, 'm2': {'zm'}, 'mf': {'QSTI'}, 'Mf': {'Ms', 'N-M'}, 'l2': {'il'},
 'xf': {'G', 'Yh'}, 't3': {'NON', 'z3'}, 'd3': {'ANC'}, 'T2': {'T'}, '<>q': {'dm'}, 'SQ': {'z0', 'o'}, 'SQq': {'u7'},
 'SQt': {'N-boxx', 'N-box'}, 'SQ.': {'N-box', 'BXd'}, '-SQ-': {'BX'}, 'tri': {'Dl'}, 'tri.': {'Dld', 'QSTO'}, 'tri/': {'Dld', 'QSTO', 'Dx'},
 'v': {'V'}, 'v-': {'V+', 'N-A'}, 'v+': {'QLO'}, 'AS': {'N-tri', 'Dx'}, 'al': {'N-Rh'}, 'At': {'SM', 'Ap', 'A+'}, 'J+': {'QUAL'}, 'H=': {'BOX', 'DI'},
 '-||-': {'HH', 'DI'}, '8s': {'8l', 'r8'}, '-8-': {'8b'}, '#th': {'A'}, 'XX': {'XX', '⁂'}, '=': {'eq', '=', 'F2'}, '-:-': {'X71'}, '+': {'+'},
 'o': {'o', 'Q'}, 'x': {'x'}, 't': {'t'}, 'y': {'y'}, 'R': {'R'}, 'B': {'B'}, 'D': {'D'}, 'K': {'K'}, '4': {'4', 'g4'}, 'E': {'E'}, 'psi': {'psi'},
 'pi': {'pi'}, 'd': {'ff', 'FF', 'dd'}, 'lam': {'L'}, '8': {'8', 'N8'}, '47': {'N47'}, '50': {'N50'}, '53': {'N53'}, '58': {'N58'}, '67': {'N67'},
 '85': {'N85'}, '86': {'N86'}, '88': {'N88'}, '89': {'N89'}}
def load_blind(name='blind_transcription.txt'):
    out = {}; cur = None
    for ln in open(os.path.join(HERE, name), encoding='utf-8'):
        ln = ln.strip()
        if not ln or ln.startswith('# '): continue
        if ln.startswith('@'): cur = ln[1:].split()[0]; out[cur] = []; continue
        for k in ln.replace('[', ' ').replace(']', ' ').split():
            if k != '|': out[cur].append(k.rstrip('?') or k)
    return out
# leaves outside the blind transcription
NOT_BLIND = {('85', 'f168v'), ('87', 'f179r'), ('90', 'f185v')}

def load_signs(no):
    out = []
    for ln in open(os.path.join(TX, 'no%s_signs.txt' % no), encoding='utf-8'):
        if not ln.strip() or ln.startswith('#'): continue
        lid, codes = ln.rstrip('\n').split('\t')
        if (no, lid.split(':')[0].split('.')[0]) in NOT_BLIND: continue
        out += [(lid, i + 1, c) for i, c in enumerate(codes.split())]
    return out
def align(a, b, same):
    n, m = len(a), len(b); D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): D[i][0] = i
    for j in range(m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + (0 if same(a[i-1], b[j-1]) else 1.1), D[i-1][j] + 1, D[i][j-1] + 1)
    i, j, out = n, m, []
    while i or j:
        if i and j and abs(D[i][j] - D[i-1][j-1] - (0 if same(a[i-1], b[j-1]) else 1.1)) < 1e-6: out.append((i-1, j-1)); i -= 1; j -= 1
        elif i and abs(D[i][j] - D[i-1][j] - 1) < 1e-6: out.append((i-1, None)); i -= 1
        else: out.append((None, j-1)); j -= 1
    return out[::-1]
def pairs(no, blind=None):
    a = (blind or load_blind())[no]; b = load_signs(no)
    return a, b, align(a, b, lambda x, y: y[2] in MAP.get(x, ()))
if __name__ == '__main__':
    bl = load_blind(); T = [0] * 4
    for no in bl:
        a, b, al = pairs(no, bl); ok = sub = ins = dele = 0; rows = []
        for i, j in al:
            if i is None: dele += 1; rows.append('  only in file : %s.%d %s' % b[j])
            elif j is None: ins += 1; rows.append('  only in blind: %s after %s' % (a[i], rows and 'previous' or 'start'))
            elif b[j][2] in MAP.get(a[i], ()): ok += 1
            else: sub += 1; rows.append('  differ       : %s.%d file %s / blind %s' % (*b[j], a[i]))
        print('no. %s: blind %d signs, file %d; paired and same %d, paired and different %d, only blind %d, only file %d' % (no, len(a), len(b), ok, sub, ins, dele))
        if '-q' not in sys.argv: print('\n'.join(rows))
        T = [x + y for x, y in zip(T, (ok, sub, ins, dele))]
    print('TOTAL same %d, different %d, only blind %d, only file %d; agreement on paired signs %.2f%%' % (*T, 100 * T[0] / (T[0] + T[1])))
