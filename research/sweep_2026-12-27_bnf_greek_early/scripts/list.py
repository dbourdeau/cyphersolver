import json,glob,re,sys,collections
sys.stdout.reconfigure(encoding='utf8')
B='C:/Users/dbour/AppData/Local/Temp/claude/s/012031583514/scratchpad/'
R={}
for f in glob.glob(B+'am/nt/w*.jsonl'):
    for l in open(f,encoding='utf8'):
        r=json.loads(l); R[r['n']]=r
G={r['cote']:r for r in R.values() if re.match(r'(Suppl[ée]ment )?[Gg]rec|Coislin|Smith',r.get('cote',''))}
done={l.split('\t')[0] for l in open(B+'fly/log.tsv',encoding='utf8')}
print(len(G),'scan',sum(1 for r in G.values() if r.get('g')),'done',len(done))

rom={'I':1,'V':5,'X':10}
def rn(s):
    t=0
    for a,b in zip(s,s[1:]+' '):
        v=rom[a]; t+= -v if b in rom and rom[b]>v else v
    return t
Q=[];nd=[]
import ast
for k,r in G.items():
    g=r.get('g')
    if not g or k in done: continue
    if isinstance(g,str): g=ast.literal_eval(g)
    t=r['t']; j=t.find('Cote : '); d=t[j+7+len(k):j+160+len(k)]; d=d.split('Manuscrit en')[0]
    cs=[rn(m) for m in re.findall(r'(?<![A-Za-z])([IVX]{1,5})(?=\s*(?:e\s*(?:-|\(|,|si|et|ou|/)|si[èe]cle))',d)]
    W={'huitième':8,'neuvième':9,'dixième':10,'onzième':11,'douzième':12,'treizième':13,'quatorzième':14,'quinzième':15,'seizième':16}
    cs+=[v for w,v in W.items() if w in d.lower()]
    cs=[c for c in cs if 3<c<20]
    ys=[int(y) for y in re.findall(r'(?<!\d)(\d{3,4})(?!\d)',d) if 700<int(y)<1900]
    c=min(cs) if cs else (min(ys)//100+1 if ys else None)
    if c is None: nd.append((k,d[:70])); c=98
    Q.append((c,k,g[-1],len(g),d[:80]))
Q.sort(key=lambda q:(q[0],q[1])); print(len(Q),'no date',len(nd),nd[:5]); print(sorted(collections.Counter(q[0] for q in Q).items()))
for q in Q[:25]: print(q)
json.dump(Q,open('q.json','w',encoding='utf8'),ensure_ascii=False)
