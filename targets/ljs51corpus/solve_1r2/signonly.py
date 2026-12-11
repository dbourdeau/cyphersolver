import sys, re, collections, math, json, itertools, pickle, os
sys.path.insert(0,'targets/ljs51corpus/solve_1r2')
from metre import bare
CORP={'poetry':['ar-classical-poetry'],'prose':['ar-safadi-kashf','ar-safadi-alhan','ar-umari-tarif'],'mamluk_all':['ar-ibn-nubata-diwan','ar-safadi-alhan','ar-safadi-kashf','ar-safi-hilli-diwan','ar-umari-tarif']}
def build(names):
    uni=collections.Counter();big=collections.Counter()
    for n in names:
        for l in open(f'lang/corpora/{n}.txt',encoding='utf8'):
            ws=[w for w in (bare(x) for x in l.split()) if w]
            uni.update(ws)
            for a,b in zip(ws,ws[1:]): big[a,b]+=1
    return uni,big
# groups: (signs, pattern) pattern chars: letter fixed, or label for free
FIX={}
d=json.load(open('targets/ljs51corpus/keys_eye/1r.2.json',encoding='utf8'))
lab={};let={}
for s in d['shapes']:
    for g in s['signs']: lab[g]=s['label']; let[g]=s.get('letter')
V2=[r[0] for r in d['reading']['verse_2']['letters']]
red={r[0]:r[1].replace('?','') for r in d['reading']['verse_2']['letters']}
groups=[V2[0:3],V2[3:7],V2[7:10],V2[10:15],V2[15:17],V2[17:20],V2[20:27],V2[27:29],V2[29:32],V2[32:36]]
print([len(g) for g in groups])
DOUBT={'4.13','4.14','5.2','6.1','5.3','6.5'} if '--strict' not in sys.argv else set()
def pat(g):
    return [ (let[s] if (let.get(s) and s not in DOUBT) else '@'+lab[s]) for s in g ]
pats=[pat(g) for g in groups]
for g,p in zip(groups,pats): print(g,p)
def cands(p,uni,minc):
    L=len(p);out=[]
    for w,c in uni.items():
        if len(w)!=L or c<minc: continue
        asg={};ok=True
        for ch,q in zip(w,p):
            if q.startswith('@'):
                if asg.setdefault(q,ch)!=ch: ok=False;break
            elif q!=ch: ok=False;break
        if ok: out.append((w,c,asg))
    return out
def run(mode,minc=2):
    uni,big=build(CORP[mode]); N=sum(uni.values())
    C=[cands(p,uni,minc) for p in pats]
    print(mode,'vocab',len(uni),'cands per group',[len(c) for c in C])
    # beam over groups, consistency of labels
    beam=[(0.0,[],{})]
    for gi,cs in enumerate(C):
        nb=[]
        cs=sorted(cs,key=lambda x:-x[1])[:400]
        for sc,ws,asg in beam:
            for w,c,a in cs:
                if any(asg.get(k,v)!=v for k,v in a.items()): continue
                s=math.log(c/N)
                if ws: 
                    b=big[ws[-1],w]; s+=math.log((b+0.1)/(uni[ws[-1]]+0.1*1000)) - math.log(c/N) + math.log(c/N)
                n2=dict(asg);n2.update(a)
                nb.append((sc+s,ws+[w],n2))
        nb.sort(key=lambda x:-x[0]); beam=nb[:3000]
    return beam,C
if __name__=='__main__':
    mode=sys.argv[1]
    beam,C=run(mode)
    print(len(beam))
    # free signs & red agreement
    freesigns={}
    for g in groups:
        for s in g:
            if lab[s] not in freesigns and not (let.get(s) and s not in DOUBT): freesigns[lab[s]]=[x for x in V2 if lab[x]==lab[s] and not (let.get(x) and x not in DOUBT)]
    for sc,ws,asg in beam[:25]:
        agree=0;tot=0
        for k,v in asg.items():
            for s in freesigns[k[1:]]:
                r=red.get(s,'')
                if r: tot+=1;agree+= (r==v)
        print(round(sc,1),' '.join(ws),'| red agree %d/%d'%(agree,tot))
