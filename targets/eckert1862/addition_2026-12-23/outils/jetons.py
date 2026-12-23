"""Numbered tokens of every telegram read with Book No. 5 -> lecture/tokens.tsv (id, pos, word, key_word, suffix, meaning)
and lecture/ledger_text.txt (text with [pos] after each printed word), the only file given to the second reader with the key."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from eck import *
OTHER={'21-01','21-02','21-04','21-10','21-17','21-23','21-38','21-54','21-55','21-61','21-95','20-05','20-06','20-07','20-16','20-22','20-47'}
CUT={'20-10':'Jas Gamble San Francisco','20-52':'W J Dealy Ft Monroe'}   # another telegram, other code, joined to this one   # other codes, or no code
K=load5(); S1,S2=words1(),words2(); os.makedirs(H+'/lecture',exist_ok=True)
T=open(H+'/lecture/tokens.tsv','w'); L=open(H+'/lecture/ledger_text.txt','w'); T.write('id\tpos\tword\tkey_word\tsuffix\tmeaning\n'); n=0
for w in ('21','20'):
    for o in telegrams(w):
        b,_,_=book(o,K,S1,S2)
        if o['id'] in OTHER or b in '12': continue
        n+=1; out=[]; p=0; txt=' '.join(' '.join(o['body']).split())
        if o['id'] in CUT: assert CUT[o['id']] in txt,o['id']; txt=txt.split(CUT[o['id']])[0]
        for t in txt.split():
            c=re.sub(r"^[^A-Za-z]+|[^A-Za-z']+$",'',t); s=stem(c,K) if c else None
            if s and K[s[0]][0]:
                p+=1; T.write('\t'.join([o['id'],str(p),c,s[0],s[1],K[s[0]][0]])+'\n'); out.append(f'{t}[{p}]')
            else: out.append(t)
        L.write(f"== {o['id']} p. {o['page']} | {' / '.join(o['head'])}\n{' '.join(out)}\n\n")
print(n,'telegrams')
