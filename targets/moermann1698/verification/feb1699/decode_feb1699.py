"""Run in targets/moermann1698. Writes decryption/*.txt for the three papers from transcription/, key.tsv and codes.tsv; prints counts.
Same rules as ../tools/decode.py, with the grade 'gloss' (fixed by the marginal decipherment of February 1699)."""
import csv, re, collections
key = {r['number']: r['letter'] for r in csv.DictReader(open('key.tsv', encoding='utf-8'), delimiter='\t') if r['number'].isdigit()}
codes = {}
for r in csv.DictReader(open('codes.tsv', encoding='utf-8'), delimiter='\t'):
    for s in r['sign'].split(): codes[s] = (re.split(r' \(|, ', r['sense'])[0], r['grade'])
tot = collections.Counter()
for d in ('report-1698', 'report-1699', 'letter-feb1699'):
    c = collections.Counter(); left = collections.Counter()
    def one(m):
        g = m.group(1)
        if g == '...': return m.group(0)
        n = g.replace('?', '').split()
        if len(n) >= 4:
            c['spelled'] += 1; return '«' + ''.join(key.get(x, '') for x in n).upper() + '»'
        if n == ['16', '73']: c['slip'] += 1; return '«Kinski»'
        s, gr = codes.get(n[0], ('?', 'open'))
        if '?' in g and gr != 'open': gr = 'probable'
        c[gr] += 1
        if gr == 'open': left[n[0]] += 1; return '[' + g + ']'
        return f'«{s}?»' if gr == 'probable' else f'«{s}»'
    out = []
    for ln in open(f'transcription/{d}.txt', encoding='utf-8'):
        if ln[0] in '#@' or ln.startswith('  gloss'): out.append(ln); continue
        out.append(re.sub(r'\[([^\]]*)\]', one, ln.replace('[16] von [73]', '[16 73]')))
    head = '# Made by verification/feb1699/decode_feb1699.py. CAPS = spelled word, read with key.tsv. «x» = sign fixed by a decipherment of the time (slip or marginal gloss).\n# «x?» = probable. [n] = open.\n'
    open(f'decryption/{d}.txt', 'w', encoding='utf-8').write(head + ''.join(out))
    print(d, 'enciphered words', sum(c.values()), dict(c), 'open signs', dict(left)); tot.update(c)
print('all', sum(tot.values()), dict(tot))
