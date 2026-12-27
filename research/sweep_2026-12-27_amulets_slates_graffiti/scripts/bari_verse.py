"""As bari_match.py, but the corpus is cut down to the first letter of each sentence, each clause (comma too), each line, each capitalised word."""
import sys,random
src=open(sys.path[0]+'/bari_match.py',encoding='utf-8').read(); part1=src[:src.index("W=[];src=[]")]
part2=src[src.index("def code(a)"):src.index("F={'et'")].replace("''.join(W[i][0] for i in idx)","idx"); exec(part1); exec(part2)
raw=[]
for a in arg:
    if a.endswith('.zip'):
        z=zipfile.ZipFile(a); raw+=[z.read(f).decode('utf-8','replace') for f in z.namelist() if f.endswith('.txt')]
    else: raw.append(open(a,encoding='utf-8',errors='replace').read())
def norm(t):
    t=unicodedata.normalize('NFD',t); return ''.join(c for c in t if not unicodedata.combining(c))
t=norm('\n'.join(raw)); m=str.maketrans('JUKY','IVCI')
st={'sentences':r'[.;:?!]\W*(?:\d+\W*)*([A-Za-z])','clauses':r'[.;:?!,]\W*(?:\d+\W*)*([A-Za-z])','lines':r'\n\W*(?:\d+\W*)*([A-Za-z])','capitals':r'(?<![A-Za-z])([A-Z])'}
random.seed(9)
for n,rx in st.items():
    s=''.join(re.findall(rx,t)).upper().translate(m); db=prep(s)
    q=[(round(search(v,db)[2][0],1),k) for k,v in orders(S,R).items()]; sh=[]
    for _ in range(6):
        s2={k:''.join(random.sample(v,len(v))) for k,v in S.items()}; r2={k:[s2[k][i:i+4] for i in range(0,72,4)] for k in('left','right')}; sh.append(round(max(search(v,db)[2][0] for v in orders(s2,r2).values()),1))
    c=[]
    for _ in range(3):
        i=random.randrange(len(s)-700); c.append(round(search(''.join(x if random.random()>.1 else 'A' for x in s[i:i+624]),db)[2][0]))
    print(n,len(s),'plate',max(q),'shuffled',sorted(sh,reverse=True),'planted (10% wrong)',c,flush=True)
