"""compare.py A.txt B.txt out.tsv : align two transcriptions line by line (cipher tokens only, marks kept) and list every difference."""
import sys, re, difflib
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab, _, t = l.rstrip('\n').partition('\t')
        d[lab] = [x for x in re.findall(r'\[[^\]]*\]|\{[^}]*\}|\S+', t) if not x.startswith('[') and x != '.']
    return d
def norm(x): return x.replace('?', '')
A, B = load(sys.argv[1]), load(sys.argv[2]); out = open(sys.argv[3], 'w', encoding='utf-8')
out.write('line\tposA\tposB\tA\tB\n'); n = same = 0
for lab in A:
    a, b = A[lab], B[lab]
    sm = difflib.SequenceMatcher(a=[norm(x) for x in a], b=[norm(x) for x in b], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': same += i2 - i1; continue
        out.write(f"{lab}\t{i1+1}-{i2}\t{j1+1}-{j2}\t{' '.join(a[i1:i2])}\t{' '.join(b[j1:j2])}\n"); n += 1
print('A tokens', sum(map(len, A.values())), 'B tokens', sum(map(len, B.values())), 'equal', same, 'difference blocks', n)
