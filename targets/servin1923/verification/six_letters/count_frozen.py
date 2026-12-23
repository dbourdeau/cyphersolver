"""Words clean with the key as frozen: clean in the final reading and holding no group whose value was changed or added after the test.
python3 count_frozen.py <targets/servin1923>"""
import re,sys,pathlib
T=pathlib.Path(sys.argv[1]); H=pathlib.Path(__file__).resolve().parent
def key(p): return {l.split('\t')[1]:l.split('\t')[2] for l in p.read_text().splitlines() if l and l[0]!='#'}
F,K=key(H/'key_frozen.tsv'),key(T/'key.tsv'); tot=[0,0]
runs={}
for l in (T/'transcription.txt').read_text().splitlines():
    if l and l[0]!='#': q,r,g=l.split('\t')[:3]; runs.setdefault(q,[]).append((r,g.split('-')))
for q in ['DCXXI.1.115.2','DCXXI.2.144.1','DCXXI.2.206.1','DCXXI.2.213.1','DCXXI.3.238.2','DCXXI.5.489.1']:
    read=dict(re.findall(r'^\| (p\S+) \|.*?⟦(.*?)⟧',(T/f'texts/{q}_reading.md').read_text(),re.M)); n=c=0; bad=[]
    for r,gs in runs[q]:
        ok=[]                                   # one flag per output character
        for g in gs:
            if g[0]=='(': ok+=[True]*len(g); continue
            v=K.get(g,'·'); ok+=[F.get(g)==v]*len(v)
        i=0
        for m in re.finditer(r'\{([^/}]*)/([^}]*)\}|([^\s{}]+)',read[r]):
            if m[3] is None: n+=1 if m[2][0] in '(?' else len(m[2].split()); bad.append(m[0]); i+=len(m[1].replace(' ','')); continue
            w=m[3]; f=all(ok[i:i+len(w)]); i+=len(w)
            if w[0]=='(': continue
            n+=1; c+=f
            if not f: bad.append(w)
        assert i==len(ok),(q,r,i,len(ok))
    tot[0]+=c; tot[1]+=n; print(f'{q}: {c} of {n} words clean with the frozen key ({c/n:.3f}); holes: {", ".join(bad)}')
print('all:',tot[0],'of',tot[1],f'({tot[0]/tot[1]:.3f})')
