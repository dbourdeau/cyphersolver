"""Applies the corrections seen on the image after the measurement, decodes, and counts words. python3 -I -B build.py DIR"""
import sys,pathlib,re; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from core2 import *
D=pathlib.Path(sys.argv[1]); fz=dict(l.rstrip('\n').split('\t') for l in open(D/'transcription_frozen.txt',encoding='utf-8'))
cor=[l.rstrip('\n').split('\t') for l in open(D/'corrections.tsv',encoding='utf-8') if not l.startswith('#') and l.strip()]
new={k:v.split() for k,v in fz.items()}
for ln,pos,old,nw,why in cor:
    i=int(pos)-1; assert new[ln][i]==old,(ln,pos,old,new[ln][i]); new[ln][i]=nw
new={k:' '.join(x for x in v if x!='DEL').split() for k,v in new.items()}
(D/'transcription.txt').write_text(''.join(f"{k}\t{' '.join(v)}\n" for k,v in new.items()),encoding='utf-8')
K=load(D/'key.tsv')
def out(f): return [(a,[dec(t,K) if dec(t,K) is not None else '['+t+']' for t in ts]) for a,ts in rows2(f)]
O=out(D/'transcription.txt'); (D/'decryption.txt').write_text(''.join(f"{a}\t{' '.join(t)}\n" for a,t in O),encoding='utf-8')
def stream(O): return norm2(''.join(''.join(t) for _,t in O))
def norm2(s):
    s=s.lower().replace('v.md.','£').replace('v','u').replace('j','i').replace('ç','c').replace('quu','qu').replace('ch','c'); return re.sub(r'[^a-zñ0-9£\[\]*]','',s)
R=open(D/'reading_words.txt',encoding='utf-8').read().split('\n',1)[1]; W=re.sub(r'<[^>]*>','',R).split()
import difflib
def cnt(S):
    T=''.join(norm2(re.sub(r'[{}]','',w)) for w in W); own=[];
    for i,w in enumerate(W): own+=[i]*len(norm2(re.sub(r'[{}]','',w)))
    bad=set()
    for op,a,b,c,d in difflib.SequenceMatcher(None,S,T,autojunk=False).get_opcodes():
        if op in('replace','delete') : bad|=set(own[c:d]) or {own[min(c,len(own)-1)]}
        if op=='insert': bad|=set(own[c:d])
    return bad
b=cnt(stream(O)); b|={i for i,w in enumerate(W) if '[' in w or '{' in w}
f=cnt(stream(out(D/'transcription_frozen.txt')))
n=len(W); T=lambda a:int(a/n*1000)/10
r=f"cipher words: {n}\nwords given letter for letter by the key on the corrected transcription, no doubt marked: {n-len(b)} ({T(n-len(b))} %, truncated)\nnot counted: {', '.join(W[i] for i in sorted(b))}\nsame count on the frozen blind transcription, before any correction: {n-len(f)} ({T(n-len(f))} %, truncated)\ncorrections: {len(cor)}\nsigns in the corrected transcription: {sum(len(t) for _,t in O)}\n"
(D/'COUNTS.txt').write_text(r); print(r)
