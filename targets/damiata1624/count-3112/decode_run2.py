"""Every way to cut the second figure run of R60 (f. 138r) with the Biermann-Bosbach key, with no digit left over.
Run from anywhere: python decode_run2.py"""
import io, os, re
UP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
K = {}
for l in io.open(os.path.join(UP, 'key_R60_biermann_bosbach.txt'), encoding='utf-8'):
    m = re.match(r'^([\d|]+) - (.*)$', l.strip())
    if m:
        for c in m[1].split('|'): K[c] = m[2]
def cuts(s):
    if not s: return [[]]
    r = []
    if s[0] in '25': r += [['(%s null)' % s[0]] + x for x in cuts(s[1:])]
    if s[:2] in K and len(s) >= 2: r += [['%s=%s' % (s[:2], K[s[:2]])] + x for x in cuts(s[2:])]
    if s[:3] in K and len(s) >= 4: r += [['%s+%s=[%s]' % (s[:3], s[3], K[s[:3]])] + x for x in cuts(s[4:])]
    return r
run = io.open(os.path.join(UP, 'r60_digits.txt')).read().split()[1]
assert run.endswith('02')
print(run, '; the final 02 taken as the closing flourish "C-2" of ciphertext.txt')
for c in cuts(run[:-2]): print(' '.join(c))
