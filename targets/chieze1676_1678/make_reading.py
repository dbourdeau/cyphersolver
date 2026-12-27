import re, sys
sys.path.insert(0, '.')
import decode
gs = decode.parse()
dec = {}
rows = [l.rstrip('\n').split('\t') for l in open('decryption.txt', encoding='utf-8') if not l.startswith('#')]
HEAD = {1:'Madrid, 26 August 1676 (scans 0014-0015)',2:'Madrid, 1676; the date is not read (working list: 20 May 1676) (scan 0051)',
3:'Madrid, 20 May 1677 (scan 0058)',4:'Madrid, 1 July 1677 (scans 0059-0060)',5:'Madrid, 15 July 1677 (scans 0061-0062)',
6:'29 July 1677, date from the working list (scans 0064, 0066)',7:'21 October 1677, date from the working list (scan 0086)',
8:'Madrid, 18 November 1677 (scans 0089-0090; the working list had 5 November)',9:'Madrid, 6 May 1678 (scans 0126-0127)',
10:'20 May 1678, date from the working list (scans 0129, 0131-0132)',11:'17 June 1678, date from the working list (scans 0144-0145)',
12:'8 October 1678, date from the working list (scan 0169)'}
out = ['# Chièze to Gaspar Fagel, 1676-1678: reading of the cipher passages', '',
'Written from `decryption.txt` by a script, then checked by eye. Text inside ⟦ ⟧ was in figures; text outside is written in clear',
'on the page (only as much as the transcription carries, with "..." where it is cut). Spelling inside ⟦ ⟧ is that of the figures:',
'no accents, u/v and i/j as the key gives them (the key does not separate them), no added punctuation. Word division follows the',
'reading. [x] = letter supplied or corrected against the figure (reason in `corrections.tsv`); {…} is not used: three-digit codes',
'are given as words. [?] = unread or doubtful (see NOTES.md, "Doubtful and unread groups").', '']
i = 0
cur = None
para = []
def flush():
    global para
    if para:
        t = ' '.join(para)
        t = re.sub(r'⟧ ⟦', ' ', t)
        for a, b in (('com te ', 'comte '), ('mai tres', 'maitres'), ('incessam ment', 'incessamment'), ('par loit', 'parloit'), ('{struck: que}', '[que struck]'), ('com- me', 'comme')):
            t = t.replace(a, b)
        out.append(t); out.append('')
    para = []
ri = 0
prev = None
for g in gs:
    if g['letter'] != cur:
        flush()
        cur = g['letter']; prev = None
        out.append(f'## Letter {cur}: {HEAD[cur]}'); out.append('')
    pg, ln = g['ref'].split()
    if prev is not None:
        ppg, pln = prev
        cont = (pg == ppg and ln.isdigit() and pln.isdigit() and int(ln) - int(pln) <= 1) or (pg != ppg and ln in ('01','02','1','2'))
        if ln == 'M1' and pln != 'M1':
            para.append('… [margin, keyed by a mark to line 10, "qu\'il vouloit":]')
        elif pln == 'M3' and ln != 'M3':
            para.append('[end of margin] …')
        elif not cont and not (ln.startswith('M') and pln.startswith('M')):
            para.append('…')
    prev = (pg, ln)
    if 'clear' in g:
        c = g['clear']
        if para and para[-1].endswith('-') and not para[-1].endswith('⟧'):
            para[-1] = para[-1][:-1] + c
        else:
            para.append(c)
        continue
    r = rows[ri]; ri += 1
    assert r[1] == g['ref'], (r, g['ref'])
    rd = r[4]
    if rd.startswith('+'):
        # attach to previous cipher word
        para[-1] = para[-1][:-1] + rd[1:] + '⟧'
        continue
    para.append('⟦' + rd + '⟧')
flush()
open('reading_fr.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
