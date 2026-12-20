"""Strict share of cipher units read: a word-code or spelled unit counts only when the frozen key and the code
table give the clear-copy word unchanged. Not counted: spelled groups that differ from the clear copy (i/j allowed),
the unread unit, units under glare, and occurrences of codes whose readings conflict (listed below).
The 25 Sep letter is taken from the post-test layer: the hand alignment posttest/clear_alignment_25sep.tsv and the
transcription corrections in posttest/corrections.tsv (13 Nov 2026); 43-19 is thousand in both letters.
    python targets/carleton1782/measure_strict.py
Two rules are printed. "13 Nov 2026" is the original count (every occurrence of a code in CONFLICT is a hole).
"20 Dec 2026" (maintainer decisions in NOTES.md, 20 Dec 2026):
  - a code with one value fixed by an occurrence where the clear copy agrees and fitting the letter-column structure
    (KEYED) is read at every occurrence where that value makes sense, also where the clear copy has another word of the
    same sense (has/have, thence/there, this/the, who/whom, on/in/near, is just/has been); 2-5 where the sense wants
    French (2-6) stays a hole;
  - codes whose value cannot be fixed (11-1 an/any) and codes whose clear-copy value contradicts the structure with no
    mechanical explanation (23-6, 12-4, 8-13, 17-4, 46-8, 29-30) are holes at every occurrence;
  - word codes partly under the glare on p. 11B are read when the visible figure fits the clear-copy word's column;
    the obscured prefix of reduce stays a hole;
  - spelled groups: the one-digit rule of README Conventions (the Army List page is the period key; each slip seen on
    the image, 20 Dec 2026 for Clinton and 6 Sep, 14 Nov 2026 on both copies for 25 Sep), q written with the u cell
    (25 Sep encoder's convention, both copies of require, fo. 125 Susquehannah), and the period spellings Wabache and
    aggreed."""
import csv
from pathlib import Path
F = Path(__file__).resolve().parent
CONFLICT = {'22-19', '9-8', '13-14', '2-5', '46-9', '9-19', '23-6', '49-9', '2-2', '11-1', '5-22'}
key = {}
for l in (F / 'key/armylist_titlepage_1778.txt').read_text(encoding='utf-8').splitlines():
    if '\t' in l and not l.startswith('#'):
        n, s = l.split('\t', 1); key[int(n)] = ''.join(c.lower() for c in s if c.isalpha() or c == '&')
def spell(t):
    try: return ''.join(key[int(a)][int(b) - 1] for a, b in (v.split('-') for v in t.split()))
    except (KeyError, IndexError): return '?'
norm = lambda s: ''.join(c for c in s.lower() if c.isalpha()).replace('j', 'i')
KEYED = {'22-19': 'thence', '9-8': 'has', '13-14': 'on', '46-9': 'just', '9-19': 'this', '5-22': 'who', '33-9': 'is',
         '2-5': 'engagement', '49-9': 'intelligence', '2-2': 'by'}
HOLE20 = {'11-1', '23-6', '12-4', '8-13', '17-4', '46-8', '29-30'}
EMEND = {  # one-digit slips: transcribed group -> corrected group (whole spelled unit)
    '16-12 16-15 16-16 16-8 16-8 16-8 16-12 16-11 16-14 16-15 16-16': '16-12 16-15 16-16 16-3 16-8 16-8 16-12 16-11 16-14 16-15 16-16',
    '18-2 18-6 19-1 2-12 11-1 11-3 7-10': '18-2 18-6 19-1 2-12 11-2 11-3 7-10',
    '20-8 20-6 20-9 20-15 20-14 20-8': '20-8 20-6 20-9 20-15 20-13 20-8',
    '18-5 6-1 6-1 18-9 18-6 18-6 18-3': '18-1 6-1 6-1 18-9 18-6 18-6 18-3',
    '13-10 13-3 13-18': '13-10 13-3 13-10',
    '26-10 26-9 26-20 26-8 26-12 26-15 26-10 26-12 26-28 26-15': '26-10 26-9 26-20 26-8 26-13 26-15 26-10 26-12 26-28 26-15',
    '26-15 26-8 26-15 26-9 26-8 26-7 26-4 26-19 26-28 26-28 26-19 26-4': '26-15 26-8 26-15 26-8 26-8 26-7 26-4 26-19 26-28 26-28 26-19 26-4'}
