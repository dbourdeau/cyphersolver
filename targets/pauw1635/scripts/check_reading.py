"""Letters of reading_fr.md (slips kept, corrections in braces dropped, signs dropped) against the output of the frozen key; then the word count."""
import re,os,sys,difflib
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from key import rule; from decode import words
t=open(os.path.join(H,'..','reading_fr.md'),encoding='utf-8').read().split('\n\n',2)[2]
main,marg=t.split('## Marginal note')
def seg(x):
    x=re.sub(r'\{[^}]*\}',' ',x); return ' '.join(re.findall(r'\*([^*]+)\*',re.sub(r'\*\s+\*',' ',x)))
tot=0
for name,x,m in (('main',main,False),('margin',marg,True)):
    s=seg(x); s=re.sub(r'\[(?=ceux|l.en)|(?<=conjointes,)\]|(?<=convenu,)\]','',s)      # passages written twice: the letters are in the cipher
    a=re.sub(r'\[[^\]]*\]','',s); a=re.sub(r'[^a-z]','',a.lower()).replace('v','u').replace('j','i')
    b=''.join(rule().get(int(g),'') for w in words(m) for g in w if g.isdigit() and len(g)==2 and w!=['14'] and not(g=='19' and 'tit' in w))
    d=[(o,a[i:j],b[k:l],a[max(0,i-8):i]) for o,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o!='equal']
    print(name,'letters',len(a),len(b),'differences',d)
    w=[y for y in re.findall(r"\[[^\]]*\]|[A-Za-z]+",s)]; tot+=len(w)
    print('  words',len(w),'signs',sum(y[0]=='[' for y in w),'of them Roy',sum(y in('[Roy]','[le Roy]','[Le Roy]') for y in w))
print('words',tot,'slips marked',len(re.findall(r'\{(?!written)',t)),'passages written twice',t.count('{written twice}'))
