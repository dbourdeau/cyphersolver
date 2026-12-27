"""Apply key.tsv to transcription.txt, group by group, nothing edited. Run: python decode.py > decryption.txt"""
import collections, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
here = pathlib.Path(__file__).resolve().parent
key = {}
for l in (here / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#'):
        sign, value, kind = l.split('\t')[:3]
        assert sign not in key, sign
        key[sign] = (value, kind)
n = collections.Counter()
print('# Output of decode.py: key.tsv applied to transcription.txt, unedited. Words of the code list stand in { }; [n] = group without a value; null signs give nothing.')
for l in (here / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not l or l.startswith('#'):
        continue
    label, body = l.split(': ', 1)
    out = ''
    for g in body.split():
        v, k = key.get(g, ('[' + g + ']', 'no value'))
        n[k] += 1
        out += '{' + v + '}' if k == 'word' else v
    print(label + ': ' + out)
print('# groups: %d (%s)' % (sum(n.values()), ', '.join('%s %d' % x for x in sorted(n.items()))))
