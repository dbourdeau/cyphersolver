"""Pass-2 style decoder for Babbi key: dot-below single, undotted pairs, overdot rule
(overdotted letter pair = null; overdotted high pair = word sign). Claude, 10 Dec 2026."""
import sys,json,re
sys.path.insert(0,'targets/babbi1555/freeze/scripts')
import babbi_lib as B
T=json.load(open('targets/babbi1555/freeze/babbi/round2/table_round2.json'))['table']
T=dict(T)
T.update({'18':'q','30':'i','40':'o','11':'f','22':'z','50':'u'})          # 456 c.281r letter values
WS={'38':'non','52':'per','53':'come','55':'più','66':'questo','67':'quel','68':'quale','72':'qua','93':'con','84':'Duca','92':'che','5y':'di','y3':'il','23':'et','43':'con','90':'o','9u':'o'}
def items(line):
    s=line.split(':',1)[1]
    s=re.sub(r'\{[^}]*\}','',s); s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[([0-9yu])/[^\]]*\]',r'\1',s)
    s=s.replace(',','').replace(' ','')
    out=[];i=0
    while i<len(s):
        c=s[i]
        if c in '0123456789yu':
            d=i+1<len(s) and s[i+1]=='.'; j=i+1+(1 if d else 0)
            a=j<len(s) and s[j]=='^'; j+=1 if a else 0
            out.append((c,d,a)); i=j
        else: i+=1
    return out
def dec(its):
    n=len(its);INF=1e9;best=[INF]*(n+1);back=[None]*(n+1);best[0]=0
    for i in range(n):
        if best[i]>=INF: continue
        c,d,a=its[i];C=[]
        if d: C.append((1,0 if c+'.' in T else 3,T.get(c+'.','?')))
        else:
            k=c if c in 'yu' else c+'.'
            C.append((1,1.0 if c not in 'yu' else 0,T.get(k,'['+c+']')) if k in T else (1,3.5,'['+c+']'))
            if i+1<n:
                c2,d2,a2=its[i+1];k2=c+c2;anyA=a or a2
                if anyA:
                    if k2 in WS: C.append((2,0,'['+WS[k2]+']'))
                    elif k2 in T and T[k2] in 'abcdefghilmnopqrstuz': C.append((2,0.2,'{'+k2+'^}'))
                    else: C.append((2,0.5,'<'+k2+'^>'))
                else:
                    if k2 in WS: C.append((2,0,'['+WS[k2]+']'))
                    elif k2 in T: C.append((2,0.6 if d2 else 0,T[k2]))
                    else: C.append((2,3,'<'+k2+'>'))
        if a and not d and not C: pass
        for st,co,o in C:
            if best[i]+co<best[i+st]: best[i+st]=best[i]+co;back[i+st]=(i,o)
    out=[];j=n
    while j>0: i,o=back[j];out.append(o);j=i
    return ''.join(reversed(out))
for l in B.page_lines(sys.argv[1]): print(l[:4],dec(items(l)))
