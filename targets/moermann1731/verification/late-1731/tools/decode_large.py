# decode_large.py key.tsv copy... : value+grade of every number; strokes applied as in the notes of moermann1735
import sys,re,csv
k={r[0]:(r[1],r[2]) for r in list(csv.reader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'))[1:]}
def val(g):
    g=g.replace('.','')
    m=re.fullmatch(r'([A-Za-z]?\d+|Q)(?:([=_])(\d))?',g)
    if not m: return '??'
    n,s,c=m.groups()
    if s and n+s+c in k: return '%s[%s]'%k[n+s+c]
    if n not in k: return '--'
    v,gr=k[n]
    if s: v+= ' <-%s first'%c if s=='=' else ' ->%s last'%c
    return '%s[%s]'%(v,gr)
for f in sys.argv[2:]:
    print('=====',f)
    for l in open(f,encoding='utf-8'):
        if l[0]=='#': 
            if len(l)<14: print(l.strip())
            continue
        l=re.sub(r'\[ins:([^\]]*)\]',r'\1',l.strip())
        l=re.sub(r'\[x:[^\]]*\]','',l)
        out=[]
        for m in re.finditer(r'«[^»]*»|\S+',l):
            t=m[0]; out.append(t if t[0]=='«' else t+'='+val(t))
        print(' | '.join(out))
