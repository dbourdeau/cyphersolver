"""Apply key.tsv to transcripts/no07_v4.txt. python decode.py  -> writes decryption.txt (clear words in [ ], as roughly read)."""
import os,re
H=os.path.dirname(os.path.abspath(__file__))
def key():
    k={}
    for l in open(os.path.join(H,'key.tsv'),encoding='utf-8'):
        if l.strip() and not l.startswith('# '): f=l.rstrip('\n').split('\t'); k[f[0]]=None if f[1]=='?' else '' if f[1]=='-' else f[1]
    return k
def lines():
    for l in open(os.path.join(H,'transcripts','no07_v4.txt'),encoding='utf-8'):
        if re.match(r'L\d\d ',l): yield l[:3],l[4:].rstrip()
def runs():
    """Cipher runs between clear words; a run carried over a line end is one run. -> [(label,[sign,...])]"""
    out=[]; carry=False
    for lab,t in lines():
        parts=[[x for x in p.split() if x!='.'] for p in re.split(r'\[[^\]]*\]',t)]; n=0
        for i,r in enumerate(parts):
            if not r: continue
            if i==0 and carry: out[-1][1].extend(r)
            else: n+=1; out.append(('%s.%d'%(lab,n),list(r)))
        carry=bool(parts[-1])
    return out
if __name__=='__main__':
    K=key(); out=[]
    for lab,t in lines():
        s=''.join(x if x.startswith('[') else ''.join(' ' if y=='.' else (lambda v:'?' if v is None else v)(K.get(y)) for y in x.split()) for x in re.split(r'(\[[^\]]*\])',t))
        out.append(lab+' '+re.sub(' +',' ',s).strip())
    open(os.path.join(H,'decryption.txt'),'w',encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))
