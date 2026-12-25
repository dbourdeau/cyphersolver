"""prepare5.py (run in lot5/): every frozen input from the blind copies, by script (rules of lot3/tools/prepare.py). No key is read.
Cipher: groups on which A and B agree with no doubt mark; every other place is `?`. Clear: words on which C and D agree; others [...].
One token is dropped: s72L02, last position of copy A only, an unfinished struck-out group (copy B's NOTE says the same; the brief asks to leave struck groups out)."""
import re,difflib,unicodedata,json
norm=lambda s:re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae').replace('ł','l')) if unicodedata.category(c)!='Mn'))
L=lambda f:{l.split()[0]:l.split()[1:] for l in open('transcription/'+f,encoding='utf-8') if l.strip() and l[0]!='#'}
canon=lambda g:(g.replace('?','').lstrip('~^'),'?' in g)
SEG={'A34':(345,346),'A40':(356,357),'A41':(358,359),'A42':(360,361),'B1':(71,72),'B2':(92,94),'B3':(143,144),'B4':(163,164)}
CL={'A34':(188,189),'A40':(213,214),'A41':(215,216),'A42':(220,222)}
rec={}
for p in 'AB':
    A,B=L(p+'_A.txt'),L(p+'_B.txt'); assert list(A)==list(B); n=ok=0
    for k in A:
        if k.endswith('CW'): continue
        a,b=A[k],B[k]
        if k=='s72L02' and len(a)==len(b)+1: a=a[:-1]
        assert len(a)==len(b),k; r=[]
        for x,y in zip(a,b):
            n+=1; cx,cy=canon(x),canon(y); good=re.fullmatch(r'\d+(_[a-z])?',cx[0])
            if cx==cy and not cx[1] and good: r.append(cx[0]); ok+=1
            else: r.append((cx[0] if good else '0')+'?')
        rec[k]=r
    print(p,'groups',n,'agreed without doubt',ok)
open('CIPHER_RECORD.txt','w').write(''.join(k+' '+' '.join(r)+'\n' for k,r in rec.items()))
sc=lambda k:int(re.search(r's(\d+)',k)[1])
C,D=L('K_C.txt'),L('K_D.txt'); assert list(C)==list(D); tot=same=0; clear={}
for k in C:
    a,b=C[k],D[k]; na=[norm(x) if '[' not in x and '?' not in x[-2:] else '\0' for x in a]; nb=[norm(x) if '[' not in x else '\1' for x in b]; out=[]
    for o,i,j,x,y in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if o=='equal' or (o!='insert' and ''.join(na[i:j])==''.join(nb[x:y])): out+=a[i:j]; same+=j-i
        else: out.append('[...]')
    tot+=len(a); clear[k]=' '.join(out)
print('clear words',tot,'agreed',same)
open('CLEAR_RECORD.txt','w').write(''.join(f'{k} {v}\n' for k,v in clear.items()))
for t,(a,b) in SEG.items():
    ks=[k for k in rec if a<=sc(k)<=b]; g=[x.replace('_','') if t[0]=='A' else x for k in ks for x in rec[k]]
    open(f'holdout_{t}.txt','w').write(' '.join('?' if x[-1]=='?' else x for x in g)+'\n'); print(t,'groups',len(g),'doubtful',sum(x[-1]=='?' for x in g))
    if t in CL:
        open(f'scorer_{t}_cipher.txt','w').write(''.join(k+' | '+' '.join(x.replace('_','') for x in rec[k])+'\n' for k in ks)); pg=None
        with open(f'scorer_{t}_clear.txt','w') as f:
            for k,v in clear.items():
                if CL[t][0]<=sc(k)<=CL[t][1]:
                    if sc(k)!=pg: pg=sc(k); f.write(f'[s{pg}]\n')
                    f.write(re.sub(r'^\[\.\.\.\]\s*','',v)+'\n')
    key='../../zablocki1780/key/v8/key_v8_SP.tsv' if t[0]=='A' else '../lot4/key/key_B_v4_SP.tsv'
    json.dump({'name':'zablocki1789 lot 5 '+t,'manifest':'MANIFEST_v1.sha256','key':key,'holdout':f'holdout_{t}.txt','lexicon':'../verification/lexicon_1790-93.txt','metric':'lex','min_word':5,'min_groups':2,
      'threshold':0.06,'margin':0.03,'controls':1000,'seed':20261226,'result':f'RESULT_{t}.json'},open(f'PROTOCOL_{t}.json','w'),indent=1)
