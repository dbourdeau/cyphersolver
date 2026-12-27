"""score_readers.py READING_A READING_B : map each blind reader's words to our word numbers (by line, ordered alignment on letter similarity),
apply the frozen acceptance rule of frozen/S1803_DOUBTS.tsv, and report control accuracy on words that decode exactly (words/S1803_slips/align1.tsv dist 0)."""
import sys,re,json,itertools
sys.path.insert(0,'scripts/s1803'); from ruletest import load
key=json.load(open('words/S1803_slips/crop_key.json'))
src=[l for l in open('transcription/S1803.txt') if not l.startswith('#') and l.strip()]
ours=[[re.sub(r'\[(.)[^\]]*\]',r'\1',re.sub(r'\((.*?)[|)].*',r'\1',t.strip('{}'))).lower() for t in re.findall(r'\{[^}]*\}',l)] for l in src]
wn=[];k=1
for line in ours: wn.append(list(range(k,k+len(line)))); k+=len(line)
def parse_word(w):
    w=w.strip(); cut=w.endswith('~') or w.startswith('~') or w.split('{')[0].endswith('~'); w=w.replace('~','')
    alt=re.search(r'\{or[ _]([^}]*)\}',w); w=re.sub(r'\{[^}]*\}','',w)
    first=re.sub(r'\[(.)[^\]]*\]',r'\1',w)
    return dict(raw=w,first=first.lower().replace('j','i'),cut=cut,alt=alt.group(1) if alt else None)
def read(path):
    out={}
    for l in open(path):
        m=re.match(r'\s*(P\d\d)\s*\|(.*)',l)
        if m:
            body=re.sub(r'\{(?!or )[^}]*\}','',m.group(2))          # drop notes in braces
            body=re.sub(r'\{or ([^}]*)\}',lambda mm:'{or_'+mm.group(1).replace(' ','_')+'}',body)
            body=body.replace('(','')
            out[m.group(1)]=[parse_word(x.rstrip('.')) for x in body.split() if x.strip() and not re.fullmatch(r'[\d.,]+',x)]
    return out
def lev(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        p=d[:];d[0]=i
        for j,cb in enumerate(b,1): d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(ca!=cb))
    return d[-1]
def align(rw,line):
    # DP: reader words (contiguous stretch of the line) to our words; our words may be skipped inside (cost 0.8), outside free
    n,m=len(rw),len(line); INF=1e9
    D=[[INF]*(m+1) for _ in range(n+1)]; P={}
    for j in range(m+1): D[0][j]=0
    for i in range(1,n+1):
        for j in range(0,m+1):
            best=(D[i-1][j]+3,('skipR',))
            if j>0:
                c=lev(rw[i-1]['first'],line[j-1])/max(len(line[j-1]),1)
                best=min(best,(D[i-1][j-1]+c,('match',)),(D[i][j-1]+0.8,('skipO',)))
            D[i][j]=best[0]; P[(i,j)]=best[1]
    j=min(range(m+1),key=lambda j:D[n][j]); i=n; res={}
    while i>0:
        mv=P[(i,j)][0]
        if mv=='match': res[j-1]=rw[i-1]; i-=1; j-=1
        elif mv=='skipO': j-=1
        else: i-=1
    return res
def collect(path):
    R=read(path); per={}
    for name,words in R.items():
        ln=key[name+'.png']['line']; line=ours[ln-1]
        for idx,w in align(words,line).items():
            per.setdefault(wn[ln-1][idx],[]).append(w)
    return per
