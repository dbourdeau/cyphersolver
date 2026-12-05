#!/usr/bin/env python3
"""to_holdout.py v1.0 (frozen 4 Dec 2026 before any H1/H2 page is opened). Mechanical conversion only: no group, digit,
letter or word is changed; every change of form is written to CONVERSION_NOTES.

Input : CIPHER_No<N>.txt and CLEAR_No<N>.txt in the formats of the job-pack briefs (BRIEF_CIPHER.md, BRIEF_CLEAR.md):
        cipher lines  "s<scan><L|R><nn> g g g ..."      ('#' comments; catchword lines "s<scan><L|R>CW g")
        clear lines   "z<unit>_s<scan><L|R><nn> text"   ('#' comments)
Output, in <outdir>:
  scorer A format (as zablocki_test_v6_4/convert_70.py):  cipher_No<N>.txt  "label | g g g"   ('^' straight underline -> '~',
        '~' wavy -> '≈', '_a' under-letter -> 'a' appended, inner '?' moved to the end, '{clear}' inserts and '-' dropped,
        catchword lines dropped);  clear_No<N>.txt with a page marker "[s<scan>]" on its own line before each scan's text.
  tools/holdout format:  holdout_<SET>_No<N>.txt (groups separated by spaces; '?' for a doubtful group; '|' where a
        braced clear insert stood; underline marks dropped) and reference_<SET>_No<N>.txt (the clear text lines, '#'
        lines and line labels removed, '[word?]' kept as 'word').
Run: python3 -I to_holdout.py <SET> <N> <cipher file> <clear file> <outdir>
"""
import re, sys, os

SET, N, CF, KF, OUT = sys.argv[1:6]
os.makedirs(OUT, exist_ok=True)
notes = []


def conv_scorer(lab, g):
    o = g
    if '_+' in g:
        g = g.replace('_+', ''); notes.append(f'{lab} {o}->{g} (non-letter under-mark dropped)')
    g = g.replace('~', '≈').replace('^', '~').replace('_', '')
    if g.endswith('.'):
        g = g[:-1]; notes.append(f'{lab} {o}->{g} (written dot after group dropped)')
    if g in ('-', '--', ''):
        notes.append(f'{lab} dropped {o!r} (dash, not a group: rule N1)'); return None
    core = g.lstrip('~≈')
    if '?' in core[:-1] or core.count('?') > 1:
        pre = g[:len(g) - len(core)]
        m = re.match(r'^([0-9?]+)([a-z]?)\??$', core)
        if m:
            new = pre + m.group(1).replace('?', '') + m.group(2) + '?'
            notes.append(f'{lab} {o}->{new} (inner doubt mark moved to the end, digits kept as read)'); g = new
    return g


sc, ho = [], []
for l in open(CF, encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    l = l.split(' #')[0].rstrip('\n')
    t0 = l.split()
    lab = t0[0]
    if lab.endswith('CW'):
        continue
    body = l[len(lab):]
    parts = re.split(r'(\{[^}]*\})', body)
    gs = []
    for p in parts:
        if p.startswith('{'):
            notes.append(f'{lab} clear insert {p} -> break'); ho.append('|'); continue
        for g in p.split():
            x = conv_scorer(lab, g)
            if x:
                gs.append(x)
                ho.append('?' if x.endswith('?') else x.lstrip('~≈'))
    sc.append(lab + ' | ' + ' '.join(gs))
open(os.path.join(OUT, f'cipher_No{N}.txt'), 'w', encoding='utf-8').write('\n'.join(sc) + '\n')
while ho and ho[0] == '|':
    ho.pop(0)
while ho and ho[-1] == '|':
    ho.pop()
open(os.path.join(OUT, f'holdout_{SET}_No{N}.txt'), 'w', encoding='utf-8').write(' '.join(ho) + '\n')

clear, ref, page = [], [], None
for l in open(KF, encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    l = l.rstrip('\n').split(' #')[0]
    lab, _, txt = l.partition(' ')
    m = re.match(r'z(\d+)_s(\d+)([LR])', lab)
    if not m:
        notes.append(f'clear line without a label kept as text: {lab[:20]}'); txt = l
    else:
        pg = f'[s{m.group(2)}]'
        if pg != page:
            clear.append(pg); page = pg
    txt = txt.strip()
    if txt.startswith('['):
        nt = re.sub(r'^\[([^\]]*?)\??\]', r'\1', txt); notes.append(f'{lab} leading [..] unbracketed (would read as a page marker)'); txt = nt
    clear.append(txt)
    ref.append(re.sub(r'\[([^\]]*?)\??\]', r'\1', txt))
open(os.path.join(OUT, f'clear_No{N}.txt'), 'w', encoding='utf-8').write('\n'.join(clear) + '\n')
open(os.path.join(OUT, f'reference_{SET}_No{N}.txt'), 'w', encoding='utf-8').write('\n'.join(ref) + '\n')
open(os.path.join(OUT, f'CONVERSION_NOTES_{SET}_No{N}.txt'), 'w', encoding='utf-8').write(
    f'Mechanical conversion by to_holdout.py v1.0 for {SET} No {N}. No reading changed.\n' + '\n'.join(notes) + '\n')
print(SET, N, 'scorer groups', sum(len(x.split('|', 1)[1].split()) for x in sc), 'holdout tokens', len(ho), 'notes', len(notes))
