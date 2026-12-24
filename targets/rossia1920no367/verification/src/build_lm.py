# Modele latin ROSSIA : corpus cyrilliques locaux translitteres (aucune depeche ROSSIA).
import sys,hashlib,re,random
S='$WORK/scratchpad/l12227'
files=['$WORK/sources/perepiska2.txt',
'$WORK/sources/perepiska3.txt',
'$WORK/corpus/s1.txt',
'$WORK/corpus/s2.txt',
'$WORK/mesure/corpus_ru.txt']
T={'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'j','з':'z','и':'i','й':'i','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'h','ц':'c','ч':'c','ш':'sh','щ':'sc','ъ':'','ы':'y','ь':'g','э':'e','ю':'iu','я':'ia','ѣ':'e','і':'i','ѳ':'f','ѵ':'i'}
def tr(s):
    s=s.lower(); out=[]
    for ch in s:
        if ch in T: out.append(T[ch])
        elif ch in '.,;:!?': out.append('x')
        elif ch in ' \n\t-': out.append(' ')
    t=''.join(out)
    t=re.sub(r'(x\s*)+','x',t)
    t=t.replace('зпт','x')
    return re.sub(r'\s+','',t)
docs=[]
info=[]
for f in files:
    b=open(f,'rb').read(); info.append((hashlib.sha256(b).hexdigest(),f))
    txt=b.decode('utf8','ignore')
    t=tr(txt.replace('зпт',',').replace('тчк','.'))
    docs.append(t)
# portion tenue a l'ecart pour le texte artificiel : 20 000 lettres du milieu du corpus telegraphique lwow
lw=docs[4]; m=len(lw)//2
held=lw[m:m+20000]; docs[4]=lw[:m]; docs.append(lw[m+20000:])
open(S+'/lm/heldout_lwow.txt','w').write(held)
bin_=bytearray()
for d in docs:
    bin_+=bytes(ord(c)-97 for c in d if 'a'<=c<='z'); bin_.append(255)
open(S+'/lm/rulat.bin','wb').write(bin_)
with open(S+'/lm/rulat.info','w') as o:
    for h,f in info: o.write(h+'  '+f+'\n')
    o.write('lettres %d ; heldout lwow %d lettres (milieu) exclu\n'%(len(bin_),len(held)))
print(len(bin_)); print(held[:300])
from collections import Counter; c=Counter(chr(x+97) for x in bin_ if x<26); print(c.most_common())
