"""usage: python3 -I -B measure2.py control|measure values_1910.tsv new_values_lot1.tsv KEY_FROZEN.tsv values_later.tsv pairs.tsv
pairs.tsv (header line): piece, n, number, mark, word_on_sheet, base_form, source (gloss|record|none), note. "?" after a number = doubtful, counted; "." = lost digit, no value.
A group counts when its number is in the table and it has a word. It agrees when the base form equals the value (accents and case ignored).
Shuffles: the words are dealt again at random among all groups that have one."""
import json,random,sys,unicodedata
SEED=19100620; N=200
BANDS=((1856,2094,1706),(3170,7891,1835))   # extent of the two constants as seen in lot 1
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if 'a'<=c<='z')
def tsv(p): return [l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip()]
mode,p24,pnew,pkey,plater,ppairs=sys.argv[1:]
T24={int(a[1].rstrip('?')):{norm(a[2]),norm(a[4])}-{''} for a in tsv(p24) if a[0]=='GRO'}
T140={**{int(a[0]):{norm(a[1])} for a in tsv(pnew)[1:]},**T24}
K={}
for p in (pkey,plater):
    for a in tsv(p):
        if a[0].isdigit(): K.setdefault(int(a[0]),{norm(a[1])})
def const(n):
    for a,b,k in BANDS:
        if a<=n<=b: return K.get(n-k)
P=[a+['']*(8-len(a)) for a in tsv(ppairs)[1:]]
G=[(a[0],a[1],int(a[2].rstrip('?')) if a[2].rstrip('?').isdigit() else None,norm(a[5]),a[6]) for a in P]
C={n:v for n in {g[2] for g in G if g[2]} if (v:=const(n))}
def run(name,T,rows,verdict=False):
    W=[g for g in rows if g[3]]; ev=[i for i,g in enumerate(W) if g[2] in T]
    o={'table':name,'groups':len(rows),'with_word':len(W),'cases':len(ev),'distinct_numbers':len({W[i][2] for i in ev}),'in_table_without_word':sum(1 for g in rows if not g[3] and g[2] in T)}
    if ev:
        r=random.Random(SEED); w=[g[3] for g in W]; s=[]
        for _ in range(N):
            r.shuffle(w); s.append(sum(w[i] in T[W[i][2]] for i in ev)/len(ev))
        s.sort(); o.update(best_of_200=round(s[-1],4),median_of_200=round(s[N//2],4))
        if mode=='measure':
            ok=[i for i in ev if W[i][3] in T[W[i][2]]]; S=len(ok)/len(ev); o.update(agree=len(ok),S=round(S,4))
            if verdict: o['verdict']='no verdict (fewer than 12 cases)' if len(ev)<12 else 'met' if S>=.85 and S>=s[-1]+.30 else 'not met'
            o['differ']=[(W[i][0],W[i][2],W[i][3],sorted(T[W[i][2]])) for i in ev if i not in ok]
    elif verdict: o['verdict']='no verdict (no case)'
    print(json.dumps(o,ensure_ascii=False))
pieces=list(dict.fromkeys(g[0] for g in G)); gl=[g for g in G if g[4]=='gloss']
print('# MAIN: 24 numbers of #5680, all pieces together'); run('T24',T24,G,True)
print('# exploratory'); run('T24, sheet words only',T24,gl)
run('T140',T140,G); run('T140, sheet words only',T140,gl)
run('116 values of lot 1 only',{n:v for n,v in T140.items() if n not in T24},G)
run('constants 1706/1835',C,G); run('constants, numbers outside T140',{n:v for n,v in C.items() if n not in T140},G)
print('# by piece')
for p in pieces:
    for nm,T in (('T24',T24),('T140',T140),('constants',C)): run(p+' '+nm,T,[g for g in G if g[0]==p])