SPELLING = {'wabache': 'wabashe', 'aggreed': 'agreed'}   # period spellings of the cipher
def read20(kind, toks, clear, note):
    if kind == 'U': return False
    if kind == 'W':
        if toks in HOLE20: return False
        if toks in KEYED: return not (toks == '2-5' and norm(clear) == 'french')
        return True                                   # glare units included (visible figure fits)
    out = norm(spell(EMEND.get(toks, toks)))
    out = SPELLING.get(out, out)
    c = norm(clear)
    return out == c or out == c.replace('q', 'u')
def tally20(units):
    n = good = 0
    for kind, toks, clear, note in units:
        if kind not in ('W', 'S', 'U'): continue
        n += 1; good += read20(kind, toks, clear, note)
    return good, n
def tally(units):
    n = good = 0
    for kind, toks, clear, note in units:
        if kind not in ('W', 'S', 'U'): continue
        n += 1
        if kind == 'U' or 'glare' in note: continue
        if kind == 'S' and norm(spell(toks)) != norm(clear): continue
        if kind == 'W' and toks in CONFLICT: continue
        good += 1
    return good, n
cl = [(r['kind'], r['tokens'], r['clear'], r['note']) for r in csv.DictReader((F / 'clinton_1782-02-22/alignment.tsv').open(encoding='utf-8'), delimiter='\t')]
s6 = []
for l in (F / 'carleton_1782-09-06/alignment.tsv').read_text(encoding='utf-8').splitlines():
    if l[:2] in ('W\t', 'S\t', 'C\t'):
        k, t, c = l.split('\t'); s6.append((k, t, c.split(' (')[0], ''))
s25 = []
fix = {int(r['unit']): r['now'].split(' (')[0] for r in csv.DictReader((F / 'posttest/corrections.tsv').open(encoding='utf-8'), delimiter='\t')
       if r['letter'] == 'carleton_1782-09-25' and r['tokens'] != '22-19'}
for r in csv.DictReader((F / 'posttest/clear_alignment_25sep.tsv').open(encoding='utf-8'), delimiter='\t'):
    o, k, c, t = int(r['order']), r['kind'], r['clear_p102'], fix.get(int(r['order']), r['tokens'])
    if o in (7, 194): c = c[:-1]                      # the final letter is the next unit (17-17 y, 23-1 g)
    if o in (8, 195): k = 'S'                          # boundary letters spelled on the key
    if o == 1: c = 'duplicate'                         # heading, 3-4 = duplicate in the 6 Sep letter
    if o in (66, 67, 68): c = {66: 'to', 67: 'pines', 68: 'creek'}[o]   # cipher only, read
    if o == 19: c = 'principal'                        # p.102 principle, B.146 p.54 Principal
    s25.append((k, t, c, r['note']))
for rule, fn in (('13 Nov 2026', tally), ('20 Dec 2026', tally20)):
    print(f'rule of {rule}:')
    tot = [0, 0]
    for name, u in (('clinton_1782-02-22', cl), ('carleton_1782-09-06', s6), ('carleton_1782-09-25', s25)):
        g, n = fn(u); tot[0] += g; tot[1] += n
        print(f'  {name}: {g} of {n} cipher units read strictly ({g / n:.3f}), {n - g} holes')
    print(f'  all three: {tot[0]} of {tot[1]} ({tot[0] / tot[1]:.3f})')
import sys
if '--holes' in sys.argv:
    for name, u in (('clinton_1782-02-22', cl), ('carleton_1782-09-06', s6), ('carleton_1782-09-25', s25)):
        for kind, toks, clear, note in u:
            if kind in ('W', 'S', 'U') and not read20(kind, toks, clear, note): print(name, kind, toks, clear, note, sep='\t')
