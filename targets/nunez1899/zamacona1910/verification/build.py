"""Build dictionary.tsv from the pairs, check the date words, count. python3 -I -B build.py [--write]"""
import pathlib,sys,re,random,unicodedata
H=pathlib.Path(__file__).resolve().parent; T=H.parent
n=lambda s:re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
GARBLED={'enereza':'entereza','agit':'agil','tirabolas':'tirabotas','dinasty':'dynasty','hashness':'harshness'}
OLD={}
for f in('cle_1899_1900.tsv','cle_nunez_key.tsv'):
    for l in open(H/f,encoding='utf-8'):
        if l[0]=='#' or l.startswith('code\t'): continue
        p=l.rstrip('\n').split('\t')
        if ' ' not in p[0] and '[' not in p[1]: OLD.setdefault(n(p[0]),p[1])
V={}
for f in('paires_par_piece.txt','paires_par_piece_2.txt'):
    for l in open(H/f,encoding='utf-8'):
        a,r=l.rstrip().split(': ',1)
        for x in r.split('; '):
            w,v=x.split('=',1); w=n(w)
            if a=='168' and w=='dictator': w='dictador'      # DICTATOR on the form, "con" in the clear: DICTADOR
            V.setdefault(w,{}).setdefault(v,[]).append(a)
rows=[]
for w in sorted(V):
    d=V[w]; note=''
    if GARBLED.get(w): note=f'probably {GARBLED[w].upper()} garbled in transmission'
    c=sum(len(set(x)) for x in d.values())
    rows.append((w,' / '.join(sorted(d,key=lambda v:-len(d[v]))),str(c),' '.join(sorted({x for l in d.values() for x in l},key=lambda s:int(re.match(r'\d+',s)[0]))),OLD.get(w,''),note))
out='# Hacienda word code, London and Paris agency, 1910. From cables of CDLIV.2a.1910.33 and their period clear texts.\n# cables: last number of the shelfmark (14-16 is one cable). old: value in the 1899-1900 tables, if any.\ncode\tplain\tcables_n\tcables\told\tnote\n'+''.join('\t'.join(x or '-' for x in r)+'\n' for r in rows)
f=T/'dictionary.tsv'
if '--write' in sys.argv: f.write_text(out,encoding='utf-8')
assert f.read_text(encoding='utf-8')==out,'dictionary.tsv does not follow from the pairs'
print(len(rows),'code words;',sum(int(r[2])>1 for r in rows),'in two cables or more;',sum(bool(r[4]) for r in rows),'already in the 1899-1900 tables;',sum(not r[4] for r in rows),'new;',sum(bool(r[5]) for r in rows),'garbled forms')
M='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
D=[]
for r in rows:
    m=re.match(r'(\d+)º? (\w+)$',r[1])
    if m and m[2] in M and r[0][0]=='d': k=M.index(m[2])+1; D.append((r[0],(k>6,int(m[1]),k)))
def lis(s):
    b=[]
    for i,x in enumerate(s): b.append(1+max([b[j] for j in range(i) if s[j]<x],default=0))
    return max(b)
s=[x[1] for x in D]; rnd=random.Random(1910); w=[]
for _ in range(2000): t=s[:]; rnd.shuffle(t); w.append(lis(t))
print('date words',len(D),'| longest run in order',lis(s),'| best of 2,000 shuffles',max(w))
# the whole code in order: longest run in alphabetical order on both sides, letter by letter (date words left out)
import bisect,collections
B=collections.defaultdict(list)
dates={x[0] for x in D}
for r in rows:
    if not r[5] and r[0] not in dates: B[r[0][0]].append(n(r[1].split(' / ')[0]))
def run(s):
    b=[]
    for x in s:
        i=bisect.bisect_right(b,x); b[i:i+1]=[x]
    return len(b)
tot=sum(map(run,B.values())); best=0
for _ in range(2000):
    z=0
    for v in B.values(): t=v[:]; rnd.shuffle(t); z+=run(t)
    best=max(best,z)
print('other words',sum(map(len,B.values())),'| in order, sum over letters',tot,'| best of 2,000 shuffles',best)
