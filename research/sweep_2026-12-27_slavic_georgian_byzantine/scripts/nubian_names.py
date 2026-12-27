"""nubian_names.py DIR : letter sums of the personal-name variants in saved DBMNT list pages, against the unidentified number-names."""
import re,sys,glob,html,collections,unicodedata
sys.stdout.reconfigure(encoding='utf8')
CO='ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡϥⲣⲥⲧⲩⲫⲭⲯⲱ'; N=[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800]
V=dict(zip(CO,N)); V.update(zip('αβγδεϛζηθικλμνξοπϙρστυφχψω',N)); V['ς']=200; V['ⲟⲩ']=470
W=collections.Counter()
for f in glob.glob(sys.argv[1]+'/*.html'):
    t=html.unescape(re.sub(r'<[^>]+>','\n',open(f,encoding='utf8').read())); t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)).lower()
    for w in re.findall('[ⲁ-ⳁϣ-ϯϥα-ωϛϙ]{3,}',t): W[w]+=1
D=collections.defaultdict(set)
for w in W:
    if all(c in V for c in w): D[sum(V[c] for c in w)].add(w)
print('distinct words',len(W),'values',len(D))
for k in (141,172,735,453,523,2439,724,1007,641,113,1724,2001,722,484,1797,432,480,408,1731,612,135,1870): print(k,len(D[k]),sorted(D[k])[:14])
import statistics
for a,b in ((100,200),(400,800),(1000,2000)): print('words per value',a,b,round(statistics.mean(len(D.get(k,())) for k in range(a,b)),2))
