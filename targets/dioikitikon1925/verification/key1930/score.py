"""Scores the glossed telegrams of the 1930 key against the 1925 key, as PLAN.txt says. python3 score.py writes RESULT.txt."""
import csv,re,random,collections,unicodedata,pathlib
H=pathlib.Path(__file__).parent;K=H.parent.parent/'key'
NEW=set('4147 4127 6830 2200 2084 5469 0126 3831 3162'.split())   # entries added after the test (from 173.103.49); the test was run without them
rd=lambda p:list(csv.DictReader([l for l in open(p,encoding='utf-8') if l[0]!='#'],delimiter='\t',quoting=3))
E={r['base']:r['entry'] for r in rd(K/'entries.tsv') if r['base'] not in NEW};F={r['group']:r['meaning'] for r in rd(K/'forms.tsv')}
OUT=[]
def say(*a):OUT.append(' '.join(map(str,a)));print(*a)
pl=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('ς','σ').strip(' ;—')
def ex(p):
    return [r for r in csv.DictReader([l for l in open(p,encoding='utf-8') if l[0]!='#'],delimiter='\t',quoting=3)]
W=collections.defaultdict(set);S=collections.defaultdict(set)
for b,e in E.items():
    if len(b)!=4:continue
    if '(syllable)' in e: S[pl(e.replace('(syllable)',''))].add(b)
    else:
        for w in re.split('[,:]',re.sub(r'\(.*?\)','',e)): W[pl(w)].add(b)
C=ex(H/'copy.tsv')
def collect(sets,kind):
    seen={};
    for r in C:
        if r['set'] in sets and r['kind']==kind and '?' not in r['group'] and r['lemma']:
            T=W if kind=='W' else S
            m=T.get(pl(r['lemma']))
            if m: seen.setdefault((pl(r['lemma'])),(r['group'][:4],sorted(m),r['doc'],r['lemma']))
    return seen
def show(name,seen,verbose=1):
    n=len(seen)
    if not n: say(name,'nothing to score');return
    a=[(g,m) for g,m,_,_ in seen.values()]
    hit=lambda P:sum(any(g[2:]==b[2:] for b in m) for g,m in P)
    h=hit(a);random.seed(1930);gs=[g for g,_ in a];ms=[m for _,m in a];best=collections.Counter()
    for _ in range(100000):
        random.shuffle(ms);best[hit(zip(gs,ms))]+=1
    ge=sum(v for k,v in best.items() if k>=h)
    say(f'{name}: {h} of {n} on the same row ({h/n:.0%}); shuffled mean {sum(k*v for k,v in best.items())/1e5:.2f}, max {max(best)}, {ge} of 100000 reach {h}')
    if verbose:
        for g,m,d,l in seen.values(): say('   ',d,g,l,'1925:',' '.join(m),'' if any(g[2:]==b[2:] for b in m) else '  <-- other row')
main=collect({'main'},'W');sec=collect({'second'},'W')
show('MAIN, words',main);show('SECOND, words',sec)
show('SECOND without the words already in MAIN',{k:v for k,v in sec.items() if k not in main},0)
al={**sec,**main};show('ALL, words',al,0)
show('ALL, syllables (apart)',collect({'main','second'},'S'))
# labels
def labels(seen):
    P=collections.defaultdict(collections.Counter);Q=collections.defaultdict(collections.Counter)
    for g,m,_,l in seen.values():
        b=next((b for b in m if b[2:]==g[2:]),m[0]); P[g[:2]][b[:2]]+=1;Q[b[:2]][g[:2]]+=1
    k=[c for c in P.values() if sum(c.values())>1]; t=sum(sum(c.values()) for c in k);u=sum(c.most_common(1)[0][1] for c in k)
    q=[c for c in Q.values() if sum(c.values())>1]; t2=sum(sum(c.values()) for c in q);u2=sum(c.most_common(1)[0][1] for c in q)
    return P,u,t,u2,t2
both={**{('s',k):v for k,v in collect({'main','second'},'S').items()},**al}
for nm,s in (('words',al),('words and syllables',both)):
    P,u,t,u2,t2=labels(s);say(f'LABELS ({nm}): 1930 to 1925 {u} of {t}; 1925 to 1930 {u2} of {t2}')
    v=list(s.values());gs=[x[0] for x in v];ms=[x[1] for x in v];random.seed(1930);r=[]
    for _ in range(2000):
        random.shuffle(ms);r.append(labels({i:(g,m,'','') for i,(g,m) in enumerate(zip(gs,ms))})[1]/t)
    say(f'   shuffled: mean {sum(r)/len(r):.0%}, max {max(r):.0%}')
for a in sorted(P):say('  ',a,dict(P[a]))
say('FORM SIGNS: the 1930 sign with 85 for 73 and 86 for 72')
for r in C:
    if r['kind']=='F':
        g=r['group'][:4];o={'85':'73','86':'72'}[g[:2]]+g[2:];say('  ',r['doc'],g,r['lemma'],'| 1925',o,F.get(o,'not known'))

say('\nPAGE 2 OF 173.113.149, fetched after the first scoring; same rules, copied and hashed before any lookup')
old={**{('s',k):v for k,v in collect({'main','second'},'S').items()},**al}
C[:]=C+ex(H/'copy_149-2.tsv')
w=collect({'third'},'W');y=collect({'third'},'S')
show('THIRD, words',w);show('THIRD, words not in the first two sets',{k:v for k,v in w.items() if k not in al},0)
show('THIRD, syllables (apart)',y)
P=labels(old)[0];ok=n=0
for nm,d in(('w',w),('s',y)):
    for k,(g,m,_,l) in d.items():
        if (k if nm=='w' else ('s',k)) in old or g[:2] not in P: continue
        n+=1;p=P[g[:2]].most_common(1)[0][0];h=any(b[:2]==p for b in m);ok+=h;say('  label',g[:2],'predicts',p,l,m,'yes' if h else '<-- NO')
say(f'LABELS predicted from the first two sets, words not seen there: {ok} of {n}')
say('not in the 1925 key, so not scorable:',[r['lemma'] for r in ex(H/'copy_149-2.tsv') if r['kind'] in'WS' and pl(r['lemma']) not in (W if r['kind']=='W' else S)])
(H/'RESULT.txt').write_text('\n'.join(OUT)+'\n',encoding='utf-8')
