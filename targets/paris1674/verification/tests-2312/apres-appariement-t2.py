# APRES COUP, ecrit apres lecture du feuillet : part des mots EN CLAIR de chaque piece retrouves DANS L'ORDRE dans le feuillet volant (0067)
import re,unicodedata,collections,random
def W(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.findall('[a-z]+',s.replace('j','i').replace('v','u'))
t=open('clair-T2-A.txt',encoding='utf8').read(); t=t[t.index('M?: Somberg'):t.index('# VUE 417_0067, PAGE DROITE')]
f=W(re.sub(r'\{[^}]*\}','',re.sub(r'(?m)^#.*\n','',t)).replace('-\n','').replace('?',''))
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b,1): q.append(p[j-1]+1 if x==y else max(p[j],q[j-1]))
        p=q
    return p[-1]
P=collections.defaultdict(list)
for l in open('gel/decryption.txt',encoding='utf8'):
    m=re.match(r'(\d{4})[dgab]? L\w+ (.*)',l)
    if m: P[m[1]]+=W(re.sub(r'\*[^*]+\*(\(\?\))?',' ',m[2]))
print('feuillet',len(f),'mots')
for p,w in P.items(): print(p,'clair',len(w),'dans l ordre',lcs(w,f),f'{100*lcs(w,f)/len(w):.0f} %')
r=random.Random(20261223); w=P['0076'][:]; b=[]
for _ in range(200): r.shuffle(w); b.append(lcs(w,f))
print('0076 mots melanges, 200 : max',max(b),'moyenne',sum(b)/200)
