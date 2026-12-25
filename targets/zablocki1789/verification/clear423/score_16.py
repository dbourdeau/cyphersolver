"""score_16.py (run in targets/zablocki1789): RULE_16.md. Writes verification/clear423/clear_No*.txt, scores/, WORDS_16.tsv, ERRORS_16.tsv."""
import re,sys,os,json,difflib,subprocess,unicodedata,collections
sys.path[:0]=['../../docs','tools','../../research/reading_audit','../..']
import v10_relabel as v
V='verification/clear423/'
def norm(s): return re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae')) if unicodedata.category(c)!='Mn'))
U={48:(246,247),50:(255,256),51:(268,271),52:(272,275),53:(276,278),54:(282,285),55:(288,290),56:(291,295),57:(297,301),58:(306,307),59:(308,310),60:(315,318),61:(321,322),62:(323,325),63:(326,329),64:(339,340)}
def load(p):
    d={}
    for f in p:
        for l in open(V+f,encoding='utf-8'):
            m=re.match(r'(z423_s(\d+)[LR]\d+) ?(.*)',l.rstrip('\n'))
            if m: d[m[1]]=(int(m[2]),m[3])
    return d
C,D=load(('M_C.txt','N_C.txt')),load(('M_D.txt','N_D.txt')); assert list(C)==list(D); tot=same=0; rec={}
for k,(s,c) in C.items():
    d=D[k][1]; a,b=c.split(),d.split(); na=[norm(x) if '[' not in x else '\0' for x in a]; nb=[norm(x) if '[' not in x else '\1' for x in b]; out=[]
    for o,i,j,x,y in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if o=='equal' or (o!='insert' and ''.join(na[i:j])==''.join(nb[x:y])): out+=a[i:j]; same+=j-i
        else: out.append('[...]')
    tot+=len(a); rec[k]=(s,' '.join(out))
print('clear words',tot,'agreed',same)
os.makedirs(V+'scores',exist_ok=True); clr={}
for n,(a,b) in U.items():
    clr[n]=[t for s,t in rec.values() if a<=s<=b]; pg=None
    with open(V+f'clear_No{n}.txt','w') as f:
        for s,t in rec.values():
            if a<=s<=b:
                if s!=pg: pg=s; f.write(f'[s{s}]\n')
                f.write(re.sub(r'^\[\.\.\.\]\s*','',t)+'\n')
def body(t):
    b=v.reading_body(t); b=re.sub(r'(?m)^[*`]*(p\d+|s\d+[LR]?)[.\w]*[*`:]*',' ',b); b=re.sub(r'(?m)^#.*$','',b); return re.sub(r'(\w)-\s*\n\s*-?(\w)',r'\1\2',b)
def acc(t,cl,guess=False):
    c=norm(' '.join(cl)); s='';w=[]
    for x in body(t).replace('_',' ').split():
        g=re.fullmatch(r'\[\?([^\]\d]+)\][.,;:]*',x)
        if '[' in x or ']' in x:
            if g and guess and norm(g[1]): w.append((g[1],len(s),1)); s+=norm(g[1])
            else: s+='#'
        elif norm(x): w.append((x,len(s),0)); s+=norm(x)
    hit=[0]*len(s)
    for b in difflib.SequenceMatcher(None,s,c,autojunk=False).get_matching_blocks():
        if b.size>=3:
            for i in range(b.a,b.a+b.size): hit[i]=1
    return [(x,all(hit[p:p+len(norm(x))]),g) for x,p,g in w]
lab={}
for n in U: lab[n]=re.search(r'Label (R\d+), reader ([A-Z])',open(f"readings/No{'50x' if n==48 else n}.fr.md",encoding='utf-8').read()).groups()
K=list(U); out=['no\tgroups_scored\thits\tR\tcontrol_rank_worst\tcontrol_R_max\tvalued_precision\treader\tof_record\twords\tright\tright_share\tfloor\twords_no_capitals\tright_no_capitals\tguesses\tguesses_right']; err=['no\treader\tword']
for i,n in enumerate(K):
    x='50x' if n==48 else str(n); lot='lot1' if n in(58,60,62,64) else 'lot2'
    subprocess.run([sys.executable,'-I','-B','tools/scorer_A.py','--key','../zablocki1780/key/v8/key_v8.tsv','--cipher',f'{lot}/cipher_No{x}.txt','--clear',V+f'clear_No{n}.txt','--name',f'No{n}','--out',V+'scores'],check=True,stdout=subprocess.DEVNULL)
    r=open(V+f'scores/No{n}_report.txt',encoding='utf-8').read(); m=re.search(r'(\d+) / (\d+) = ([\d.]+)%',r); pr=re.search(r'(?m)^full +SP +strict +no +in +with .*?\| +([\d.]+)%',r)
    c=re.findall(r'(?m)^  A14a.* R [\d.]+ / ([\d.]+) / [\d.]+ / (\d+) of 5001',r); assert len(c)==4
    L,own=lab[n]
    for rd in ('EF' if lot=='lot1' else 'GH'):
        t=open(f'readings/raw_{rd}/READING_{L}.md',encoding='utf-8').read(); a=acc(t,clr[n]); fl=acc(t,clr[K[(i+1)%16]]); nc=[z for z in a if not z[0].lstrip("«»\"'(")[:1].isupper()]
        g=[z for z in acc(t,clr[n],True) if z[2]]
        out.append('\t'.join(map(str,[n,m[2],m[1],m[3],max(int(z[1]) for z in c),max(float(z[0]) for z in c),pr[1],rd,'yes' if rd==own else '',len(a),sum(z[1] for z in a),'%.3f'%(sum(z[1] for z in a)/len(a)),'%.3f'%(sum(z[1] for z in fl)/len(fl)),len(nc),sum(z[1] for z in nc),len(g),sum(z[1] for z in g)])))
        if rd==own: err+=[f'{n}\t{rd}\t{z[0]}' for z in a if not z[1]]
    print(out[-1],flush=True)
open(V+'WORDS_16.tsv','w').write('\n'.join(out)+'\n'); open(V+'ERRORS_16.tsv','w').write('\n'.join(err)+'\n')
