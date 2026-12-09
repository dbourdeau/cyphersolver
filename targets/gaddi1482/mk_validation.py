"""Write validation.tsv (cipher token TAB reading letter) for docs/_validate.py from transcription.txt and
reading/xlix8_reading.md, using replay.py's hole sizes. Signs with no key value outside holes read '?'.
python mk_validation.py"""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import replay

def letters(s):
    s = unicodedata.normalize('NFD', s.lower())
    return [c for c in s if c.isascii() and (c.isalpha() or c == '#')]

out = ['# model: it-cinquecento', '# source: transcription.txt (N1-N6) + reading/xlix8_reading.md',
       '# note: XLIX 8 cipher stretches; unread holes and signs with no value are ?; clear text left out']
lines = {}
for ln in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
    m = re.match(r'^(N\d):\s*(.*)$', ln.strip())
    if m:
        lines[m.group(1)] = re.sub(r'<[^>]*>', ' ', m.group(2)).split()
rd = replay.reading()
for lab, ls in replay.BLOCKS.items():
    toks = [t.rstrip('?') for l in ls for t in lines[l]]
    raw = [x for x in re.findall(r'^reading: (.*)$', open(os.path.join(HERE, replay.SOURCES['reading']), encoding='utf8').read(), re.M)][list(replay.BLOCKS).index(lab)]
    raw = re.sub(r'«[^»]*»', ' ', raw).replace('(?)', '')
    n = iter(replay.HOLE_SIGNS[lab])
    raw = re.sub(r'\[\.\.\.(?: \d+)?\]|\[29\]', lambda m: '#' * next(n), raw)
    L = letters(raw.replace('[', '').replace(']', ''))
    i = 0
    for t in toks:
        if L[i] == '#':
            out.append(f'{t}\t?'); i += 1; continue
        if t not in replay.KEY:
            out.append(f'{t}\t?'); continue
        out.append(f'{t}\t{L[i]}'); i += 1
    assert i == len(L), (lab, i, len(L))
open(os.path.join(HERE, 'validation.tsv'), 'w', encoding='utf8').write('\n'.join(out) + '\n')
print(len(out) - 3, 'pairs')
