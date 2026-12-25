import sys,re
K={}
def add(g,v,s):K.setdefault(int(g),[]);(v,s) in K[int(g)] or K[int(g)].append((v,s))
for l in open('cle-1863-gelee.tsv'):
    c=l.split('\t')
    if c[0].isdigit() and c[1]!='-':add(c[0],c[1],'')
for f,s in(('construction.txt',''),('controle.txt','°')):
    for w in open(f).read().split():
        if '=' in w:
            g,v=w.split('=')
            if int(g) not in K or s=='':add(g,v,s)
t=open('cible.txt').read().split();n=0
for i in range(0,len(t),7):
    o=[]
    for g in t[i:i+7]:
        v=K.get(int(g));n+=bool(v) and v[0][1]=='';o.append(g+'='+('|'.join(dict.fromkeys(a+b for a,b in v)) if v else '‹?›'))
    print('  '.join(o))
print('couverts par la clé gelée',n,'/',len(t))
u=sorted({int(g) for g in t if int(g) not in K});print(len(u),u)
a=sorted(K);print([ (g,[ (k,K[k][0][0]) for k in a if abs(k-g)<=2]) for g in u][:0])
