"""Build reading.md from the typed readings (readings.py) by comparing each word with the key's output
(decode.py): a word whose letters differ from the key's output, or that holds a lost letter, is put in [ ]."""
import sys, re, unicodedata, difflib
sys.path.insert(0, '.')
import decode
exec(open(sys.argv[1], encoding='utf-8').read())          # defines R
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z').replace('v', 'u').replace('j', 'i')   # u/v and i/j folded, as in docs/_replay.py
def mech(k):
    t = ''.join(decode.decode(k, decode.messages()[k])).lower()
    return re.sub(r'x{3,}', '', t).rstrip('x?.').replace('v', 'u').replace('j', 'i')                 # padding X and trailing gaps of the last block
HEAD = {}
for l in open('transcription.txt', encoding='utf-8'):
    if l.startswith('@'): HEAD[l[1:].split()[0]] = l[1:].strip()
out = ['# pesqueira1920: reading', '',
 'The text the MASTUERZO key gives, word-divided. [ ] marks a word in which the key\'s output differs from the reading:',
 'a letter garbled in sending, a lost or extra letter, or a group lost; the word is mended from the copy made in 1920 where',
 'it gives the word, otherwise from the cipher (marked.tsv lists all of them with the 1920 word and page). u/v and i/j are',
 'folded. Clear words of the telegrams are left out. Padding X is left out.', '']
stats = []
for k, txt in R.items():
    m = mech(k); words = txt.split(); f = [fold(w) for w in words]; r = ''.join(f)
    sm = difflib.SequenceMatcher(None, r, m, autojunk=False)
    bad = set()
    pos = []; i = 0
    for w in f: pos.append((i, i + len(w))); i += len(w)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'equal':
            for j in range(b1, b2):
                if m[j] in '?.': bad.update(n for n, (s, e) in enumerate(pos) if s <= a1 + j - b1 < e)
            continue
        hit = [n for n, (s, e) in enumerate(pos) if s < max(a2, a1 + 1) and e > a1] or [n for n, (s, e) in enumerate(pos) if s <= a1 <= e][-1:]
        bad.update(hit)
    shown = []
    for n, w in enumerate(words):
        if n in bad:
            core = re.match(r'^(\W*)(.*?)(\W*)$', w); shown.append(f'{core.group(1)}[{core.group(2)}]{core.group(3)}')
        else: shown.append(w)
    out += [f'## {HEAD[k]}', '', ' '.join(shown), '']
    stats.append((k, len(words), len(bad)))
open('reading.md', 'w', encoding='utf-8').write('\n'.join(out))
for s in stats: print(*s)
print('total', sum(s[1] for s in stats), 'marked', sum(s[2] for s in stats))

if '--show' in sys.argv:
    for k, txt in R.items():
        m = mech(k); words = txt.split(); f = [fold(w) for w in words]; r = ''.join(f)
        sm = difflib.SequenceMatcher(None, r, m, autojunk=False)
        rep = []
        for op, a1, a2, b1, b2 in sm.get_opcodes():
            if op != 'equal': rep.append(f'{r[max(0,a1-4):a2+4]}>{m[max(0,b1-4):b2+4]}')
        print(k, ' | '.join(rep))
