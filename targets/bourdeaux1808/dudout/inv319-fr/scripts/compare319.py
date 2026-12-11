import sys,re,difflib
# compare319.py A.txt B.txt -> désaccords
def toks(s):
    s=s.split('#')[0]
    return [re.sub(r'\[.*?\]','',t) for t in s.split() if t not in ('--','(',')')]
def lines(p):
    d={}
    for l in open(p,encoding='utf-8'):
        m=re.match(r'^L(\d+)\s+(.*)',l.strip())
        if m: d[int(m.group(1))]=toks(m.group(2))
    return d
if __name__=='__main__':
    A,B=lines(sys.argv[1]),lines(sys.argv[2]); tot=agree=0
    for k in sorted(set(A)|set(B)):
        a,b=A.get(k,[]),B.get(k,[]); st=lambda x:[t.rstrip('?') for t in x]
        sm=difflib.SequenceMatcher(None,st(a),st(b),autojunk=False)
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if op=='equal': agree+=i2-i1; tot+=i2-i1
            else: tot+=max(i2-i1,j2-j1); print('L%02d %s A=%s B=%s'%(k,op,' '.join(a[i1:i2]),' '.join(b[j1:j2])))
    print('# accord %d/%d = %.3f'%(agree,tot,agree/tot if tot else 0))