A=collect(sys.argv[1]); Bv=collect(sys.argv[2])
D=[l.rstrip('\n').split('\t') for l in open('frozen/S1803_DOUBTS.tsv') if not l.startswith('#')][1:]
def supports(ws,target,span):
    if not ws: return False,'not read'
    okall=True; notes=[]
    for w in ws:
        if w['cut']: continue
        f=w['first']; ok=True
        if 'len' in span and len(f)!=len(target): ok=False
        for s in span:
            if s=='len': continue
            s=int(s)-1
            if s>=len(f) or s>=len(target) or f[s]!=target[s]: ok=False
        notes.append(w['raw']+('{or '+w['alt']+'}' if w['alt'] else '')); okall=okall and ok
    if not notes: return False,'only cut'
    return okall,' / '.join(notes)
out=['id\tword\tsettled\ttarget\treaderA\treaderB\tA_supports\tB_supports\taccepted']
acc=0
for idd,word,line,settled,target,span,note in D:
    n=int(word); sp=span.split(',')
    a,na=supports(A.get(n),target,sp); b,nb=supports(Bv.get(n),target,sp)
    out.append('\t'.join([idd,word,settled,target,na,nb,str(a),str(b),'YES' if a and b else 'no'])); acc+=a and b
open('words/S1803_slips/blind_score.tsv','w').write('\n'.join(out)+'\n'); print('\n'.join(out)); print('accepted',acc,'of',len(D))
# controls: words decoding exactly (align1 dist 0) -> compare reader first reading with settled first variant letters
al=[l.rstrip('\n').split('\t') for l in open('words/S1803_slips/align1.tsv')][1:]
ctrl={int(r[0]):r[3] for r in al if r[8]=='0'}
for nm,per in (('A',A),('B',Bv)):
    tot=good=wtot=wgood=0
    for n,v in ctrl.items():
        for w in per.get(n,[]):
            if w['cut']: continue
            f=w['first']; wtot+=1; wgood+=(f==v)
            tot+=max(len(f),len(v)); good+=max(len(f),len(v))-lev(f,v)
    print(f'reader {nm}: control words {wgood}/{wtot} exact; control letters {good}/{tot} = {good/max(tot,1):.3f}')
# dump alignment for checking
with open('words/S1803_slips/reader_alignment.tsv','w') as f:
    f.write('n\tsettled\treaderA\treaderB\n')
    flat=[w for line in ours for w in line]
    for n in range(1,len(flat)+1):
        f.write(f"{n}\t{flat[n-1]}\t{' / '.join(w['raw']+('~' if w['cut'] else '') for w in A.get(n,[]))}\t{' / '.join(w['raw']+('~' if w['cut'] else '') for w in Bv.get(n,[]))}\n")
# mapped scoring (frozen/AMENDMENT_glyphmap.md)
GM=json.load(open('words/S1803_slips/glyph_map.json'))
def raw_first(w): return re.sub(r'\[(.)[^\]]*\]',r'\1',w['raw']).replace('j','i').replace('J','I')
def supports_m(ws,target,span,gm):
    if not ws: return False
    ok_any=False
    for w in ws:
        if w['cut']: continue
        f=raw_first(w); ok=True
        if 'len' in span and len(f)!=len(target): ok=False
        for s in span:
            if s=='len': continue
            s=int(s)-1
            if s>=len(f) or s>=len(target): ok=False; continue
            g=f[s]; e=gm.get(g)
            if e and e['n']>=3: ok = ok and e['maps']==[target[s]]
            else: ok = ok and g.lower()==target[s]
        if not ok: return False
        ok_any=True
    return ok_any
out2=['id\tword\ttarget\tA_mapped\tB_mapped\taccepted_mapped']; acc2=0
for idd,word,line,settled,target,span,note in D:
    n=int(word); sp=span.split(',')
    a=supports_m(A.get(n),target,sp,GM['A']); b=supports_m(Bv.get(n),target,sp,GM['B'])
    out2.append('\t'.join([idd,word,target,str(a),str(b),'YES' if a and b else 'no'])); acc2+=a and b
open('words/S1803_slips/blind_score_mapped.tsv','w').write('\n'.join(out2)+'\n'); print('\n'.join(out2)); print('accepted (mapped)',acc2,'of',len(D))
