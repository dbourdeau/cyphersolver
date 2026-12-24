"""Word counts of readers A and B and of their consensus. python3 -I -B count.py"""
import re,pathlib,difflib,unicodedata
H=pathlib.Path(__file__).resolve().parent/'lecture'
W=re.compile(r'§?(?:‹[^›]*›|\{[^}]*\}|\[[^\]]*\])\S*|\S+')
def words(f):
    o=[]
    for l in open(f,encoding='utf-8'):
        b=l.rstrip('\n').split('\t',1)[-1]; b=re.sub(r'<[^>]*>','',b)
        for w in W.findall(b):
            if w in('/','|','.',',') : continue
            g='N' if '‹' in w else 'R' if '[' in w else 'P' if ('{' in w or '[?]' in w) else 'S'
            n=unicodedata.normalize('NFD',re.sub(r'[§{}\[\]‹›?.,;:]','',w).lower()); n=''.join(c for c in n if c.isalnum()).replace('v','u').replace('y','i').replace('j','i')
            o.append((g,w.startswith('§'),n))
    return o
L={'218 (end, 13 Aug)':['218_02'],'219 (13 Aug)':['219_01','219_02','219_03','219_04','219_05'],'220 (27 Nov)':['220_02','220_03','220_04','220_05'],'221 (4 Dec)':['221_01','221_02','221_03']}
M={'218_02','219_02','219_03','219_04','220_02','220_03','220_04','220_05','221_02','221_03'}
R={'S':0,'P':1,'R':2,'N':3}
def cons(a,b):
    out=[]; sm=difflib.SequenceMatcher(None,[x[2] for x in a],[x[2] for x in b],False); mt={}
    for i,j,n in sm.get_matching_blocks():
        for k in range(n): mt[i+k]=j+k
    for i,x in enumerate(a):
        if i in mt: y=b[mt[i]]; g=max(x[0],y[0],key=R.get)
        else: g='N' if x[0]=='N' else 'P' if x[0]=='S' else x[0]
        out.append((g,x[1],x[2]))
    return out,sm.ratio()
def fmt(ws):
    c={k:sum(x[0]==k for x in ws) for k in 'SPRN'}; n=len(ws); nc=[x for x in ws if not x[1]]; s2=sum(x[0]=='S' for x in nc)
    return f"words {n}: sure {c['S']} ({c['S']/n:.1%}) probable {c['P']} restored {c['R']} not read {c['N']} | without codes: {s2}/{len(nc)} ({s2/max(1,len(nc)):.1%}) | sure+probable {(c['S']+c['P'])/n:.1%}"
for scope,flt in (('ALL PAGES',lambda p:True),('MEASURED PAGES ONLY',lambda p:p in M)):
    print('==',scope)
    for nm,ps in L.items():
        ps=[p for p in ps if flt(p)]
        if not ps: continue
        A=[w for p in ps for w in words(H/'A'/f'{p}.txt')]; B=[w for p in ps for w in words(H/'B'/f'{p}.txt')]; C,r=cons(A,B)
        print(nm,', '.join(ps)); print('  A',fmt(A)); print('  B',fmt(B)); print(f'  consensus (A aligned on B, ratio {r:.2f})',fmt(C))
print('== by page, consensus')
for p in sorted(x.stem for x in (H/'A').glob('*.txt')):
    C,r=cons(words(H/'A'/f'{p}.txt'),words(H/'B'/f'{p}.txt')); print(p,'measured' if p in M else 'not measured',f'agree {r:.2f}',fmt(C))
