import gzip,re,sys,glob
# tokens with a digit between letters or letters around digits, not ordinals, not l/I/O confusions alone
ordn=re.compile(r"^\d+(st|nd|rd|th|d|s|h|m|ft|lb|lbs|bbl|bbls|pm|am)$",re.I)
def tok(text): return re.findall(r"[A-Za-z0-9]+",text)
def coded(w):
    if len(w)<3 or ordn.match(w): return False
    return bool(re.search(r'[a-z]\d+[a-z]',w) or re.search(r'\d[a-z]+\d',w))
def score(f,win=150):
    T=tok(gzip.open(f,'rt',encoding='utf8',errors='replace').read())
    c=[coded(w) for w in T];n=len(T);best=(0,0);s=sum(c[:win]);best=(s,0)
    for i in range(win,n):
        s+=c[i]-c[i-win]
        if s>best[0]: best=(s,i-win+1)
    return n,sum(c),best[0],' '.join(T[best[1]:best[1]+win])
if __name__=='__main__':
    for f in sorted(sys.argv[1:] or glob.glob('txt/*.gz')):
        n,c,b,t=score(f);print(f[4:-3],n,c,round(1000*c/max(n,1),1),'peak',b,'|',t[:260])
