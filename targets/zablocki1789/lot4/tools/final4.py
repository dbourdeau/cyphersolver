"""final4.py (run in lot4/): writes the measured inputs. T1-T4 come from ZbPop 13 scans of 1787-1788, T5 is the kept-back despatch of 28 February 1789 with its Warsaw clear copy.
Counts groups only. It applies no key."""
import re,difflib,unicodedata
def norm(s): return re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae')) if unicodedata.category(c)!='Mn'))
R=[(l.split()[0],l.split()[1:]) for l in open('CIPHER_TEST.txt')]
SEG={'T1':[68,69],'T2':[(96,97)],'T3':[132,133],'T4':[(166,167)],'T5':[(227,228)]}   # a new despatch begins on 69 and on 133
for t,segs in SEG.items():
    ho=[];n=0
    for i,s in enumerate(segs):
        s=s if isinstance(s,tuple) else (s,)
        if i: ho.append('|')
        for k,r in R:
            if int(re.match(r's(\d+)',k)[1]) in s: ho+=['?' if x.endswith('?') else x for x in r]; n+=len(r)
    open(f'holdout_{t}.txt','w').write(' '.join(ho)+'\n'); print(t,'groups',n,'doubtful',ho.count('?'))
def L(f): return {l.split()[0]:l.split()[1:] for l in open('transcription/'+f,encoding='utf-8') if l.strip() and l[0]!='#'}
C,D=L('K_C.txt'),L('K_D.txt'); G=[]
for k in C:
    if int(re.search(r'_s(\d+)',k)[1]) not in(33,34): continue
    a,b=C[k],D[k]; na=[norm(x) if '[' not in x else '\0' for x in a]; nb=[norm(x) if '[' not in x else '\1' for x in b]; out=[]
    for o,i,j,x,y in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if o=='equal' or (o!='insert' and ''.join(na[i:j])==''.join(nb[x:y])): out+=a[i:j]
        else: out.append(' ')
    G.append('G '+' '.join(out))
open('scorer_T5_tx.txt','w').write('P lot4 T5\n'+'\n'.join(G)+'\n'+''.join('C '+' '.join(r)+'\n' for k,r in R if re.match(r's22[78]',k)))
