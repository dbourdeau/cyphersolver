"""Build the settled transcription of the 1758 runs from A (lead agent) and H (blind helper).
Rules (written 10 Dec 2026 before any decode of these runs):
 1. identical readings with no doubt mark -> taken;
 2. a group listed in SETTLED below -> the reading settled by the lead agent on the image (no key used);
 3. otherwise merged digit by digit: equal digits kept, a digit read by one reader where the other has x is kept,
    differing digits become x; alternatives a|b are reduced to the alternative both readers allow, if exactly one;
    every group produced by rule 3 is marked '?' (doubtful).
 Marks under groups: A's mark, else H's.
Usage: python3 -I settle.py A.txt H.txt > S_1758.txt"""
import sys, re

SETTLED = {  # (label, position 1-based): reading, reason
    ('f75v.1', 5): ('615', 'first digit has the straight stem of 6 (as 196 on the same line), no curl of 5'),
    ('f75v.5', 6): ('335?', 'last digit 5 or 6, faint; undecided'),
    ('f75v.7', 3): ('16x?', 'last digit faint (3, 5 or 6)'),
    ('f75v.7', 8): ('5x8?', 'middle digit faint (3 or 5)'),
    ('f75v.7', 9): ('5x5?', 'middle digit faint (1 or 4)'),
    ('f75v.9', 3): ('3x8?', 'middle digit faint'),
    ('f75v.9', 7): ('3x1?', 'middle digit faint (0 or 6)'),
    ('f75v.10', 4): ('x07?', 'first digit faint'),
    ('f75v.11', 3): ('x64?', 'first digit faint'),
    ('f75v.11', 4): ('x63?', 'last digit is 3 on the image; first faint'),
    ('f75v.11', 5): ('41x?', 'last digit faint'),
    ('f75v.11', 8): ('7x?', 'second digit faint'),
    ('f75v.11', 9): ('42x?', 'last digit faint'),
    ('f75v.12', 1): ('465', 'crossed 4 then 65, clear at zoom'),
    ('f75v.12', 2): ('x0x?', 'faint'),
    ('f75v.12', 6): ('1xx?', 'faint'),
    ('f75v.12', 7): ('xxx?', 'faint'),
    ('f75v.12', 8): ('x?', 'faint'),
    ('f75v.12', 10): ('78?', 'possible faint digit before 78'),
    ('f75v.13', 1): ('405', '4 with stem, 0, 5'),
    ('f75v.13', 8): ('82', 'closed loops of 8'),
    ('f75v.16', 5): ('563', 'last digit open 3'),
    ('f75v.17', 1): ('28x?', 'last digit 3 or 9 under an underline'),
    ('f76r.3', 4): ('x93?', 'first digit 3 or 8'),
    ('f76r.3', 5): ('600', '6 0 0 with a stroke under, as 600 on f75v.17'),
    ('f76r.4', 1): ('635', 'last digit 5 with its flag'),
    ('f76r.9', 8): ('4x0?', 'middle digit 0 or 3'),
    ('f76r.9', 9): ('425', 'first digit is the crossed 4 (as 454 on f77r.7), not 1'),
    ('f76r.10', 2): ('6x0?', 'middle digit 3 or 5'),
    ('f76r.10', 4): ('638?', 'first digit faint'),
    ('f76r.11', 4): ('618?', 'first digit faint'),
    ('f76r.11', 5): ('1x9?', 'middle digit 0 or 6'),
    ('f76r.12', 1): ('18x?', 'last digit faint'),
    ('f76r.12', 2): ('5x3?', 'middle digit faint'),
    ('f76r.12', 3): ('4x9?', 'middle digit faint'),
    ('f76r.12', 8): ('448', 'first digit is the crossed 4'),
    ('f76r.13', 2): ('29x?', 'last digit 4 or 7'),
    ('f76r.13', 6): ('12x?', 'last digit faint'),
    ('f76r.13', 9): ('x79?', 'first digit 3 or 8'),
    ('f76r.14', 1): ('6x4?', 'middle digit faint'),
    ('f76r.14', 2): ('7x?', 'second digit faint'),
    ('f77r.2', 5): ('515', 'both 5s carry the curl of 5 (as 577 on the same line)'),
    ('f77r.7', 8): ('454', 'first digit is the crossed 4, unlike the 1 of 158 beside it'),
    ('f77v.10', 7): ('31x?', 'last digit 3 or 8'),
    ('f77v.11', 1): ('664', 'middle digit is the looped 6 of this hand (as 666 on f78v.4)'),
    ('f78v.2', 10): ('191', '9 with its tail at zoom'),
    ('f78v.5', 9): ('275', 'last digit has the curled flag of 5'),
}

CLEARS = {}   # label of the cipher line a CLEAR line precedes -> CLEAR lines (taken from A, to keep run boundaries)

def load(p, keep_clear=False):
    d = {}; pend = []
    for l in open(p, encoding='utf-8'):
        if l.startswith('CLEAR'):
            pend.append(l.rstrip('\n')); continue
        if l.startswith('#') or not l.strip():
            continue
        parts = l.split('#')[0].split()
        d[parts[0]] = parts[1:]
        if keep_clear and pend:
            CLEARS[parts[0]] = pend
        pend = []
    if keep_clear and pend:
        CLEARS['END'] = pend
    return d

def split(g):
    m = re.match(r'([^_^{]*)(.*)', g)
    return m.group(1), m.group(2)

def merge(a, h):
    sa, sh = set(a.rstrip('?').split('|')), set(h.rstrip('?').split('|'))
    common = sa & sh
    if len(common) == 1:
        return common.pop() + '?'
    a1, h1 = sorted(sa)[0], sorted(sh)[0]
    if len(a1) != len(h1):
        return 'x' * max(len(a1), len(h1)) + '?'
    out = ''
    for x, y in zip(a1, h1):
        out += x if x == y else (y if x == 'x' else (x if y == 'x' else 'x'))
    return out + '?'

A, H = load(sys.argv[1], True), load(sys.argv[2])
print('# SETTLED transcription of the 1758 cipher runs, 22PO/A/4 (ff. 75r-78v, Moras to Perou 15 May 1758; f. 91r,')
print('# Massiac to Perou 12 June 1758). A = lead agent, H = blind helper (both Claude Opus 5.5); settled by code/settle.py.')
print('# ? = doubtful (counted as unread in the test); x = unread digit. Marks under groups kept as transcribed.')
for lab in A:
    a, h = A[lab], H.get(lab, [])
    out = []
    for i, ga in enumerate(a):
        gh = h[i] if i < len(h) else 'x'
        ba, ma = split(ga); bh, mh = split(gh)
        mark = ma or mh
        if (lab, i + 1) in SETTLED:
            b = SETTLED[(lab, i + 1)][0]
        elif ba == bh and not re.search(r'[x?|]', ba):
            b = ba
        else:
            b = merge(ba, bh)
        out.append(b + mark if mark and not b.endswith('?') else (b[:-1] + mark + '?' if mark else b))
    for c in CLEARS.get(lab, []):
        print(c)
    print(lab, ' '.join(out))
for c in CLEARS.get('END', []):
    print(c)
