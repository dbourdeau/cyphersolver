"""Write the Italian part of reading.md (line by line) from transcription.txt (clear text) and reading_words.tsv (cipher
words). Run from this folder: python3 make_reading.py > reading_lines.txt (pasted into reading.md)."""
import re, csv
R = list(csv.DictReader(open('reading_words.tsv', encoding='utf-8'), delimiter='\t'))
it = iter(R); lines = []
cur = None
for ln in open('transcription.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    lab, body = ln.split(':', 1)
    toks = re.findall(r'\{.*?\}|<.*?>|\S+', body)
    out = []; inword = cur is not None
    for t in toks:
        if t.startswith('{'):
            out.append(t[1:-1]); continue
        if t == '<F.>': out.append('F.'); continue
        if t.startswith('<'):
            r = next(it); out.append('«' + r['reading'] + '»'); continue
        if t == '/' or t in ('=', '-'): continue
    lines.append((lab, out))
# place each cipher word where it starts; a word continued from the line before (line ending "=" or "-") is not restarted
pos = {}
for r in R: pos.setdefault(r['line'], []).append(r)
final = []; cont = False
for ln in open('transcription.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    lab, body = ln.split(':', 1)
    toks = re.findall(r'\{.*?\}|<.*?>|\S+', body)
    q = list(pos.get(lab, [])); out = []; started = cont
    for t in toks:
        if t.startswith('{'): out.append(t[1:-1]); started = False; continue
        if t == '<F.>': out.append('F.'); started = False; continue
        if t.startswith('<'):
            r = q.pop(0); out.append(r['reading'] if r['reading'].startswith('[') else '«' + r['reading'] + '»'); started = False; continue
        if t == '/': started = False; continue
        if t in ('=', '-'): continue
        if not started:
            r = q.pop(0); out.append('«' + r['reading'] + '»'); started = True
    cont = bool(toks) and toks[-1] in ('=', '-')
    assert not q, (lab, q)
    final.append(f'L{lab}. ' + ' '.join(out))
print('\n'.join(final))
