"""Apply every numeric key held in targets/ to the 14 groups of C. Moeringh's letter, Copenhagen Sept 1684
(NA 3.01.18 inv. 358 scan 64). Reports coverage and the raw output. Control: coverage by the same key of
1000 random runs with the same size mix (12 numbers of 11-91, two of 300-999)."""
import csv,glob,os,random,re,sys
C='62 64 373 82 25 27 37 11 20 13 33 23 31 991'.split()
random.seed(1);T=os.path.join(os.path.dirname(__file__),'../../../targets')
rows=[]
for f in glob.glob(T+'/*/**/*key*.tsv',recursive=True):
    k={}
    for l in open(f,encoding='utf-8',errors='replace'):
        p=l.rstrip('\n').split('\t')
        if len(p)>1 and re.fullmatch(r'[a-z]?\d{1,3}',p[0].strip()) and p[1].strip() not in('','?'):
            k[re.sub('^[a-z]','',p[0].strip()).lstrip('0') or '0']=p[1].strip()
    if len(k)<15: continue
    n=sum(c in k for c in C)
    ctl=[sum(str(random.randint(11,91)) in k for _ in range(12))+sum(str(random.randint(300,999)) in k for _ in range(2)) for _ in range(1000)]
    if n>=9: rows.append((n,sum(ctl)/1000,os.path.relpath(f,T),' '.join(k.get(c,'_') for c in C)))
pat=re.compile(sys.argv[1]) if len(sys.argv)>1 else None
print(len(rows),'keys cover 9 or more groups')
for r in sorted(rows,key=lambda r:r[2]):
    if not pat or pat.search(r[2]): print(r[0],round(r[1],1),r[2],'|',r[3][:200])
