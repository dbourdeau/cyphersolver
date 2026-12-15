"""Replay the checks for targets/redcode1898. Run from this folder: python3 -I check.py
1. Lee's 8 Apr 1898 additive: every glossed group minus 450 equals the number the clerk wrote below it (recorded in the settled table).
2. Order: one-word glosses sorted by codebook number should be in alphabetical order if the 1876 code is one-part.
   Prints the share of concordant pairs and every adjacent inversion.
3. Reruns the frozen Woodford test and the post-hoc Hanna test and compares them with the stored results."""
import os, re, json, subprocess, sys, itertools
here = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(here, 'verification')
rows = []
for fn in ('settled_tokens.tsv', 'settled_tokens_batch2.tsv'):
    for l in open(os.path.join(V, fn)).read().splitlines()[1:]:
        r = l.split('\t'); r += [''] * (7 - len(r)); rows.append(r)
# 1
add = [r for r in rows if r[3] == '450']
ok = all(int(r[2]) - 450 == int(r[4]) for r in add)
print('1. additive 450 groups: %d, arithmetic consistent: %s' % (len(add), ok))
# 2
one = {}
for r in rows:
    g = r[5].lower()
    if r[4].isdigit() and re.fullmatch(r'[a-z]+', g): one.setdefault(int(r[4]), g)
items = sorted(one.items())
pairs = list(itertools.combinations(items, 2))
conc = sum(1 for (n1, g1), (n2, g2) in pairs if (g1 <= g2))
print('2. one-word glosses: %d distinct numbers; concordant pairs %d of %d (%.4f)' % (len(items), conc, len(pairs), conc / len(pairs)))
for (n1, g1), (n2, g2) in zip(items, items[1:]):
    if g1 > g2: print('   adjacent inversion: %05d %s > %05d %s' % (n1, g1, n2, g2))
# 3
def run(script, cwd):
    return json.loads(subprocess.run([sys.executable, '-I', script], cwd=cwd, capture_output=True, text=True, check=True).stdout)
w = run('test_woodford.py', V); ws = json.load(open(os.path.join(V, 'RESULT_woodford.json')))
print('3. Woodford rerun identical to stored result: %s (PASS=%s, Weber rule %d of %d, best other %d, identity %d)' % (w == ws, w['PASS'], w['weber_rule_score'], w['groups'], w['best_other'], w['identity_score']))
h = run('test_hanna.py', os.path.join(V, 'posthoc')); hs = json.load(open(os.path.join(V, 'posthoc', 'RESULT_hanna.json')))
print('   Hanna post-hoc rerun identical: %s (straight numbers %d of %d; Madrid rule %d)' % (h == hs, h['identity_score'], h['groups'], h['weber_rule_score']))
