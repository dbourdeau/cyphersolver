import re,glob,os
for f in sorted(glob.glob('lecture/wien138-?mar1720.md')):
    b=open(f,encoding='utf-8').read().split('\n\n',2)[2]; r=re.findall(r'\*\*(.+?)\*\*',b,re.S)
    W=[w for x in r for w in x.split()]; p=[w for w in W if '{' in w]; s=[w for w in W if '[' in w]; o=[w for w in W if '‹' in w]
    d=re.findall(r'\[\?[^\]]*\]',re.sub(r'\*\*.+?\*\*','',b)); h=len(p)+len(s)+len(o); n=len(W)
    print(os.path.basename(f),'cipher words',n,'probable',len(p),'supplied',len(s),'open',len(o),'sure share',int(1000*(n-h)/n)/1000,'sure+probable',int(1000*(n-h+len(p))/n)/1000,'doubtful clear',len(d),s)
