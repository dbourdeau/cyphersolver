# first-letter match of one short line against Latin texts. args: "pattern|pattern2" file(s) (.zip of .txt, or .xml/.txt)
# pattern tokens: letters = allowed first letters, =word whole-word start, ? any word
import zipfile,sys,re,site,unicodedata
sys.path.append(site.getusersitepackages())
import numpy as np
words=[];src=[]
def texts():
    for z in sys.argv[2:]:
        if z.endswith('.zip'):
            Z=zipfile.ZipFile(z)
            for n in Z.namelist():
                if n.endswith('.txt'): yield n,Z.read(n).decode('utf8','replace')
        else: yield z,re.sub(r'<note.*?</note>|<[^>]+>',' ',open(z,encoding='utf8',errors='replace').read(),flags=re.S)
for n,raw in texts():
    t=re.sub(r'[̀-ͯ]','',unicodedata.normalize('NFD',raw).lower()); src.append((len(words),n)); words+=re.findall(r'[a-z]+',t)+['zz']*20
print(len(words),'words')
A=np.array([ord(w[0]) for w in words],dtype=np.uint8); N=len(A)
def hit(t):
    if t=='?': return np.ones(N,np.int8)
    if t[0]=='=': return np.fromiter((w.startswith(t[1:]) for w in words),np.int8,N)
    return np.isin(A,[ord(c) for c in t]).astype(np.int8)
for pat in sys.argv[1].split('|'):
    T=pat.split(); G=len(T); S=np.zeros(N-G,np.int16)
    for k,t in enumerate(T): S+=hit(t)[k:N-G+k]
    print('==',pat)
    for i in np.argsort(-S)[:5]:
        i=int(i); print(' ',int(S[i]),'of',G,[n for a,n in src if a<=i][-1].split('/')[-1],'|',' '.join(words[i-2:i+G+3]))
