# Assemble the per-letter text files of brandolini1453 from the reading passes in targets/sforza1598/famC/hand/.
# usage: python work/assemble.py SRC_HAND_DIR   (run from targets/brandolini1453)
# For each letter takes the latest pass (read3 > read2), writes transcription_<REC>.txt (tokens), decryption_<REC>.txt
# (tokens through key.json, one line per cipher line, nulls dropped, unvalued signs as ?), reading_<REC>.md (the
# "## Text" section) and translation_<REC>.md (the "## English" section), and counts letters over the `read:` lines:
# read = letters outside brackets, open = inside [ ], conj = inside < > (clear text { } and sign names « » not counted).
import json, re, sys, os
SRC = sys.argv[1]
RECS = ['R5502', 'R5503', 'R5504', 'R5505', 'R5506', 'R5514', 'R5515', 'R5517', 'R5518']
K = json.load(open('key.json'))
LET = re.compile(r'[a-zàèéìòù]', re.I)

def section(txt, name):
    m = re.search(r'^## ' + name + r'[^\n]*\n(.*?)(?=^## |\Z)', txt, re.S | re.M)
    return m.group(1).strip() + '\n' if m else ''

def count(lines):
    rd = op = cj = 0
    for s in lines:
        s = re.sub(r'\{[^}]*\}', '', s); s = re.sub(r'«[^»]*»', '', s); s = re.sub(r'\([^)]*\)', '', s)
        for m in re.finditer(r'\[([^\]]*)\]|<([^>]*)>|([^\[<]+)', s):
            if m.group(1) is not None: op += len(LET.findall(m.group(1)))
            elif m.group(2) is not None:
                inner = m.group(2).split(':')[-1] if ':' in m.group(2) else m.group(2)
                cj += len(LET.findall(inner))
            else: rd += len(LET.findall(m.group(3)))
    return rd, op, cj

out = {}
for r in RECS:
    p = 3 if os.path.exists(f'{SRC}/read3_{r}.md') else 2
    txt = open(f'{SRC}/read{p}_{r}.md', encoding='utf-8').read()
    toks = [re.sub(r'^[A-Za-z0-9]+: ', '', l.rstrip('\n')) for l in open(f'{SRC}/fix{p}_{r}.txt', encoding='utf-8') if l.strip()]
    toks = [' '.join('cr' if x == '#' else x for x in l.split()) for l in toks]
    pub, seen2 = [], False
    for l in toks:
        if l.startswith('%P2') and not seen2:
            pub.append('## page 2'); seen2 = True
        pub.append(' '.join(x for x in l.split() if not x.startswith('%')))
    open(f'transcription_{r}.txt', 'w', encoding='utf-8', newline='\n').write(
        f'## {r}: tokens, one cipher line per line (legend in NOTES.md; the # token of the working files is cr here)\n'
        + '\n'.join(pub) + '\n')
    dec = []
    for l in toks:
        t = [x for x in l.split() if not x.startswith('%') and x != '|']
        dec.append(''.join(K.get(x, '?') for x in t))
    open(f'decryption_{r}.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(dec) + '\n')
    reads0 = [l[5:].strip() for l in txt.splitlines() if l.startswith('read:')]
    open(f'reading_{r}.md', 'w', encoding='utf-8', newline='\n').write(
        f'# {r}: reading (pass {p}), one cipher line per line; {{ }} clear text, « » nulls and unvalued signs, [ ] unread, '
        f'< > conjecture (<reading: key output>; a capital in the key output is a sign the reading skips), [·] a sign not read\n' + '\n'.join(reads0) + '\n')
    open(f'translation_{r}.md', 'w', encoding='utf-8', newline='\n').write(f'# {r}: English\n\n' + section(txt, 'English'))
    reads = [l[5:].strip() for l in txt.splitlines() if l.startswith('read:')]
    rd, op, cj = count(reads)
    out[r] = dict(passno=p, lines=len(reads), read=rd, open=op, conj=cj, total=rd + op + cj)
tot = {k: sum(v[k] for v in out.values()) for k in ('read', 'open', 'conj', 'total')}
out['all'] = tot
json.dump(out, open('counts.json', 'w'), indent=1)
for k, v in out.items():
    print(k, v.get('passno', ''), v['read'], v['open'], v['conj'], v['total'], '%.3f' % (v['read'] / v['total']), '%.3f' % ((v['read'] + v['conj']) / v['total']))
