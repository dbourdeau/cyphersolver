# python3 -I -B apparier-t2.py clair.txt : plus longues suites communes avec les mots en clair de chaque piece
import sys,re,unicodedata,collections
def W(s):
    s=unicodedata.normalize('NFD',s.lower().replace('œ','oe')); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.findall('[a-z#]+',s.replace('j','i').replace('v','u'))
c=W(open(sys.argv[1],encoding='utf8').read()); P=collections.defaultdict(list)
for l in open('gel/decryption.txt',encoding='utf8'):
    m=re.match(r'(\d{4})[dgab]? L\w+ (.*)',l)
    if m: P[m[1]]+=W(re.sub(r'\*[^*]+\*(\(\?\))?',' # ',m[2]))
for p,w in P.items():
    r=[]
    for i in range(len(w)):
        for j in range(len(c)):
            if w[i]==c[j]!='#' and not(i and j and w[i-1]==c[j-1]!='#'):
                n=0
                while i+n<len(w) and j+n<len(c) and w[i+n]==c[j+n]!='#': n+=1
                if n>=3: r.append((n,' '.join(w[i:i+n])))
    r=sorted(set(r),reverse=True); ok=(r and r[0][0]>=6) or sum(n>=4 for n,_ in r)>=2
    print(p,len(w),'mots','CORRESPONDANCE' if ok else 'non',r[:8])
