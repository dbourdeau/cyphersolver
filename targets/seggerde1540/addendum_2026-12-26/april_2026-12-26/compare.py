import sys, re, difflib
def load(path, col):
    d={}
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        f=l.rstrip('\n').split('\t'); d[f[0]]=f[col]
    return d
dec = load(sys.argv[1],1); f3 = load(sys.argv[2],1)
def words(s, codes):
    s = re.sub(r'\[[^\]]*\]', ' ', s)          # code signs out
    s = s.replace('|',' ')
    for c in codes: s = re.sub(r'(?<!\w)'+re.escape(c)+r'(?!\w)', ' ', s)
    s = s.replace('?','')
    return [w for w in re.sub(r'[^a-z ]',' ',s.lower()).split() if w]
TL=TM=TW=TWM=0; WS=WSM=0
for p in sorted(dec, key=int):
    a = words(dec[p], []); b = words(f3[p], ['G.','ff.','fff.','ff','II','..'])
    A=''.join(a); B=''.join(b)
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    m = sum(x.size for x in sm.get_matching_blocks())
    eq=set()
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': eq.update(range(i1,i2))
    pos=0; wm=0
    for w in a:
        if all(k in eq for k in range(pos,pos+len(w))): wm+=1
        pos+=len(w)
    # strict word comparison: same token sequence (spacing counts)
    sw = difflib.SequenceMatcher(None, a, b, autojunk=False)
    swm = sum(x.size for x in sw.get_matching_blocks())
    TL+=len(A); TM+=m; TW+=len(a); TWM+=wm; WS+=len(a); WSM+=swm
    diffs=[(tag,A[i1:i2],B[j1:j2]) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!='equal']
    print(f'{p}\tletters {m}/{len(A)} (f3 {len(B)})\twords {wm}/{len(a)}\tstrict-words {swm}/{len(a)}\t{diffs}')
print(f'TOTAL letters matched {TM}/{TL} = {100*TM/TL:.1f}% ; words (letters equal, spacing ignored) {TWM}/{TW} = {100*TWM/TW:.1f}% ; strict words (spacing counts) {WSM}/{WS} = {100*WSM/WS:.1f}%')
