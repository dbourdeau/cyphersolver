import sys
K={'4':'a','Cb':'b','7':'c','pi':'d','Qe':'e','sig':'f','Hg':'g','th':'h','ell':'i','Kk':'k','beta':'l','phi':'m','En':'n','Fo':'o','2':'r','5':'s','9':'t','3':'u','Delta':'v','xi':'w','Hz':'z'}
out=[]
for ln in open('may_transcription.tsv',encoding='utf8').read().splitlines()[1:]:
    g,img,l,s=ln.split('\t')
    if s.startswith('CLEAR'): out.append(f'{g}\t{img}\t{l}\t(not cipher: {s})'); continue
    r=''
    for t in s.split():
        if t=='/': r+=' '; continue
        q=t.endswith('?'); t=t.rstrip('?')
        c=K.get(t,'#'); r+=c.upper() if q else c
    out.append(f'{g}\t{img}\t{l}\t{r}')
open('may_decode.txt','w',encoding='utf8').write('\n'.join(out)+'\n(uppercase = doubtful sign)\n')
print('\n'.join(out))
