# Ethiopic numerals used as letters: list numeral strings that are not well-formed numbers and decode them (order ha la hha ma ...)
import tarfile,re,html,sys
sys.stdout.reconfigure(encoding='utf8')
V={c:i+1 for i,c in enumerate('፩፪፫፬፭፮፯፰፱')}; V.update({c:(i+1)*10 for i,c in enumerate('፲፳፴፵፶፷፸፹፺')}); V['፻']=100
L='ሀለሐመሠረሰቀበተኀነአከወዐዘየደገጠጰጸፀፈፐ'; W=list(range(1,10))+list(range(10,100,10))+list(range(100,900,100)); H=dict(zip(W,L))
def dec(s):
    o='';i=0
    while i<len(s):
        c=s[i]
        if c=='፼': o+='*'; i+=1; continue
        v=V[c]
        if v<9 and i+1<len(s) and s[i+1]=='፻' and v>1: o+=H[v*100]; i+=2; continue
        o+=H[v]; i+=1
    return o
def odd(s):   # well formed number: (tens? units?) groups separated by hundred / ten thousand signs
    return not re.fullmatch(r'(?:[፲-፺]?[፩-፱]?[፻፼])*[፲-፺]?[፩-፱]?',s)
n=0
if __name__=='__main__':
  with tarfile.open('m.tgz') as T:
    for m in T:
        if not m.name.endswith('.xml'): continue
        t=T.extractfile(m).read().decode('utf8','replace'); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<lb[^>]*/>','',t))); x=re.sub(r'<[^>]+>',' ',x)
        for k in re.finditer(r'[፩-፼][፩-፼፡ ወ]*[፩-፼]',x):
            p=[q for q in re.split(r'[፡ ወ]+',k.group()) if q]
            if any(odd(q) and len(q)>=3 for q in p):
                n+=1; print('##',m.name.split('/')[-1],'|',' '.join(dec(q) for q in p)[:90],'|',x[max(0,k.start()-60):k.end()+50])
  print(n)
