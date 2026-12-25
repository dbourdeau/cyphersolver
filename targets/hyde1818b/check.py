"""Run: python3 check.py   (from any folder; needs only the files beside it)
1. groups.tsv has the same numbers, in the same order, as the two transcription files.
2. The two decryption files are key.tsv applied to the transcriptions, group by group.
3. The coded parts of the two French files have the same letters, in the same order, as the pieces in groups.tsv.
4. No unbracketed letter in those coded parts comes from a group with an inferred or uncertain value or a doubtful digit.
5. Every group counted as read has grade C, no doubtful digit, and a piece that is one of its attested forms (or one with a final e dropped).
Accents, punctuation and capitals are ignored; u/v and i/j are one letter. It checks consistency, not truth."""
import csv, os, re, sys, unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def table(p): return list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
def body(p): return [l.split() for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')]
def fold(s): return [{'v': 'u', 'j': 'i'}.get(c, c) for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z']
G, K = table('groups.tsv'), {r['group']: r for r in table('key.tsv')}
bad = 0
for d in ('6153', '6154'):
    rows = [r for r in G if r['document'] == d]
    nums = [t.strip('?') for l in body(f'transcription_{d}.txt') for t in l]
    if nums != [r['number'] for r in rows]: bad += 1; print('1. numbers differ in', d)
    out = [(K[n]['value'] if n in K and K[n]['value'] else f'[{n}]') for n in nums]
    if ' '.join(out).split() != [t for l in body(f'decryption_{d}.txt') for t in l]: bad += 1; print('2. decryption differs in', d)
    if [r['key_output'] for r in rows] != out: bad += 1; print('2. key_output differs in', d)
    want = []
    for r in rows:
        p = r['piece_in_reading']
        if p.startswith('{'): continue
        m = re.fullmatch(r'\[(\d+)\]', p)
        want += [(f'<{m.group(1)}>', False)] if m else [(c, r['counted_as'] in ('read', 'hole: letters supplied or form not attested')) for c in fold(p)]
    text = open(f'reading_{d}_fr.md', encoding='utf-8').read().split('## Reading', 1)[1]
    text = re.sub(r'\*\*\[f\. \w+\]\*\*', ' ', ' '.join(re.findall(r'⟦(.*?)⟧', text, re.S)))
    got, depth = [], 0
    for tok in re.findall(r'\[\d+\]|.', text, re.S):
        if re.fullmatch(r'\[\d+\]', tok): got.append((f'<{tok[1:-1]}>', False)); continue
        if tok == '[': depth += 1
        elif tok == ']': depth -= 1
        else: got += [(c, depth == 0) for c in fold(tok)]
    if [a for a, _ in got] != [a for a, _ in want]: bad += 1; print('3. letters differ in', d)
    elif any(plain and not read for (_, plain), (_, read) in zip(got, want)): bad += 1; print('4. an unmarked letter comes from an inferred, uncertain or doubtful group, in', d)
    for r in rows:
        if r['counted_as'] != 'read': continue
        k = K[r['number']]; A = [''.join(fold(x)) for x in k['attested_forms'].split(' / ')]; w = ''.join(fold(r['piece_in_reading']))
        if k['grade'] != 'C' or r['digits_doubtful'] or not (w in A or (len(w) <= 2 and w + 'e' in A)): bad += 1; print('5. counted as read without an attested form:', d, r['folio'], r['line'], r['number'], r['piece_in_reading'])
    print(d, len(rows), 'groups')
print('all checks passed' if not bad else f'{bad} problem(s)'); sys.exit(bad > 0)
