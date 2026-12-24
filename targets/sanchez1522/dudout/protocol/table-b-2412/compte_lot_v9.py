"""compte.py : compte strict (PROTOCOLE). S = épelé exactement par la clé, sans valeur multiple ni code ?, sur des signes sans doute de copie,
lu pareil par les deux lecteurs et non marqué [?]. Le reste est trou."""
import re,subprocess,sys,difflib,os
H=os.path.dirname(os.path.abspath(__file__))
# lignes sans aucun signe chiffré (nuls à part) dans la copie gelée
CLAIR={l.split()[0] for l in open(sys.argv[1]+'_signs.txt',encoding='utf-8') if l[0]!='#' and all(t.startswith(('=','[')) or t.rstrip('?') in ('ll','dt','#o') for t in l.split()[1:])}
def norm(w): return re.sub('[^a-z]','',w.lower().replace('u','v').replace('j','i').replace('y','i'))
def words(p):
    o=[]
    for l in open(p,encoding='utf-8'):
        f=l.rstrip('\n').split(' ',1)
        if not re.match(r'\d+[rvp]\.\d\d$',f[0]): continue
        if f[0] in CLAIR: continue  # lignes toutes en clair
        t=re.sub(r'«[^»]*»',lambda m:'«%s»'%m[0][1:-1].replace(' ','_'),f[1] if len(f)>1 else '')
        for w in t.split(): o.append((f[0],w))
    return o
def kind(w):
    if w.startswith('«'): return 'C'
    if '[?]' in w: return 'Q'
    if '<' in w or '…' in w: return 'I'
    if '{' in w: return 'E'
    if '[' in w: return 'R'
    return 'W'
def joined(ws):
    o=[];pend=''
    for r,w in ws:
        k=kind(w)
        if k=='C': continue
        if w.endswith('-'): pend+=w[:-1]; continue
        if w.endswith('->'): pend+=w[:-2]+'>'; continue  # v9 : coupure notée dans les chevrons
        o.append((r,pend+w,kind(pend+w))); pend=''
    return o
# signes : tout jeton douteux devient illisible
with open('signes_sans_doute.txt','w',encoding='utf-8') as f:
    for l in open(sys.argv[1]+'_signs.txt',encoding='utf-8'):
        if l.split()[0] in CLAIR: continue
        f.write(l if l.startswith('#') else ' '.join(t if not t.endswith('?') else '[doute]' for t in l.split())+'\n')
L1=words('lecture1/LECTURE.txt'); d={}
for r,w in L1:
    k=kind(w); d.setdefault(r,[])
    d[r].append(w.replace('_','.').replace('»[?]','»') if k in 'CW' else '<'+re.sub(r'[<>\[\]{}†?·]','',w.replace('[?]',''))+'>'+('-' if w.endswith('-') else ''))
    if k not in 'CW' and w.endswith('-'): d[r][-1]=d[r][-1][:-1]
open('brouillon_L1.txt','w',encoding='utf-8').write('\n'.join(r+' '+' '.join(ws) for r,ws in d.items())+'\n')
j1,j2=joined(L1),joined(words('lecture2/LECTURE.txt'))
n1,n2=[norm(w) for _,w,_ in j1],[norm(w) for _,w,_ in j2]; ok=set()
for a,b,n in difflib.SequenceMatcher(None,n1,n2,False).get_matching_blocks():
    for i in range(n):
        if j1[a+i][2]=='W' and j2[b+i][2]=='W': ok.add(a+i)
noms=set()
for i in (1,2):
    for l in open('lecture%d/NOMS.txt'%i,encoding='utf-8'):
        f=l.split()
        if len(f)>1 and re.match(r'\d+[rvp]\.',f[0]):
            for w in f[1:]:
                if len(norm(w))>2 and norm(w) not in ('del','rei','sol','las','los'): noms.add((f[0],norm(w)))
print('mots chiffrés L1',len(j1),'L2',len(j2),'; lus pareil et sans doute',len(ok))
for T in 'AB':
    out=subprocess.run([sys.executable,'-B',H+'/etiquette_v5.py','brouillon_L1.txt','signes_sans_doute.txt',T,H+'/../cle-gelee/key_codes.tsv'],capture_output=True,text=True)
    assert out.returncode==0,out.stderr[-800:]
    tag=[]
    for l in out.stdout.splitlines():
        f=l.split(' ',1)
        if len(f)<2 or not re.match(r'\d+[rvp]\.',f[0]): continue
        for w in f[1].split():
            if w.startswith('«') or w.endswith('-') or w.endswith('->'): continue
            tag.append((f[0],w,'P' if w[0]=='{' else 'F' if w[0]=='?' else 'I' if w[0]=='<' else 'S'))
    assert len(tag)==len(j1),(len(tag),len(j1))
    S=[i for i,t in enumerate(tag) if t[2]=='S' and i in ok]; N=[i for i,(r,w,k) in enumerate(j1) if (r,norm(w)) in noms]
    hn=len(j1)-len(N); s2=len([i for i in S if i not in N])
    print('table %s : sûrs %d / %d = %.1f %% ; sans les noms %d / %d = %.1f %%'%(T,len(S),len(j1),100*len(S)/len(j1),s2,hn,100*s2/hn))
    import collections; print('  étiquettes',collections.Counter(t[2] for t in tag),'; S écartés faute d accord',len([1 for i,t in enumerate(tag) if t[2]=='S' and i not in ok]))
    for pg in dict.fromkeys(r.split('.')[0] for r,_,_ in j1):
        a=[i for i in range(len(j1)) if j1[i][0].split('.')[0]==pg]; print('  ',pg,len([i for i in a if i in S]),'/',len(a))
    with open('ETIQUETTES_%s.tsv'%T,'w',encoding='utf-8') as f:
        for i,t in enumerate(tag): f.write('%s\t%s\t%s\t%s\t%s\n'%(j1[i][0],j1[i][1],t[2],'S' if i in S else 'trou','nom' if i in N else ''))
    if T=='B': print('  trous B :',' '.join('%s:%s(%s)'%(j1[i][0],j1[i][1],t[2]) for i,t in enumerate(tag) if i not in S))
