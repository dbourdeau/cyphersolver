import csv,re,sys,unicodedata
T=sys.argv[1]
def nz(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
k={r[0]:(r[1],r[2]) for r in csv.reader(open('cle-gelee.tsv'),delimiter='\t') if r[2] in 'GDP'}
d={}
for l in open('copies/deduction2.tsv'):
    if not l.strip(): break
    c=l.rstrip('\n').split('\t'); d[c[0]]=c[1]
occ={}
for l in open('passages.txt'):
    for m in re.finditer(r'\b[A-Z]?\d+\b',re.sub(r'\{[^}]*\}','§',l.split(': ',1)[1])): occ[m.group()]=occ.get(m.group(),0)+1
occ.pop('178',None); occ['G178']=1
solo="424 98 1290 936 493 1149 581 1200 Q372 756 477 299 967 369 469 770 875".split()
out={}
for n,(v,g) in k.items():
    if g=='G': out[n]=('A',v,'gloss','')
    elif nz(d.get(n,''))==nz(v): out[n]=('A' if g=='D' else 'B',v,'context, both','')
    else: out[n]=('C',v,'context, disputed',d.get(n,''))
for n in solo: out[n]=('C',d[n],'context, second solver only','-')
key=lambda n:(n[0].isalpha(),n[0] if n[0].isalpha() else '',int(re.sub(r'\D','',n)))
with open(T+'/key.tsv','x') as f:
    f.write("# Munich to Ritter (Vienna), 1778, BayHStA Gesandtschaft Wien 713. PROPOSED, NOT VALIDATED: no test on a part kept out was possible.\n# A = written above the number at the time, or found from context by two solvers blind to each other and fitting two places or more; B = found by both, one place; C = disputed, or one solver only.\nnumber\tgrade\tvalue\tbasis\toccurrences\tother_reading\n")
    for n in sorted(out,key=key): g,v,b,o=out[n]; f.write(f"{n}\t{g}\t{v}\t{b}\t{occ.get(n,0)}\t{o or '-'}\n")
for g in 'ABC': print(g,sum(x[0]==g for x in out.values()),'occ',sum(occ.get(n,0) for n in out if out[n][0]==g))
print('gloses',sum(x[2]=='gloss' for x in out.values()),'total',sum(occ.values()),'distincts',len(occ),'ouverts',sorted(n for n in occ if n not in out))
import collections
names={'a':('066','PS_before_11dec1778','image 66 left'),'b':('072',"PS_undated",'images 72 right and 73'),'c':('072','PS_undated',''),'d':('072','PS_undated',''),'e':('123','18mar1778','image 123 right')}
files=collections.OrderedDict()
for l in open('passages.txt'):
    if l[0] in names: files.setdefault(names[l[0]][1],[]).append(l)
for n,ls in files.items():
    im=[v[2] for v in names.values() if v[1]==n][0]
    nums=[m for l in ls for m in re.findall(r'\b[A-Z]?\d+\b',re.sub(r'\{[^}]*\}','§',l.split(': ',1)[1]))]
    print(n,len(nums),len(set(nums)))
    open(f'{T}/transcription/{n}.txt','x').write(f"# BayHStA, Gesandtschaft Wien 713, {im}. Lines with numbers and their neighbours, from two blind copies; the letters before 410, 372, 376, 106 and 97 settled on the image. {{word}} = written above the numbers at the time; ? = line cut off or not copied. The letter before 178 (G) is written \"aux G. 178\".\n"+''.join(ls))
