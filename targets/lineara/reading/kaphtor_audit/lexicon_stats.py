import json,sys,subprocess,re
from collections import Counter
K=sys.argv[1]
def load(rev):
    b=subprocess.run(['git','-C',K,'show',f'{rev}:data/linear-a/lexicon.json'],capture_output=True).stdout.decode('utf8')
    if b.startswith('version https://git-lfs'): return None
    d=json.loads(b); return d
d=json.load(open(K+'/data/linear-a/lexicon.json',encoding='utf8'))
E=d['entries'] if isinstance(d,dict) and 'entries' in d else d
if isinstance(E,dict): E=[dict(v,form=v.get('form',k)) for k,v in E.items() if isinstance(v,dict)]
print(len(E),json.dumps(E[5],ensure_ascii=False)[:900])
print(Counter(e.get('confidence') for e in E)); print(Counter(str(e.get('language_layer') or e.get('layer') or e.get('language_family')) for e in E).most_common(15))
at=lambda e:len(e.get('attestations') or [])
for t in ('CONFIRMED','PROBABLE','CANDIDATE','SPECULATIVE'):
    X=[e for e in E if e.get('confidence')==t]; print(t,len(X),'on one document only:',sum(at(e)<=1 for e in X))
revs=subprocess.run(['git','-C',K,'log','--format=%h %ad','--date=short','--','data/linear-a/lexicon.json'],capture_output=True,text=True).stdout.split('\n')
revs=[x for x in revs if x]; print(len(revs),revs[0],revs[-1])
old=load(revs[-1].split()[0])
if old:
    O=old['entries'] if 'entries' in old else old
    if isinstance(O,dict): O=[dict(v,form=v.get('form',k)) for k,v in O.items() if isinstance(v,dict)]
    o={e['word']:e for e in O}; n={e['word']:e for e in E}; c=[f for f in o if f in n]
    print('old',len(o),'common',len(c),'dropped',len([f for f in o if f not in n]),'meaning text changed',sum(o[f].get('meaning')!=n[f].get('meaning') for f in c))
    r=lambda e:str(e.get('root'))
    ch=[f for f in c if r(o[f])!=r(n[f])]; print('root changed',len(ch)); 
    for f in ch[:14]: print('  ',f,r(o[f]),o[f].get('meaning'),'->',r(n[f]),n[f].get('meaning'))
