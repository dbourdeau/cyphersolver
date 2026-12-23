import csv,random,re,unicodedata,difflib
K={r['label']:('' if r['value']=='-' else r['value']) for r in csv.DictReader(open('key.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
T=[t for l in open('transcription_H.txt') if l[0]!='#' for t in l.split()[1:]]
def n(s):
    s=s.replace('&',' et ');s=unicodedata.normalize('NFD',s.lower());s=re.sub('[^a-z]','',s);return s.replace('v','u').replace('j','i').replace('y','i')
note=''.join(l for l in open('note_H.txt') if l[0]!='#')
ref=n(note.replace("faire l'essay. Mais",''));full=n(note)
dec=lambda k:n(''.join(k.get(t,'') for t in T))
s=lambda a,b:difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
print('signes',len(T),'inconnus',sorted({t for t in T if t not in K}))
print(dec(K));print(ref);print('ratio %.4f  brut (note entiere) %.4f'%(s(dec(K),ref),s(dec(K),full)))
random.seed(1550);L=[k for k in K if K[k]];V=[K[k] for k in L];b=[]
for _ in range(2000):
    random.shuffle(V);k=dict(K);k.update(zip(L,V));b.append(s(dec(k),ref))
print('meilleur de 2000 cles permutees %.4f'%max(b))
