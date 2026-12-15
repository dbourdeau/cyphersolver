"""Word-level comparison of two transcriptions of a plain text (labels f158r.1 ...). Usage: python3 -I compare_plain.py A B"""
import sys, re, unicodedata, difflib
def norm(t):
    t = re.sub(r'\[struck:[^\]]*\]', ' ', t); t = re.sub(r'\[interl\.: *([^\]]*)\]', r' \1 ', t)
    t = t.replace('[..]', ' ~ ').replace('[', '').replace(']', '')
    t = unicodedata.normalize('NFD', t); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.lower().replace('—', ' ').replace('=', '').replace("'", ' ').replace('’', ' ')
    return re.findall(r"[a-z&~]+|\d+", t)
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip() or l.startswith('#'): continue
        body = l.split('  #')[0]; lab, _, rest = body.partition(' ')
        d[lab] = norm(rest)
    return d
A, B = load(sys.argv[1]), load(sys.argv[2])
labs = sorted(set(A) | set(B), key=lambda s: (s.split('.')[0], int(s.split('.')[1])))
tot = agree = 0
for lab in labs:
    a, b = A.get(lab, []), B.get(lab, [])
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': agree += i2 - i1; tot += i2 - i1
        else: tot += max(i2 - i1, j2 - j1); print(f'{lab}\t{" ".join(a[i1:i2])}\t{" ".join(b[j1:j2])}')
print(f'# words agree {agree}/{tot} = {agree/tot:.3f}')
