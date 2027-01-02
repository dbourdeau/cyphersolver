"""Apply key.tsv to transcription.txt; write decryption.txt and validation.tsv. Nothing is corrected.
    python decode.py [--check]     (--check compares with the files and writes nothing)"""
import collections, pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
rd = lambda f: (H / f).read_text(encoding='utf-8')
key = {}
for l in rd('key.tsv').splitlines():
    if l and not l.startswith(('#', 'group')):
        a = l.split('\t'); key[a[0]] = (a[1], int(a[2]), a[3].startswith('doubtful'))
dec = ['# transcription.txt decoded with key.tsv by decode.py. Unedited. Words in clear in [ ]; - between groups; ? after a doubtful value.']
val = ['# model: fr-1600-letters', '# source: transcription.txt with key.tsv']
n = collections.Counter(); full = ''
for l in rd('transcription.txt').splitlines():
    if l.startswith('#') or not l.strip(): continue
    out = []
    for p in re.findall(r'\[[^\]]*\]|[\d ]+', l[4:]):
        if p.startswith('['): out.append(p); full += p; continue
        f = p.split(); n.update(f)
        if f: out.append('-'.join(key[x][0] + '?' * key[x][2] for x in f)); full += ''.join(key[x][0] for x in f)
        val += ['%s\t%s' % (x, key[x][0]) for x in f]
    dec.append(l[:5] + ' '.join(out))
bad = 0
for name, t in (('decryption.txt', dec), ('validation.tsv', val)):
    t = '\n'.join(t) + '\n'
    if '--check' in sys.argv: bad += rd(name) != t
    else: (H / name).write_text(t, encoding='utf-8', newline='\n')
# the edited reading must hold the same letters, in order, as clear text + decode
strip = lambda s: re.sub('[^a-zéèàâêôûç]', '', s.lower().replace('j', 'i').replace('v', 'u'))
noacc = lambda s: strip(s).translate(str.maketrans('éèàâêôûç', 'eeaaeouc'))
body = '\n'.join(x for x in rd('reading.md').split('\n---')[0].splitlines() if not x.startswith('#'))
words = [w for b in re.findall(r'\*\*([^*]+)\*\*', body) for w in re.findall(r"[^\s']+'?", b)]
print('\n'.join(dec))
print('groups:', sum(n.values()), 'different:', len(n), 'cipher words:', len(words), 'marked doubtful:', sum('?' in w for w in words))
same = noacc(full) == noacc(body); print('reading.md has the letters of the letter and its decode:', same)
if not same:
    a, b = noacc(full), noacc(body); i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), 0); print(a[i-20:i+20], '|', b[i-20:i+20])
wrong = {k: (n[k], v[1]) for k, v in key.items() if n[k] != v[1]}
if wrong: print('uses that differ from key.tsv:', wrong)
if '--check' in sys.argv: print('check:', 'DIFFERENT' if bad else 'same')
sys.exit(bool(bad or wrong or not same))
