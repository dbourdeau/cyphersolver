"""Sure words of the readers (ETIQUETTES_B.tsv) against R9613's decipherment, by letter alignment (aligne). Reported, not deciding."""
import re,subprocess,unicodedata,sys
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(x for x in s if unicodedata.category(x)!='Mn')
    return re.sub('[^a-z]','',s.replace('u','v').replace('j','i').replace('y','i'))
W=[];txt=''
for l in open('R9613_decifrado_f206.txt',encoding='utf-8'):
    if not re.match(r'\d+ ',l): continue
    l=re.sub(r'<[^>]*>','',re.sub(r'^\d+\s','',l)).replace('^',''); l=re.sub(r'\bv\. ?mad?\.','vuestra magestad',l)
    for w in l.split():
        n=norm(w)
        if n: W.append((len(txt),n)); txt+=n
own=[i for i,(_,n) in enumerate(W) for _ in n]
R=[l.rstrip('\n').split('\t') for l in open('R9614/ETIQUETTES_B.tsv',encoding='utf-8')]
c='';sp=[]
for r in R: n=norm(re.sub(r'<[^>]*>','',r[1])); sp.append((len(c),n)); c+=n
m=list(map(int,subprocess.run(['./aligne','map'],input='\n'.join([txt,'S'*len(c),c])+'\n',capture_output=True,text=True,check=True).stdout.split()))[1:]
T={}
for nm in (True,False):
    k=e=0;bad=[]
    for r,(a,n) in zip(R,sp):
        if r[3]!='S' or (not nm and r[4]=='nom'): continue
        k+=1; p=m[a:a+len(n)]; ok=all(x>=0 and txt[x]==y for x,y in zip(p,n)) and all(y==x+1 for x,y in zip(p,p[1:])); e+=ok
        if not ok:
            j=[x for x in p if x>=0]; bad.append('%s:%s/%s'%(r[0],r[1],'+'.join(W[q][1] for q in range(own[min(j)],own[max(j)]+1)) if j else '-'))
    print('sure words %s names: %d, of which spelled the same, in place, in the decipherment of the time: %d (%.1f %%)'%('with' if nm else 'without',k,e,100*e/k))
    if nm: B=bad
print(len(B),'others (ours/theirs):',' '.join(B))
