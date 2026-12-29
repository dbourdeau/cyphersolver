# compare.py: our copies of images 66 and 17 of Wien 196/2 and 106 of Wien 197 against the blind copy, number by number
import re, difflib
r = lambda p: open(p, encoding='utf-8').read()
def nums(t):
    t = '\n'.join(l.split(':', 1)[-1] if re.match(r'\d+R\.\d+:', l) else l for l in t.splitlines() if l[:1] != '#')
    t = re.sub(r'\[x[: ][^\]]*\]|«[^»]*»|\{[^}]*\}|\([^)]*\)', ' ', t); t = re.sub(r'\[ins:|\]', ' ', t)
    return [x.strip('.,:;?') for x in t.split() if re.search(r'\d|^Q$', x)]
b = re.split(r'(?m)^# (?=[ABC])', r('blind-copy/copy-image66-17-106.txt'))[1:]
B = {'66': b[0] + b[1], '17': b[2], '106': b[3]}
O = {'66': 'copies/w1962-M-1731-12-19-image066.txt', '17': 'copies/w1962-t21-1731-12-12-image017.txt', '106': 'copies/w197-Q-image106.txt'}
for k in O:
    x, y = nums(r(O[k])), nums(re.sub(r'(?m)^(A R|A L|B|C)$', '', B[k])); same = 0
    y = [z[2:] if z.startswith('a.37') else z for z in y]
    for tag, i, j, m, n in difflib.SequenceMatcher(None, x, y, False).get_opcodes():
        if tag == 'equal': same += j - i
        else: print(k, 'ours', x[i:j], 'second', y[m:n])
    print(k, 'numbers', len(x), len(y), 'same', same)
