"""decode.py (run in the target folder): writes decryption/*.txt from transcription/, key.tsv and codes.tsv; prints counts."""
import csv, re, collections
key = {r['number']: r['letter'] for r in csv.DictReader(open('key.tsv', encoding='utf-8'), delimiter='\t') if r['number'].isdigit()}
codes = {}
for r in csv.DictReader(open('codes.tsv', encoding='utf-8'), delimiter='\t'):
    for s in r['sign'].split(): codes[s] = (r['sense'].split(' (')[0], r['grade'])
tot = collections.Counter()
for d in ('report-1698', 'report-1699'):
    c = collections.Counter(); nums = [0]
    def one(m):
        g = m.group(1); n = g.replace('?', '').split()
        nums[0] += sum(x.isdigit() for x in n)
        if len(n) >= 4:
            c['spelled'] += 1; return '«' + ''.join(key.get(x, '') for x in n).upper() + '»'
        if n == ['16', '73']: c['slip'] += 1; return '«Kinski»'
        s, gr = codes.get(n[0], ('?', 'open'))
        if '?' in g and gr != 'open': gr = 'probable'
        c[gr] += 1
        return {'slip': '«%s»', 'probable': '«%s?»'}.get(gr, '[' + g.replace('%', '') + ']') % (s if gr != 'open' else ()) if gr != 'open' else '[' + g + ']'
    out = []
    for ln in open(f'transcription/{d}.txt', encoding='utf-8'):
        out.append(ln if ln[0] in '#@' else re.sub(r'\[([^\]]*)\]', one, ln))
    head = '# Made by verification/tools/decode.py. CAPS = spelled word, read with key.tsv. «x» = sign fixed by the slip of the time.\n# «x?» = sense from context, probable. [n] = open.\n'
    open(f'decryption/{d}.txt', 'w', encoding='utf-8').write(head + ''.join(out))
    n = sum(c.values()); print(d, 'numbers', nums[0], 'enciphered words', n, dict(c)); tot.update(c)
print('both', sum(tot.values()), dict(tot))
