"""Mechanical decode of transcription.txt with key.tsv: the first value of each sign, '?' for a sign with no value,
'[29]' kept as a code. Prints one line per cipher segment. python decode.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
key = {}
for ln in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
    if ln.startswith('#') or not ln.strip(): continue
    k, v = ln.rstrip('\n').split('\t')[:2]
    key[k] = v
for ln in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
    m = re.match(r'^(N\d|A\d[ab]?):\s*(.*)$', ln.strip())
    if not m: continue
    out = []
    for part in re.split(r'(<[^>]*>)', m.group(2)):
        if part.startswith('<'): out.append(' ' + part + ' '); continue
        for t in part.split():
            t = t.rstrip('?')
            v = key.get(t)
            out.append('[29]' if t == '[29]' else (v.split('|')[0] if v else '?'))
    print(f'{m.group(1)}: ' + ''.join(out))
