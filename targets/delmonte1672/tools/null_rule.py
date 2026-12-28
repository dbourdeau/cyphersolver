"""Null-after-name rule check on the decryption (escalation pass of this project, second round, 28 Dec 2026).

The system note says every three-digit name of the list f. 259r in these letters is followed by a null (3, 80-82,
84-88). This script lists every three-digit token of the unedited parse (dudout/decryption.txt) with the token after
it, and then tries, for each run where the rule fails, the other segmentations of the same digits that keep
two-digit table codes and put a null after every three-digit code.
Result (28 Dec 2026, second round): f. 133 run 7 has one rule-keeping parse, 04 202 81 11 107 88, but the image of the
table (t. 10 f. 259r, Foli@ 3634 view 260) has no entry 107 (nothing between 106 and 111), so it is rejected and the
first parse 04 202 81 111 07 88 (con Francia amici de) stands, de unresolved.
Run from the repository root: python targets/delmonte1672/tools/null_rule.py
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
T = os.path.join(ROOT, 'targets', 'delmonte1672')
NULLS = {'3', '80', '81', '82', '84', '85', '86', '87', '88'}
table = json.load(open(os.path.join(T, 'dudout', 'test', 'KEY-f261.json'), encoding='utf-8'))
table = table.get('codes', table) if isinstance(table, dict) else table
names = json.load(open(os.path.join(T, 'dudout', 'nomenclator_f259.json'), encoding='utf-8'))['codes']
two = {k for k in table if len(k) == 2} | {'3'}


def parses(digits):
    """All segmentations into 2-digit table codes, the 1-digit null 3, and 3-digit names each followed by a null."""
    out = []

    def go(i, acc):
        if i == len(digits):
            out.append(acc)
            return
        if digits[i] == '3':
            go(i + 1, acc + ['3'])
        if digits[i:i + 2] in two and len(digits[i:i + 2]) == 2:
            go(i + 2, acc + [digits[i:i + 2]])
        if len(digits) - i >= 3 and digits[i] in '12345':
            c = digits[i:i + 3]
            for n in sorted(NULLS, key=len):
                if digits[i + 3:i + 3 + len(n)] == n:
                    go(i + 3 + len(n), acc + [c, n])
    go(0, [])
    return out


bad = []
total = 0
for line in open(os.path.join(T, 'dudout', 'decryption.txt'), encoding='utf-8'):
    m = re.search(r'#(\d+) .*?\[ ([0-9 ]+) \]', line)
    if not m:
        continue
    toks = m.group(2).split()
    for i, t in enumerate(toks):
        if len(t) == 3:
            total += 1
            nxt = toks[i + 1] if i + 1 < len(toks) else 'END'
            if nxt not in NULLS:
                bad.append((line.split('|')[0].strip(), toks))
print(f'three-digit tokens: {total}; not followed by a null: {len(bad)}')
for where, toks in bad:
    d = ''.join(toks)
    print(f'\n{where}: parsed {" ".join(toks)}')
    for p in parses(d):
        gloss = ' '.join(f'<{names.get(c, "not in the transcribed list")}>' if len(c) == 3
                         else ('.' if c in NULLS else str(table.get(c, '?'))) for c in p)
        print(f'  rule-keeping parse: {" ".join(p)}  =  {gloss}')
