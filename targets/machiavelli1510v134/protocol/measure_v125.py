import random,re,sys,difflib
sys.path.insert(0,'key'); from decode import load,decode
ref="La somma di quanto noi ti scrivemo a' 18 fu ringraziare il Re de la fede che aveva in noi e de la buona disposizione sua a lo accordo; e come nonostante non ci paressi essere sufficienti a condurre uno tale effetto, nondimeno che subito si era ordinato quanto accadeva"
ref=re.sub(r'[^a-z]','',ref.lower().replace('à','a'))
toks=[]
for l in open('transcription/T_V125_l1-3.txt',encoding='utf8'):
    if l.startswith('l'): toks+=l.split(':',1)[1].split()
k=load('key/KEY.tsv')
def score(tk):
    d=re.sub(r'[^a-z]','',decode(tk,k))
    m=difflib.SequenceMatcher(None,d,ref,autojunk=False)
    cov=sum(b.size for b in m.get_matching_blocks() if b.size>=3)
    return cov/len(d), len(d)
real,n=score(toks)
random.seed(1)
shuf=[]; 
for _ in range(200):
    t=toks[:]; random.shuffle(t); shuf.append(score(t)[0])
shuf.sort()
print(f"tokens {len(toks)} decoded letters {n}")
print(f"letters in agreeing runs >=3: real {real:.3f}; shuffled-token controls median {shuf[100]:.3f} max {shuf[-1]:.3f} (200)")
