"""iso_words.py HTML... : words of Coptic texts (saved pages) whose letter sum equals a number of the series, with a chance level."""
import re,sys,random,html,collections
sys.stdout.reconfigure(encoding='utf8')
CO='ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡϥⲣⲥⲧⲩⲫⲭⲯⲱ'; V=dict(zip(CO,[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800]))
W=collections.Counter()
for f in sys.argv[1:]:
    t=html.unescape(re.sub(r'<[^>]+>','',open(f,encoding='utf8').read())).lower(); t=re.sub('[\u0300-\u036f\ufe20-\ufe2f\u0483-\u0487\u0305]','',t)
    t=re.sub(r'-\s*\d+\.\s*','',t); t=t.replace('ϊ','ⲓ')
    W.update(re.findall('[ⲁ-ⲱϣ-ϯϥ]{3,}',t))
K=[1013,453,1078,523,2439,1235,724,1007,641,113,1724,2001,722,484,1797,432,408,1731,612,135,1870,723,502]
D=collections.defaultdict(list)
for w in W:
    if all(c in V for c in w): D[sum(V[c] for c in w)].append(w)
for k in K: print(k,D.get(k,[])[:12])
rest=K[7:21]+[453,523,724]; got=sum(k in D for k in rest); r=random.Random(2); s=[]
for _ in range(5000): s.append(sum(max(1,k+r.randint(-min(k//4,150),min(k//4,150))) in D for k in rest))
print('words',len(W),'values',len(D),'hits on the 17 open numbers',got,'random mean %.1f, as many %.1f%%'%(sum(s)/5000,100*sum(x>=got for x in s)/5000))
