import tarfile,re,html,sys
sys.stdout.reconfigure(encoding='utf8')
P=re.compile(r'(?i)crypt(?!\s*of)\w*|cipher\w*|secret (?:script|writ|char|alph)\w*|undeciph\w*|unidentified (?:script|char|sign|writ)\w*|liqaw|geheimsch\w*|chiffr\w*|écriture secr\w*|encrypt\w*|numerical code|numeric code')
n=0
with tarfile.open('m.tgz') as T:
    for m in T:
        if not m.name.endswith('.xml'): continue
        n+=1; t=T.extractfile(m).read().decode('utf8','replace')
        b=t[t.find('<text') if False else 0:]
        x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',b)))
        seen=0
        for k in P.finditer(x):
            c=x[max(0,k.start()-170):k.end()+230]
            if re.search(r'(?i)crypt\b|crypts',k.group()) : continue
            print('##',m.name.split('/')[-1],'|',c); seen+=1
            if seen>=3: break
print(n)
