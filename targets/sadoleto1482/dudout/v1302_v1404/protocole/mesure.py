import re,random,sys,runpy
d=sys.argv[1]; KEY=runpy.run_path(d+'/protocole/cle.py')['KEY']
# référence : V1405, passages correspondant aux mots chiffrés du § 3 (abréviations développées), gelée avant décodage
REF="moglierechefudelscostanzo"+"fussebonaetfacileperqualchebonmodoetviasepotessetenireperfarladarecumquellostatoetgioieetcosealillvostrofratellomsigismundo"
def dec(line,key,sp=''):
    out=[]
    body=line.split(None,1)[1] if ' ' in line else ''
    body=re.sub(r'\{[^}]*\}',' | ',body)
    for w in body.split():
        if w=='|': out.append('|'); continue
        s=''
        for t in re.findall(r'<[^>]*>|[^.<>]+',w):
            if t.startswith('<'): s+='' if 'pt' in t else '*'; continue
            t=t.strip('?'); 
            if t: s+=key.get(t,'*')
        out.append(s)
    return ' '.join(out)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
norm=lambda s:re.sub('[^a-z*]','',s)
ag=lambda a,b:1-lev(a,b)/max(len(a),len(b))
if __name__=='__main__':
    L=[l.rstrip() for l in open(d+'/aveugle/TRANSCRIPTION-B.txt') if re.match(r'[DE]\d\.\d',l)]
    T=[l for l in L if l.startswith('D3')]
    h=norm(''.join(dec(l,KEY) for l in T)); a=ag(h,REF)
    R=random.Random(1483); K=[];M=[]
    for _ in range(500):
        v=list(KEY.values()); R.shuffle(v); K.append(ag(norm(''.join(dec(l,dict(zip(KEY,v))) for l in T)),REF))
        r=list(REF); R.shuffle(r); M.append(ag(h,''.join(r)))
    print('hyp',len(h),'ref',len(REF),'accord %.4f'%a,'max cles %.4f'%max(K),'max melange %.4f'%max(M))
    print('PASS' if a>=.70 and a-max(K+M)>=.30 else 'FAIL')
