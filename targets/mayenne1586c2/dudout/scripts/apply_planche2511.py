"""Apply the plate-2511 answers to f120_transcription_reread.txt (asserts each old sign).  python apply_planche2511.py in out"""
import sys
src,dst=sys.argv[1],sys.argv[2]
CH={('r09',15):('r','vbar'),('r31',6):('curlo','6b'),('v03',-1):('lambda','delta')}
out=[]
for l in open(src,encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('#'):
        out.append(l); continue
    lid=l[:3]; head,body=l.split(':',1); toks=body.split()
    for (li,k),(a,b) in CH.items():
        if li==lid:
            i=k-1 if k>0 else len(toks)-1
            assert toks[i]==a,(li,k,toks[i]); toks[i]=b; head=lid+' R'
    out.append(head+': '+' '.join(toks))
hdr=['# Planche mayenne1586c2-2511 (answers 26 Nov 2026, Brice Dudout, blind; 3/3 controls passed): r c09 #15 r -> vbar,',
     '# r c31 #6 curlo -> 6b, v c03 last lambda -> delta; T2 r c27 #1 vbar, T3 r c28 #7 w2, T4 r c28 #19 tt, T5 r c30 #1 6b,',
     '# T8 v c05 #2 S, T9 r c31 #2 q+ confirmed unchanged. Frozen by SHA-256 before decoding.']
i=max(j for j,x in enumerate(out) if x.startswith('#'))+1
out[i:i]=hdr
open(dst,'w',encoding='utf-8').write('\n'.join(out)+'\n')
