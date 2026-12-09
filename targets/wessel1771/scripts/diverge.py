import re,difflib,json
def toks(fn):
    d={}
    for l in open(fn,encoding='utf8'):
        if l.startswith('#') or ' : ' not in l: continue
        i,r=l.rstrip().split(' : ',1); r=re.sub(r'\[.*?\]','',r)
        d[i]=[t for t in r.replace('/',' ').split() if t not in(',','.',';')]
    return d
items=[]
for T in('T1','T2'):
    a=toks(f'trans/{T}_passe1.txt');b=toks(f'trans/{T}_passe2.txt')
    for i in a:
        x=a[i];y=b.get(i,[])
        sm=difflib.SequenceMatcher(None,x,y,autojunk=False)
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if op!='equal': items.append(dict(line=i,kind='diverge',ctx_left=x[max(0,i1-3):i1],p1=x[i1:i2],p2=y[j1:j2],ctx_right=x[i2:i2+3],pos1=i1))
        for k,t in enumerate(x):
            if t in('r','D**','U**') and any(k==i1 or i1<=k<i2 for op,i1,i2,j1,j2 in sm.get_opcodes() if op=='equal'):
                items.append(dict(line=i,kind='cible',tok=t,ctx_left=x[max(0,k-3):k],ctx_right=x[k+1:k+4],pos1=k))
json.dump(items,open('trans/pass3_items.json','w'),ensure_ascii=False,indent=0)
print(len(items),sum(1 for i in items if i['kind']=='diverge'))
