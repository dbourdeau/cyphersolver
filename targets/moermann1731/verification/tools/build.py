# build.py key.tsv copies_dir out_dir : checks the readings against the copies number by number, counts the words, writes reading/ and COUNTS.txt
import sys, re, os, unicodedata, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from readings_src import R
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[0].isdigit(): key[r[0]] = (r[1], r[2] == 'yes')
TITLE = {
 'L1-1731-09-08': 'Mörmann to the Elector Karl Albrecht, Vienna, 8 September 1731 (images 129 right-133 left)',
 'L2-1731-09-12': 'Mörmann to the Elector, Vienna, 12 September 1731 (images 133 right-147 left)',
 'L2ps-1731-09-12': 'Postscript bound after the draft of 12 September 1731 (images 147 right-148 right)',
 'L3-1731-09-15': 'Mörmann to the Elector, Vienna, 15 September 1731, day read with doubt (images 149 right-152 left)',
 'L4-1731-09-19': 'Mörmann to the Elector, Vienna, 19 September 1731 (images 153 right-157 right)',
 'L5-1731-09-22': 'Mörmann to the Elector, Vienna, 22 September 1731 (images 158 right-166 right)',
 'L6-undated': 'Leaf without a date (image 167 left)'}
HEAD = '''**Bold** = in cipher. {word} = probable: a value of grade C or D, or a meaning given from the context. [word] = supplied. ‹number› = open. Numbers that only add an ending to a clear word are bold and not counted. Only the passages with cipher are given; "..." stands for clear text left out. The clear text is copied quickly and is less certain than the numbers. Spelling is partly normalised.'''
def toks(name):
    out = []
    for l in open(f'{sys.argv[2]}/{name}.txt', encoding='utf-8'):
        if l[0] == '#' or ':' not in l: continue
        l = re.sub(r'\[x[^\]]*\]', ' ', l.split(':', 1)[1]); l = re.sub(r'\{[^}]*\}', ' ', l)
        out += l.split()
    return out
def norm(s):
    s = s.lower().replace('ö', 'oe').replace('ü', 'ue').replace('ä', 'ae').replace('ß', 'ss')
    return ''.join(c for c in s if c.isalpha())
rows = []; words = ['piece\tnumbers\tword\tstate']; low = []
for name, txt in R.items():
    used = []; n = dict(S=0, P=0, U=0, O=0, N=0)
    def f(m):
        a = m.group(1).split('|'); fl = a[2] if len(a) > 2 else ''
        ns = re.sub(r'\[[^\]]*\]', '', a[0]).split(); used.extend(ns)
        br = re.findall(r'\[\d+ (?:left|right)\]', a[0])
        vals = [key.get(x, ('', False)) for x in ns]
        sure = all(v[1] for v in vals)
        if not fl: fl = 'S' if sure else 'P'
        if fl == 'S' or not (len(a) > 2):
            d = norm(''.join(v[0].split('/')[0] for v in vals if v[0] != '(null)'))
            q = difflib.SequenceMatcher(None, d, norm(a[1])).ratio()
            if q < 0.99: low.append(f'{name}\t{a[0]}\t{d}\t{a[1]}\t{q:.2f}\t{fl}')
        n[fl] += 1; words.append(f'{name}\t{" ".join(ns)}\t{a[1]}\t' + dict(S='sure', P='probable', U='supplied', O='open', N='ending, not counted')[fl])
        w = {'S': a[1], 'N': a[1], 'P': '{' + a[1] + '}', 'U': '[' + a[1] + ']', 'O': '‹' + a[1] + '›'}[fl]
        return f'**{w}**' + (' ' + ' '.join(br) if br else '')
    out = re.sub(r'<([^>]*)>', f, txt)
    c = toks(name)
    if used != c:
        for i, (x, y) in enumerate(zip(used, c)):
            if x != y: print('MISMATCH', name, i, used[max(0, i-3):i+4], c[max(0, i-3):i+4]); break
        else: print('LENGTH', name, len(used), len(c), used[-3:], c[-3:])
    t = n['S'] + n['P'] + n['U'] + n['O']
    rows.append((name, len(c), t, n['S'], n['P'], n['U'], n['O'], n['N']))
    d = f'{sys.argv[3]}/reading'; os.makedirs(d, exist_ok=True)
    open(f'{d}/{name}.md', 'w', encoding='utf-8').write(f'# {TITLE[name]}\n\nBayHStA, Gesandtschaft Wien 196/1.\n\n{HEAD}\n\n' + out.replace('\n', '\n\n') + '\n')
rows.append(('together',) + tuple(sum(r[i] for r in rows) for i in range(1, 8)))
s = 'piece\tnumbers\tcipher words\tsure\tprobable\tsupplied\topen\tshare sure\tendings not counted\n'
for r in rows: s += '\t'.join(map(str, r[:7])) + f'\t{int(1000 * r[3] / r[2]) / 1000:.3f}\t{r[7]}\n'
v = f'{sys.argv[3]}/verification'; os.makedirs(v, exist_ok=True)
open(f'{v}/COUNTS.txt', 'w', encoding='utf-8').write(s); open(f'{v}/words.tsv', 'w', encoding='utf-8').write('\n'.join(words) + '\n')
print(s); print('\n'.join(low))
