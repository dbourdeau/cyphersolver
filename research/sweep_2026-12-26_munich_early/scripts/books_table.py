"""Writes the table of books seen into README.md between the BOOKS markers. Args: seen.jsonl README.md"""
import json,re,sys
def rng(sh):
    out=[]
    for s in sh:
        s=re.sub(r'\s*\(\d{4}\)$','',s) if not re.match(r'^\(\d+\)$',s.strip()) else 'img '+str(int(s.strip('() ')))
        s={'Vorderer Spiegel':'front board','Rückwärtiger Spiegel':'back board'}.get(s.strip(),s.strip()); s=re.sub(r'Vorderer Spiegel.*','front board',s); s=re.sub(r'R.ckw.rtiger Spiegel.*','back board',s); out.append(s)
    i=[int(x[4:]) for x in out if x.startswith('img ')]; r=[x for x in out if not x.startswith('img ')]
    g=[]
    for n in i:
        if g and n==g[-1][1]+1: g[-1][1]=n
        else: g.append([n,n])
    if g: r.append('img '+', '.join(f'{a}-{b}' if a!=b else str(a) for a,b in g))
    return ', '.join(r)
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf8')]; R={r['clm']:r for r in R}
R=sorted(R.values(),key=lambda r:(int(re.match(r'\d+',r['clm'])[0]),r['clm']))
t=['| Clm | Scan | Leaves viewed | Blank, or image failed |','|---|---|---|---|']
for r in R:
    b=rng(r['blank']); m=(', ' if b else '')+'failed: '+', '.join(map(str,r['missing'])) if r['missing'] else ''
    t.append(f"| {r['clm']} | {r['bsb']} | {rng(r['shown'])} | {b}{m} |")
f=open(sys.argv[2],encoding='utf8').read()
f=re.sub(r'(<!-- BOOKS -->\n).*?(<!-- /BOOKS -->)',lambda m:m[1]+'\n'.join(t)+'\n'+m[2],f,flags=re.S)
open(sys.argv[2],'w',encoding='utf8',newline='\n').write(f); print(len(R),'books')
