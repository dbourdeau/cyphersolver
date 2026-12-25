import glob,re,math,json
from collections import Counter
B='C:/Users/dbour/cypher-hunt500b/'
txt=''
for f in glob.glob(B+'targets/rossia1920/*/decryption.txt')+glob.glob(B+'targets/chicherin1920no*/decryption*.txt')+glob.glob(B+'targets/kopp1920*/decryption*.txt'):
    txt+=re.sub('[^a-z]','',open(f,encoding='utf8').read().lower())+' '
def model(n):
    C=Counter(txt[i:i+n] for i in range(len(txt)-n+1) if ' ' not in txt[i:i+n]); N=sum(C.values())
    C1=Counter(txt[i:i+n-1] for i in range(len(txt)-n+2) if ' ' not in txt[i:i+n-1])
    def lp(g): return math.log((C[g]+0.1)/(C1[g[:-1]]+2.6))
    return lp
L3=model(3); L2=model(2)
def score(s):
    s=re.sub('[^a-z]','',s); 
    return sum(L3(s[i:i+3]) for i in range(len(s)-2))/max(1,len(s)-2)
