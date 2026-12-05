"""count_reetz.py: align the intended French words of 1675-06-24_reetz_words_spec.txt (in order) with the transcribed groups and the key, and count sure words by the rule of 19 Nov 2026. A word is a hole when any group is unvalued, doubtful (?) or probable (PROV), or when a letter is corrected {x} or supplied (x). Prints the holes (tab separated: word, correction, group status, codes, line) and the totals."""
import re,sys,unicodedata
N=lambda x:''.join(c for c in unicodedata.normalize('NFD',x) if not unicodedata.combining(c)) if x else x
import os
D=os.path.dirname(os.path.abspath(__file__))+'/'
key={}
for ln in open(D+'1675-06-24_reetz_key.tsv'):
    if ln.startswith('#') or not ln.strip(): continue
    k,v=ln.rstrip('\n').split('\t')[:2]; key[k]=N(v)
# Provisional in the contributor's table (619, 461, FRAMEDQ, 231) and values met once, fitted to the word they stand in (PY, Csup, 21, 20, 600, 740): probable, so holes by the rule of 19 Nov 2026.
PROV={'619','461','FRAMEDQ','231','PY','Csup','21','20','600','740'}
# tokens
toks=[]
for ln in open(D+'1675-06-24_reetz_transcription.txt'):
    if ln.startswith('#') or not ln.strip(): continue
    ref,body=ln.rstrip('\n').split('\t',1)
    for t in re.findall(r'<[^>]*>|\S+',body):
        if t.startswith('<'): continue
        q=t.endswith('?'); c=t.rstrip('?')
        if c in key: toks.append(dict(code=c,val=key[c],st='doubt' if q else ('prov' if c in PROV else 'ok'),ref=ref))
        else: toks.append(dict(code=c,val=None,st='unk',ref=ref))
print('# groups',len(toks))
spec=open(D+'1675-06-24_reetz_words_spec.txt').read().split()
i=0;res=[]
for w in spec:
    # parse
    parts=re.findall(r'\[[^\]]*\]|\{[^}]*\}|\([^)]*\)|[a-z\-]+',w)
    used=[];flag=[]
    for p in parts:
        if p[0]=='[':
            t=toks[i];assert t['val'] is None,(w,t);used.append(t);i+=1
        elif p[0]=='{':
            t=toks[i];used.append(t);flag.append('corrected '+p[1:-1]+'<-'+str(t['val']));i+=1
        elif p[0]=='(':
            flag.append('supplied '+p[1:-1])
        else:
            rest=p.replace('-','')
            while rest:
                t=toks[i]
                if t['val'] is None or not rest.startswith(t['val']): raise SystemExit(f'fail {w} at {t} rest={rest}')
                rest=rest[len(t['val']):];used.append(t);i+=1
    bad=[t['st'] for t in used if t['st']!='ok']
    res.append((w,used,flag,bad))
assert i==len(toks),(i,len(toks),toks[i:i+5])
sure=[r for r in res if not r[2] and not r[3]]
print('# cipher words',len(res),'; sure',len(sure),'; holes',len(res)-len(sure),'; share',round(len(sure)/len(res),3))
for w,u,f,b in res:
    if f or b: print('HOLE\t'+w+'\t'+('; '.join(f) or '-')+'\t'+(','.join(sorted(set(b))) or '-')+'\t'+','.join(t['code'] for t in u if t['st']!='ok')+'\t'+u[0]['ref'])
