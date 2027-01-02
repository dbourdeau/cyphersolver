"""Build validation.tsv for no. 14 from transcripts/no14_v3_words.tsv and key14_v3.txt (third pass, 2 Jan 2027).
The key is applied mechanically to the words with status S (every sign clear); the signs of all other words are unread."""
import csv, pathlib
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key14_v3.txt', encoding='utf-8'):
    if not l.startswith('#'): K.update(kv.split('=') for kv in l.split())
out = ['# model: it-cinquecento', '# source: transcripts/no14_v3_words.tsv, key key14_v3.txt',
       '# note: key applied mechanically to the words with status S; all others unread']
for r in csv.DictReader(open(H / 'transcripts/no14_v3_words.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    t = [x.replace('^', '').rstrip('?') for x in r['signs'].split()]
    i = 0
    while i < len(t):
        if r['status'] == 'S' and t[i] == 'Z' and t[i+1:i+2] == ['O']:
            out.append('ZO\tqu'); i += 2; continue
        v = {K.get(x) for x in t[i].split('|')}
        out.append(t[i].split('|')[0] + '\t' + (v.pop() if r['status'] == 'S' and len(v) == 1 and None not in v else '?')); i += 1
open(H / 'validation.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
