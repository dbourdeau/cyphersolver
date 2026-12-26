"""Word comparison of the decoded letter that Brock copies on pp. 26-27 with the text printed by C. Th. Sørensen (1871),
texts/sorensen1871_II_p74.txt. The print was found after the reading was made; nothing here changes the reading.
Compares from 'hvis Troppemarschen' to 'som jeg bør'. Numbers that the code writes as entries ([Tyve] de ...) are put in
figures; punctuation and capitals are ignored. Usage: compare_sorensen.py (run in the target folder; prints the counts)"""
import os, re, difflib
H = os.path.dirname(os.path.abspath(__file__))
NUM = [(r'\[Sex\] og \[Tyve\] de', '26de'), (r'\[Tyve\] de', '20de'), (r'\[Femten\] \[Tusinde\]', '15000'),
       (r'\[Fem\] \[Tusinde\]', '5000'), (r'\[Fem\] \[Sex\]', '5 6')]
def body(path): return ' '.join(l for l in open(os.path.join(H, path), encoding='utf-8') if not l.startswith(('#', '[p.')))
def cut(t): a = t.lower().index('hvis troppemar'); return t[a:t.index('som jeg bør', a) + len('som jeg bør')]
def words(t):
    return [(re.sub(r'[^a-zæøå0-9]', '', w.lower()), w[0] in '{‹') for w in t.split() if re.search(r'\w', w)]
ours = cut(body('texts/reading_marked.txt'))
for a, b in NUM: ours = re.sub(a, b, ours)
ours = words(ours)
theirs = words(cut(body('texts/sorensen1871_II_p74.txt')).replace('å', ' '))
A, B = [w for w, _ in ours], [w for w, _ in theirs]
same = {}
for i, j, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
    for k in range(n): same[i + k] = True
for kind, marked in (('sure', False), ('probable', True)):
    idx = [i for i, (_, m) in enumerate(ours) if m == marked]
    print('%s: %d words, %d identical in the print' % (kind, len(idx), sum(i in same for i in idx)))
print('print: %d words' % len(B))
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if op != 'equal':
        print('  ours: %-60s print: %s' % (' '.join(('{%s}' % w if m else w) for w, m in ours[i1:i2]), ' '.join(B[j1:j2])))
