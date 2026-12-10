# Mesure UNIQUE C14 (derive de C13) : clé SHEET1635_ours.tsv (feuille d'époque 1635) sur D.202 (transcription gelee C09) vs clair D.203 ; 200 témoins à valeurs permutées.
# Prétraitement (règle de scission, fixée avant mesure) : jeton R suivi de e/a/o -> Ze/Za/Zo (un seul signe : crochet descendant + voyelle). R seul = Z = n.
import sys,random
import os; C=os.environ.get('SANTACRUZ_DIR', '.') + '/'
sys.path.insert(0,C+'cryptanalysis/c01')
from em_align import load_cipher,norm_clear
from decode import load_key,decode
from score_words200 import words,lcs_match
K=load_key(C+'working/c13/SHEET1635_ours.tsv')
import glob
toks=load_cipher(C+'working/c08/D202_all_cipher.txt')
H2G2P=True  # regle H2 gelee : jeton g -> P (g barre/P, main H2), derivee sur D.208 seule, JAMAIS regardee sur D.202
def split(t):
    t=['P' if (H2G2P and x=='g') else x for x in t]
    o=[];i=0
    while i<len(t):
        if t[i]=='R' and i+1<len(t) and t[i+1] in ('e','a','o'): o.append('Z'+t[i+1]); i+=2
        else: o.append(t[i]); i+=1
    return o
toks=split(toks)
W=words(open(C+'working/c08/D203_all_clair.txt').read()); clear=''.join(W)
def sc(K):
    d=norm_clear(''.join(decode(toks,K,mark=False))); mb=lcs_match(d,clear); k=ok=0
    for w in W:
        if all(mb[k:k+len(w)]): ok+=1
        k+=len(w)
    return ok/len(W),sum(mb)/len(clear)
w,c=sc(K); print('SHEET1635 mots',round(w,3),'car',round(c,3),'n_mots',len(W),'jetons inconnus',sum(1 for t in toks if t not in K),'/',len(toks))
random.seed(1); vals=list(K.values()); keys=list(K.keys()); nw=[];nc=[]
for i in range(200):
    v=vals[:]; random.shuffle(v); a,b=sc(dict(zip(keys,v))); nw.append(a); nc.append(b)
nw.sort(); nc.sort(); print('temoins mots med',round(nw[100],3),'p99',round(nw[197],3),'max',round(nw[-1],3),'| car med',round(nc[100],3),'p99',round(nc[197],3),'max',round(nc[-1],3))
print('PASS' if (w>=0.85 and w>=nw[-1]+0.30) else 'NON', '(critere mots >=0,85 et >= max temoins +0,30)')
