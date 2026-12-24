import sys,re,os,math,random,glob
sys.stdout.reconfigure(encoding='utf8')
sys.path.insert(0,'research/hunt_2026-12-23/wbh_z1')
from zarnica import K,C
from collections import Counter
J=dict(p.split() for p in "96 н,21 а,42 ч,77 д,49 в,13 о,83 у,91 е,82 м,68 л,69 т,27 п,41 р,55 с,54 к,15 я,40 и,98 ю,84 ы".split(','))
rus=''.join(re.sub('[^а-я]','',open(f,encoding='utf8',errors='ignore').read().lower().replace('ё','е')) for f in glob.glob('targets/*192*/**/ru.txt',recursive=True))
tri=Counter(rus[i:i+3] for i in range(len(rus)-2)); N=sum(tri.values()); print('ru',len(rus))
def sc(d,K):
    t=''.join('' if K.get(d[i:i+2])=='|' else K.get(d[i:i+2],'·') for i in range(0,len(d)-1,2)); t=[t[i:i+3] for i in range(len(t)-2)]
    return sum(math.log((tri[x]+.05)/N) for x in t)/max(1,len(t))
full=[];s2=set();nf=0
pats=['targets/*19[12]*','research/*2026-1[012]*','research/hunt*']
fs={'catalogue.json','research/leads.json'}
for p in pats:
    for r0 in glob.glob(p):
        for r,_,ff in os.walk(r0):
            for f in ff:
                if f.rsplit('.',1)[-1] in('txt','tsv','json','md','csv','rows','in','py'): fs.add(os.path.join(r,f))
for f in sorted(fs):
    if not os.path.exists(f) or os.path.getsize(f)>4e7: continue
    nf+=1; s=open(f,encoding='utf8',errors='ignore').read()
    run=[]
    def flush():
        if len(run)>=11:
            d=''.join(run)[:800]
            if d[:40] not in s2: s2.add(d[:40]); full.append((d,f))
        run.clear()
    for tok in re.findall(r'\d+|[^\W\d]{2,}|[<>=]{2,}',s.replace('\\n',' ')):
        if tok.isdigit() and len(tok) in (4,5): run.append(tok)
        else: flush()
    flush()
print('files',nf,'digit runs of 11+ groups',len(full),flush=True)
full.append((re.sub(r'\D','',C.split('/')[0])[60:360],'CONTROL 9582'))
def test(name,K):
    random.seed(1);tabs=[]
    for _ in range(20):
        v=list(K.values());random.shuffle(v);tabs.append(dict(zip(K,v)))
    r=[]
    for d,f in full:
        for o in (0,1):
            dd=d[o:400]; p=[dd[i:i+2] for i in range(0,len(dd)-1,2)]; cov=sum(x in K for x in p)/len(p)
            if name!='ZARNICA' and cov<.5: continue
            a=sc(dd,K); b=[sc(dd,t) for t in tabs]; mu=sum(b)/20; sd=(sum((x-mu)**2 for x in b)/20)**.5 or 1
            r.append(((a-mu)/sd,a,len(d),o,round(cov,2),round(p.count('85')/len(p),2),f))
    print(name,len(r),'tests'); 
    for x in sorted(r,reverse=True)[:12]: print('  z %.1f score %.2f digits %d phase %d cover %s share85 %s %s'%x)
    print('  by share of 85:')
    for x in sorted(r,key=lambda x:-x[5])[:6]: print('  z %.1f score %.2f digits %d phase %d cover %s share85 %s %s'%x)
    sys.stdout.flush()
test('ZARNICA',K); test('5 June table',J)
