"""split.py RECORD OUTDIR: one file per despatch (at '# HEADER' lines). No 65: the footnote s427L09i goes to its * in s427L02
(after group 5) and the clear gloss written over it (s427L09) becomes a note, so that it is not counted as clear text in the despatch."""
import sys,re,os
src,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); cur=None; D={}
for l in open(src,encoding='utf-8'):
    l=l.rstrip('\n')
    m=re.match(r'# HEADER \S+ .*?(\d+)',l)
    if m: cur=m[1]; D[cur]=[]
    if cur: D[cur].append(l)
if '65' in D:
    L=D['65']; ins=[l for l in L if l.startswith('s427L09i ')][0].split()[1:]; r=[]
    for l in L:
        if l.startswith('s427L09i '): r.append('# s427L09i moved to its footnote mark in s427L02'); continue
        if l.startswith('s427L09 '): r.append('# clear gloss over the footnote: '+l); continue
        if l.startswith('s427L02 '):
            t=l.split()[1:]; r+=['s427L02 '+' '.join(t[:5]),'s427L02i '+' '.join(ins),'s427L02b '+' '.join(t[5:])]; continue
        r.append(l)
    D['65']=r
for k,v in D.items(): open(f'{out}/CIPHER_No{k}.txt','w',encoding='utf-8').write('\n'.join(v)+'\n'); print(k,len(v))
