# select_kcheck.py v1.0 4Dec2026 - draws the disputed, control and reference instances for the
# blind o-with-hook = k recheck (gerlach1252 batch O). Deterministic: seed fixed in PREREG.
# usage: python3 -I select_kcheck.py <fr_gerlach dir> <out.tsv>
import csv, re, sys, random, os
from collections import defaultdict

ROOT, OUT = sys.argv[1], sys.argv[2]
SEED = 20261204

def load_dec(path):
    d = {}
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        d[(r['page'], r['line'])] = r
    return d

def insts(dec):
    """yield (page,line,tok_index,label_raw,letter,word_index,word,ok_line)"""
    out = []
    for (p, l), r in dec.items():
        signs = r['signs'].split()
        words = r['letters'].split()
        nlet = sum(len(w.replace('=', '')) for w in words)
        ok = (nlet == len(signs))
        idx = 0
        for wi, w in enumerate(words):
            wl = w.replace('=', '')
            for j, ch in enumerate(wl):
                if idx + j < len(signs):
                    lab = signs[idx + j].split(':')[0]
                    out.append((p, l, idx + j, lab, ch, wi, w, ok))
            idx += len(wl)
    return out

def holes_from_reading(path):
    """(page,'Lnn') -> (n_words, set of hole word indices)"""
    res = {}
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^`([0-9]+[ab]?)\.([0-9]+)`\s*(.*)$', line.rstrip())
        if not m:
            continue
        p, ln, body = m.group(1), 'L%02d' % int(m.group(2)), m.group(3)
        body = re.sub(r'\{[^}]*\}', ' ', body)
        toks = body.split()
        hs = set(i for i, t in enumerate(toks) if t.startswith('<') or t.endswith('?') or t == '[?]')
        res[(p, ln)] = (len(toks), hs)
    return res

def checked_rows(paths):
    """(page,line) -> set of labels named in any check row (old or new, '?' stripped)"""
    s = defaultdict(set)
    for path in paths:
        if not os.path.exists(path):
            continue
        for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
            key = (r.get('page'), r.get('line'))
            for col in ('old', 'new', 'token'):
                for lab in (r.get(col) or '').split():
                    s[key].add(lab.rstrip('?'))
    return s

def pool(dec_now, dec_first, reading, checks, labels, letter, unchanged=True):
    first = {}
    for i in insts(dec_first):
        first[(i[0], i[1], i[2])] = i[3]
    out = []
    for i in insts(dec_now):
        p, l, t, lab, ch, wi, w, ok = i
        if lab.rstrip('?') not in labels or ch != letter:
            continue
        if '?' in lab or not ok:
            continue
        rd = reading.get((p, l))
        if rd is None or rd[0] != len(dec_now[(p, l)]['letters'].split()):
            continue
        if wi in rd[1]:
            continue
        if unchanged:
            if first.get((p, l, t)) != lab:
                continue
            if lab in checks.get((p, l), set()):
                continue
        out.append(i)
    return sorted(out, key=lambda x: (x[0], x[1], x[2]))

O = os.path.join(ROOT, 'O2'); L = os.path.join(ROOT, 'L2')
o_now, o_first = load_dec(os.path.join(O, 'O_pass3_v31.tsv')), load_dec(os.path.join(O, 'O_v31.tsv'))
l_now, l_first = load_dec(os.path.join(L, 'L_pass2_v31.tsv')), load_dec(os.path.join(L, 'L_v31.tsv'))
o_read = holes_from_reading(os.path.join(O, 'reading_O_pass3.md'))
l_read = holes_from_reading(os.path.join(L, 'reading_L_pass2.md'))
o_chk = checked_rows([os.path.join(O, f) for f in ('doubts_O.tsv', 'IMAGE_CHECK_O.tsv', 'SLIPCHECK_O.tsv')])
l_chk = checked_rows([os.path.join(L, f) for f in ('doubts_L.tsv', 'IMAGE_CHECK_L.tsv')])

rows = []
# 1. disputed: every OAR on O pages (all 20 were ARW in the blind pass, changed in the slip check), plus 178 L07 (ARW, slip-undecided; decode index 18, SLIPCHECK tok 23 counts word separators)
for i in insts(o_now):
    if i[3].rstrip('?') == 'OAR':
        rows.append(('disputed', 'k?', 'O', *i[:3], i[3], i[6]))
for i in insts(o_now):
    if (i[0], i[1], i[2]) == ('178', 'L07', 18):
        rows.append(('disputed', 'k?', 'O', *i[:3], i[3], i[6]))

# 2. controls on O pages, seeded draw from the pools
CTRL = [('g', ('ARW',), 12), ('k', ('HRT',), 6), ('o', ('NINE', 'LEO'), 6), ('l', ('OL', '4L'), 6),
        ('h', ('C', 'PLUS'), 6), ('d', ('SIG',), 6)]
REF = [('k', ('HRT',), 3), ('k', ('OAR',), 3), ('g', ('ARW',), 3), ('g', ('G',), 3), ('o', ('NINE',), 3),
       ('o', ('LEO',), 3), ('l', ('OL',), 3), ('l', ('4L',), 3), ('h', ('C',), 3), ('h', ('PLUS',), 3), ('d', ('SIG',), 3)]
sizes = []
for k, (letter, labs, n) in enumerate(CTRL):
    P = pool(o_now, o_first, o_read, o_chk, set(labs), letter)
    rng = random.Random(SEED * 100 + k)
    pick = rng.sample(P, min(n, len(P)))
    sizes.append(('control-O', letter, '+'.join(labs), len(P), len(pick)))
    for i in sorted(pick, key=lambda x: (x[0], x[1], x[2])):
        rows.append(('control', letter, 'O', *i[:3], i[3], i[6]))
# 3. reference exemplars from batch L (pp.110-119); the o-hook k form exists in L only as 6 sighted calls,
#    so for OAR the 'unchanged' rule is waived (recorded in PREREG)
for k, (letter, labs, n) in enumerate(REF):
    unchanged = labs != ('OAR',)
    P = pool(l_now, l_first, l_read, l_chk, set(labs), letter, unchanged=unchanged)
    rng = random.Random(SEED * 1000 + k)
    pick = rng.sample(P, min(n, len(P)))
    sizes.append(('reference-L', letter, '+'.join(labs), len(P), len(pick)))
    for i in sorted(pick, key=lambda x: (x[0], x[1], x[2])):
        rows.append(('reference', letter, 'L', *i[:3], i[3], i[6]))

with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['role', 'true_letter', 'batch', 'page', 'line', 'tok_index', 'label', 'word'])
    w.writerows(rows)
for s in sizes:
    print('\t'.join(map(str, s)))
print('rows', len(rows), 'disputed', sum(r[0] == 'disputed' for r in rows),
      'control', sum(r[0] == 'control' for r in rows), 'reference', sum(r[0] == 'reference' for r in rows))
