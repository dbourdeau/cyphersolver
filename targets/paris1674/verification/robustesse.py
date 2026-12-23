import re,difflib
def T(f,p):
    t=open(f,encoding='utf8').read(); t='\n'.join(re.findall(p,t,re.M))
    t=re.sub(r'\{(barr)[^}]*\}','',t); t=re.sub(r'\{[^}]*\}','',t); t=re.sub(r'\?\[[^\]]*\]','?',t); t=re.sub(r'\[(?!\.\.\.)[^\]]*\]','',t)
    return re.findall(r'(?<!\d)\d{3}(?!\d)',t)
a=T('copie-0007.txt',r'^L\d+b?\s+(.*)$'); b=T('copie-0007-B.txt',r'^0007 L\d+b?\s+(.*)$')
sm=difflib.SequenceMatcher(None,a,b,autojunk=False); s=sum(x.size for x in sm.get_matching_blocks()); print('A',len(a),'B',len(b),'identiques',s)
M={}
for op,i,j,k,l in sm.get_opcodes():
    if op!='equal': print(op,i,a[i:j],b[k:l])
    if op in('equal','replace') and j-i==l-k:
        for q in range(j-i): M[i+q]=b[k+q]
o=open('paires-0007-B.tsv','w'); n=0
for l in open('paires-0007.tsv'):
    i,g,c=l.rstrip('\n').split('\t'); r=[]
    for x in g.split('.'):
        if len(x)==3: r.append(M.get(n,'')); n+=1
        else: r.append(x)
    o.write(f"{i}\t{'.'.join(x for x in r if x)}\t{c}\n")
