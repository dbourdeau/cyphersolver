import csv,random,re,sys
D,LEX=sys.argv[1:3]
K={'v017':{},'v027':{}}
for r in csv.DictReader(open(D+'/key.tsv'),delimiter='\t'):K[r['key']][r['group']]=r['value'].replace('й','и')
G=[x for x in open(D+'/transcription-v009.txt').read().split('\n')[1].split() if '/' in x];assert len(G)==7
L=[l.split('\t')[0].replace('й','и') for l in open(LEX) if not l.startswith('#')];L7=sorted({w for w in L if len(w)==7})
def m(k):
  p=''.join(k.get(g,'.') for g in G);h=[w for w in L7 if re.fullmatch(p,w)]
  return p,sum(c!='.' for c in p)/7,h
print('mots de 7 lettres',len(L7))
for v in K:
  p,c,h=m(K[v]);print(v,p.replace('.','?'),'couverture %.3f'%c,'mots compatibles',len(h),h[:12],'mesure %.3f'%(c if h else 0))
R=random.Random(764);T={'v017':[],'v027':[],'max':[]};hit=0
for _ in range(200):
  s=[]
  for v in K:
    vals=list(K[v].values());R.shuffle(vals);p,c,h=m(dict(zip(K[v],vals)));s.append(c if h else 0);T[v].append(s[-1])
    if v=='v017':hit+= 'паспорт' in h
  T['max'].append(max(s))
for t in T:print('temoin',t,'moyenne %.3f'%(sum(T[t])/200),'max %.3f'%max(T[t]),'nb>0',sum(x>0 for x in T[t]))
print('tables v017 permutees compatibles avec паспорт :',hit,'/200')
