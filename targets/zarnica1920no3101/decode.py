"""Apply key.tsv to transcription.txt and write or check decryption.txt; count reading.tsv.
Only the values on the Bureau's interlinear are used; pairs set from the typed text print as [03] etc.
A broken digit is ?. Group 23098, sent twice running, is used once. Usage: python decode.py [--write]"""
import csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
K = {r['pair']: r['value'] for r in csv.DictReader(open(D / 'key.tsv', encoding='utf8'), delimiter='\t') if r['source'] == 'interlinear'}
K['85'] = ' '
segs, prev = [''], None
for line in open(D / 'transcription.txt', encoding='utf8'):
    if line.startswith('#'):
        continue
    for t in re.findall(r'<[^>]*>|\S+', line):
        if t[0] == '<':
            if segs[-1]:
                segs.append('')
        elif not (t == prev == '23098'):
            segs[-1] += re.sub(r'[lf.]', '?', t)
            prev = t
rows = [''.join(K.get(s[i:i + 2], '[%s]' % s[i:i + 2]) for i in range(0, len(s), 2)) for s in segs if s]
text = '\n'.join(rows) + '\n'
if '--write' in sys.argv:
    (D / 'decryption.txt').write_text(text, encoding='utf8', newline='\n')
assert text == (D / 'decryption.txt').read_text(encoding='utf8')
R = list(csv.DictReader(open(D / 'reading.tsv', encoding='utf8'), delimiter='\t'))
e = sum(r['status'] == 'exact' for r in R)
print('decryption.txt reproduced; %d of %d words exact (%.1f%%)' % (e, len(R), 100 * e / len(R)))
