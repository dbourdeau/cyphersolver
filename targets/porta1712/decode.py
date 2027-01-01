"""Apply key.tsv to transcription.txt; write decryption.txt and validation.tsv. Nothing is corrected.
    python decode.py [--check]     (--check compares with the files and writes nothing)"""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
key = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith(('#', 'figure')):
        a = l.split('\t'); key[a[0]] = (a[1], int(a[2]))
dec = ['# transcription.txt decoded with key.tsv by decode.py. Unedited. Words in clear in [ ]; no word division in the figures.']
val = ['# model: la', '# source: transcription.txt with key.tsv']
n = collections.Counter()
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip(): continue
    out = []
    for p in re.findall(r'\[[^\]]*\]|[\d ]+', l[3:]):
        if p.startswith('['): out.append(p); continue
        f = p.split(); n.update(f)
        if f: out.append(''.join(key[x][0] for x in f))
        val += ['%s\t%s' % (x, key[x][0]) for x in f]
    dec.append(l[:3] + ' '.join(out))
bad = 0
for name, t in (('decryption.txt', dec), ('validation.tsv', val)):
    t = '\n'.join(t) + '\n'
    if '--check' in sys.argv: bad += (H / name).read_text(encoding='utf-8') != t
    else: (H / name).write_text(t, encoding='utf-8', newline='\n')
# the edited reading must hold the same letters, in order, as the decode
strip = lambda s: re.sub('[^a-z]', '', s.lower().replace('j', 'i').replace('v', 'u'))
full = strip(' '.join(x[3:].replace('S.a R.a', 'sara') for x in dec[1:]))
read = strip(' '.join(x for x in (H / 'reading.md').read_text(encoding='utf-8').splitlines() if not x.startswith('#')))
words = [w for b in re.findall(r'\*\*([^*]+)\*\*', (H / 'reading.md').read_text(encoding='utf-8')) for w in b.split()]
print('\n'.join(dec)); print('figures:', sum(n.values()), 'different:', len(n), 'cipher words:', len(words))
print('reading.md has the letters of the decode:', full == read)
wrong = {k: (n[k], v[1]) for k, v in key.items() if n[k] != v[1]}
if wrong: print('uses that differ from key.tsv:', wrong)
if '--check' in sys.argv: print('check:', 'DIFFERENT' if bad else 'same')
sys.exit(bool(bad or wrong or full != read))
