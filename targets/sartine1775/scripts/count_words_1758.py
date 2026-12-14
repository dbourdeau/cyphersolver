"""Strict word count of the 1758 reading (reading_1758.md style: tables with a French column), by the same rule as
scripts/count_words.py: a word is a hole if it holds '[' or '{', is followed by '(?)' or '(p)', or rests (by letter
alignment with the decode) on a group listed in --holes. '[null]' is not a word. The faded lines f75r.3-7, given in the
reading as one summary row, count as one hole per cipher group (49), since their words cannot be divided.
Usage, from targets/sartine1775:
python3 -I scripts/count_words_1758.py reading_1758.md key/key_v2.tsv transcriptions/1758_cipher_settled.txt [--holes 28,91,...]"""
import os, re, subprocess, sys, tempfile
reading, keyp, trans = sys.argv[1:4]
holes = sys.argv[sys.argv.index('--holes') + 1] if '--holes' in sys.argv else ''
key = {}
for l in open(keyp, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    f = l.rstrip('\n').split('\t'); key[f[0]] = f[1]
cells, faded = [], 0
for l in open(reading, encoding='utf-8'):
    m = re.match(r'\| (f\d+[rv]\.[\d-]+) \| (.*?) \| .* \|$', l.rstrip('\n'))
    if not m: continue
    fr = m.group(2)
    if fr.startswith('(faded'):
        faded += sum(int(x) for x in re.findall(r'(\d+)(?= \+| groups)', fr)); continue
    cells.append(fr.replace('[null]', ' '))
toks = []
for l in open(trans, encoding='utf-8'):
    if l.startswith('#') or l.startswith('CLEAR') or not l.strip(): continue
    for g in l.split('  #')[0].split()[1:]:
        if '{struck}' in g: continue
        doubt = '?' in g
        g = g.split('{')[0].split('_')[0].split('^')[0].rstrip('?')
        toks.append((g, '?' if doubt or 'x' in g else key.get(g, '?')))
with tempfile.TemporaryDirectory() as d:
    r, v = os.path.join(d, 'r.md'), os.path.join(d, 'v.tsv')
    open(r, 'w', encoding='utf-8').write('## Cipher runs 1758\n' + '\n'.join(cells) + '\n')
    open(v, 'w', encoding='utf-8').write(''.join(f'{g}\t{val}\n' for g, val in toks))
    here = os.path.dirname(os.path.abspath(__file__))
    cmd = [sys.executable, '-I', os.path.join(here, 'count_words.py'), r, v] + (['--holes', holes] if holes else [])
    if '--list' in sys.argv: cmd.append('--list')
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.splitlines()
f = out[0].split('\t')
words, h = int(f[1]) + faded, int(f[3]) + faded
print(f'words\t{words}\tholes\t{h}\tread\t{words - h}\tshare\t{(words - h) / words:.4f}\t(faded f75r.3-7: {faded} groups counted as holes; '
      f'without them {int(f[5])}/{int(f[1])} = {int(f[5]) / int(f[1]):.4f})')
if '--list' in sys.argv: print('\n'.join(out[1:]))
